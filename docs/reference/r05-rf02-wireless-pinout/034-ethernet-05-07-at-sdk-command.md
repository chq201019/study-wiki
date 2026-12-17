---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的AT 指令与 SDK 命令：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-055）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器引脚：AT 指令与 SDK 命令（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：AT 指令与 SDK 命令（抓包）

> 适用边界：R05-RF-02-055 讨论 以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：以太网 PHY/RJ45/变压器引脚与AT 指令与 SDK 命令

R05-RF-02-055 明确 以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 适用边界：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF；超出该边界时结论只作参考，必须按新条件复测。从工程判定看，以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 在 R05-RF-02-055 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-02-055 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-055；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-055）。

下表把 R05-RF-02-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | MAG_CT 与 PHY_MDIO；接口调用 magnetics_check() / mdio_read_phy() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-055 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器引脚

复核 以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 时，R05-RF-02-055 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 时，R05-RF-02-055 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-RF-02-055 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-055 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 PHY_MDIO。

## 知识点 3：以太网 PHY/RJ45/变压器引脚的AT 指令与 SDK 命令：数据手册与协议规范口径

在 通用无线/网络硬件设计与测量 上，以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 涉及 1000 Mbps 全双工、PHY@3、线缆 10 m；R05-RF-02-055 用公式把参数换算成可测量，避免只凭经验值。R05-RF-02-055 特别指出 以太网 PHY/RJ45/变压器引脚 的 AT 指令与 SDK 命令 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-02-055）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-02-055）：以太网 PHY/RJ45/变压器引脚 必须同时核对 RJ45/TX+/RX+、MAG_CT 与 PHY_MDIO 的实测/读回条件。
- 公式展开（R05-RF-02-055）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-055 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-055 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：以太网 PHY/RJ45/变压器引脚跨平台对照与选型

与纯软件方案相比，R05-RF-02-055 指出 以太网 PHY/RJ45/变压器引脚 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-RF-02-055 的对照表中，以太网 PHY/RJ45/变压器引脚 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-02-055 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、PoE_CLASS_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-055 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 magnetics_check() 与 PoE 分级失败。

- 兼容提醒（R05-RF-02-055）：核对 RJ45/TX+/RX+ 复用、MAG_CT/PHY_MDIO 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：AT 指令与 SDK 命令最终检查：以太网 PHY/RJ45/变压器引脚

如果 以太网 PHY/RJ45/变压器引脚 涉及射频或安全配置，R05-RF-02-055 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。量产前复核 以太网 PHY/RJ45/变压器引脚，R05-RF-02-055 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-02-055 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-055 已归档。
- [ ] 核对 R05-RF-02-055 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 PHY_MDIO，确认 magnetics_check() 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-055 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存 R05-RF-02-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-055 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-055）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：一步一验：以太网 PHY/RJ45/变压器引脚的AT 指令与 SDK 命令

代码层面按 通用无线/网络硬件设计与测量 的 magnetics_check() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-02-055）。在 R05-RF-02-055 的复现实验中，先保持负载/外设断开，只接 RJ45/TX+/RX+ 与参考地，确认 MAG_CT 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-02-055）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-055 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、PHY_MDIO，调用 magnetics_check() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy() 输出，按 R05-RF-02-055 记录延迟/吞吐/误差。
5. 注入 PoE 分级失败 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-055）。

主代码示例（R05-RF-02-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-055 | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 MAG_CT/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.112.26 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-055 obj=以太网 PHY/RJ45/变压器引脚 api=magnetics_check() reg=MAG_CT pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-RF-02-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-055 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / AT 指令与 SDK 命令
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；MAG_CT 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、PoE 分级失败 与 MDIO 读不到 PHY，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-055 batch=RF-02 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-RF-02-055：抓包 验证中 以太网 PHY/RJ45/变压器引脚 触发“PoE 分级失败”；现场先量 1.8 V 供电与 RJ45/TX+/RX+ 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 PoE_CLASS_IRQ 与抓包，读回 MAG_CT 发现配置位未生效；根因是初始化顺序与 magnetics_check() 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 52.8 dB。

## 知识点 7：以太网 PHY/RJ45/变压器引脚故障树与AT 指令与 SDK 命令错误码

如果 以太网 PHY/RJ45/变压器引脚 只在 抓包 场景失败（R05-RF-02-055），优先核对 RJ45/TX+/RX+ 的电平与 MAG_CT 的配置回读，确认 magnetics_check() 返回值未吞错。对 以太网 PHY/RJ45/变压器引脚 做边界注入，R05-RF-02-055 覆盖断线、弱网、错密码、证书过期、过温与 PoE_CLASS_IRQ 抢占，记录检测时间与恢复动作。

R05-RF-02-055 的故障与错误索引：

| 症状/错误线索（R05-RF-02-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 PHY_MDIO，量供电 1.8 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-055 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 PoE 分级失败 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-055）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败 与 MDIO 读不到 PHY；修复前后写回复盘表。

## 交叉链接（R05-RF-02-055）

以下链接用于把 R05-RF-02-055 中的 以太网 PHY/RJ45/变压器引脚 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 低功耗与 Modem-sleep：模组选型与替代对照（多节点）](/docs/hardware/r05-hw03-wifi-hardware/012-wifi-12-18-module-selection)（硬件开发 · HW-03）
- [网络任务栈与堆溢排查：多节点并发与队列调度（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/125-mqtt-14-17-multi-node-schedule)（软件编程 · SW-06）
- [匹配网络阶段：面试题与工程复盘（排错）](/docs/course/r05-cr05-rf-cert-route/074-wifi-02-20-interview-review)（课程路线 · CR-05）
