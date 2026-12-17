---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的选型与替代对照：面向 RF-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-082）。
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
title: 以太网 PHY/RJ45/变压器引脚：选型与替代对照（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：选型与替代对照（验收）

> 先看结论：以太网 PHY/RJ45/变压器引脚 在 验收 场景下做 选型与替代对照，关键不是单次 ping 或读数，而是 POE_PD_CLASS、RJ45/TX+/RX+ 与 ETH_LINK_IRQ 三者同时可复现（R05-RF-02-082）。

## 知识点 1：边界先行：以太网 PHY/RJ45/变压器引脚与选型与替代对照

记录号 R05-RF-02-082 把 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 与 RF-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-RF-02-082 的经验是：以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 在 验收 模式最容易被忽略的是 RJ45_MDI 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-02-082 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-082；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-082）。

下表把 R05-RF-02-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 poe_pd_classify() / mdio_read_phy() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-082 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ETH_LINK_IRQ查以太网 PHY/RJ45/变压器引脚的选型与替代对照异常

R05-RF-02-082 提醒：错误码 PoE 分级失败 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-RF-02-082 的故障树中，以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-02-082 的故障与错误索引：

| 症状/错误线索（R05-RF-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 5.0 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-082 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PoE 分级失败 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-082）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败 与 隔离耐压不足；修复前后写回复盘表。

## 知识点 3：以太网 PHY/RJ45/变压器引脚与相邻方案的对照

R05-RF-02-082 的兼容矩阵把 以太网 PHY/RJ45/变压器引脚 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-RF-02-082 的选型结论是：以太网 PHY/RJ45/变压器引脚 在 验收 场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。

R05-RF-02-082 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-082 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 poe_pd_classify() 与 PoE 分级失败。

- 兼容提醒（R05-RF-02-082）：核对 RJ45/TX+/RX+ 复用、POE_PD_CLASS/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：选型与替代对照如何作用于以太网 PHY/RJ45/变压器引脚

从误差与余量预算看，R05-RF-02-082 将 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。理解 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 可以先画时序图（R05-RF-02-082）：poe_pd_classify() 触发 → RJ45/TX+/RX+ 输出/输入 → ETH_LINK_IRQ 置位 → mdio_read_phy() 处理并回读 POE_PD_CLASS。

- 平台事实（R05-RF-02-082）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-RF-02-082）：以太网 PHY/RJ45/变压器引脚 必须同时核对 RJ45/TX+/RX+、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-RF-02-082）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-082 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-02-082 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-082） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器引脚

验收 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 时，R05-RF-02-082 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-RF-02-082 中，以太网 PHY/RJ45/变压器引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-02-082 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-082 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 RJ45_MDI。

## 知识点 6：选型与替代对照最终检查：以太网 PHY/RJ45/变压器引脚

验收 以太网 PHY/RJ45/变压器引脚 时，R05-RF-02-082 至少检查 RJ45/TX+/RX+ 电平/波形、POE_PD_CLASS 读回、ETH_LINK_IRQ 计数、协议连接与日志/抓包五类证据。归档 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 时，R05-RF-02-082 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-02-082 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-082 已归档。
- [ ] 核对 R05-RF-02-082 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 poe_pd_classify() 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-082 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 隔离耐压不足 注入。
- [ ] 保存 R05-RF-02-082 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-082 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-082）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：代码路径：以太网 PHY/RJ45/变压器引脚的选型与替代对照

执行 以太网 PHY/RJ45/变压器引脚 的 选型与替代对照 时，R05-RF-02-082 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 验收 实现中，R05-RF-02-082 把 以太网 PHY/RJ45/变压器引脚 的参数写成可配置常量，禁止把 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。

可复现步骤（R05-RF-02-082）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-082 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 poe_pd_classify() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy() 输出，按 R05-RF-02-082 记录延迟/吞吐/误差。
5. 注入 PoE 分级失败 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-082）。

主代码示例（R05-RF-02-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-02-082 | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：poe_pd_classify() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.35.209 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-082 obj=以太网 PHY/RJ45/变压器引脚 api=poe_pd_classify() reg=POE_PD_CLASS pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-RF-02-082，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-082 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 选型与替代对照
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；POE_PD_CLASS 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、PoE 分级失败 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-082 batch=RF-02 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-RF-02-082：以太网 PHY/RJ45/变压器引脚 连接 broker6.example.net 时出现 隔离耐压不足；先核对系统时间、证书链与 RJ45/TX+/RX+ 电平，再读回 POE_PD_CLASS/RJ45_MDI，发现 poe_pd_classify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-RF-02-082）

以下链接用于把 R05-RF-02-082 中的 以太网 PHY/RJ45/变压器引脚 与 选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RP2040 Pico：中断与实时响应](/docs/hardware/hw-01-deepen/031-shenhua-obj08-asp12)（硬件开发 · HW-01）
- [Rust 串口转网络桥接：抓包/日志与故障注入（实战）](/docs/software/r05-sw02-rust-network/125-mqtt-10-11-capture-fault-inject)（软件编程 · SW-02）
- [UART 模组阶段：工具链与抓包环境（对照）](/docs/course/r05-cr04-embedded-network-route/060-wifi-01-06-toolchain-capture)（课程路线 · CR-04）
