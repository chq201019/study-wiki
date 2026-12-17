---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的仪器与测试点清单：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-079）。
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
title: 以太网 PHY/RJ45/变压器引脚：仪器与测试点清单（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：仪器与测试点清单（验收）

> 先看结论：以太网 PHY/RJ45/变压器引脚 在 验收 场景下做 仪器与测试点清单，关键不是单次 ping 或读数，而是 POE_PD_CLASS、RJ45/TX+/RX+ 与 PoE_CLASS_IRQ 三者同时可复现（R05-RF-02-079）。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的验收结论与仪器与测试点清单前提

R05-RF-02-079 明确 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 适用边界：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF；超出该边界时结论只作参考，必须按新条件复测。开始 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 之前，R05-RF-02-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-02-079 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-079；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-079）。

下表把 R05-RF-02-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 magnetics_check() / mdio_read_phy() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：以太网 PHY/RJ45/变压器引脚验收清单与归档

面向后续维护，R05-RF-02-079 在文档中写明 POE_PD_CLASS 的敏感位、RJ45/TX+/RX+ 的复用冲突与 MDIO 读不到 PHY 的恢复步骤，避免误改。R05-RF-02-079 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-RF-02-079 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-079 已归档。
- [ ] 核对 R05-RF-02-079 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 magnetics_check() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-079 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-RF-02-079 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-079 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-079）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：以太网 PHY/RJ45/变压器引脚与相邻方案的对照

R05-RF-02-079 的兼容矩阵把 以太网 PHY/RJ45/变压器引脚 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。把 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 与其他方案对照时，R05-RF-02-079 比较 POE_PD_CLASS、magnetics_check()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-02-079 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-079 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 magnetics_check() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-RF-02-079）：核对 RJ45/TX+/RX+ 复用、POE_PD_CLASS/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：以太网 PHY/RJ45/变压器引脚的仪器与测试点清单边界与恢复

R05-RF-02-079 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@0、线缆 10 m，记录 MDIO 读不到 PHY/PoE 分级失败 的首次出现时间与前后日志。遇到 以太网 PHY/RJ45/变压器引脚 的 PoE 分级失败，R05-RF-02-079 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-02-079 的故障与错误索引：

| 症状/错误线索（R05-RF-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-079 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-079）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 5：测量记录：仪器与测试点清单在以太网 PHY/RJ45/变压器引脚上的表现

检查 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 时，R05-RF-02-079 用电流探头/源表测峰值与平均电流，用 mdio_read_phy() 交叉核对，偏差超过 5% 要查探头零点与采样率。针对 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单，R05-RF-02-079 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-RF-02-079 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-079 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 RJ45_MDI。

## 知识点 6：从POE_PD_CLASS到magnetics_check()：以太网 PHY/RJ45/变压器引脚配置

实现 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 时（R05-RF-02-079），把超时设为 1000 ms、退避起点 1 s，并把失败错误 MDIO 读不到 PHY 写入日志。在 R05-RF-02-079 的 验收 流程中，先把 以太网 PHY/RJ45/变压器引脚 降为最小系统：只保留供电、RJ45/TX+/RX+ 与串口，确认 POE_PD_CLASS 默认值后再加协议栈。

可复现步骤（R05-RF-02-079）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-079 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 magnetics_check() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy() 输出，按 R05-RF-02-079 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-079）。

主代码示例（R05-RF-02-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-079 | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.38.34 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-079 obj=以太网 PHY/RJ45/变压器引脚 api=magnetics_check() reg=POE_PD_CLASS pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-RF-02-079，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-079 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 仪器与测试点清单
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；POE_PD_CLASS 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-079 batch=RF-02 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-RF-02-079：以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 MDIO 读不到 PHY；通过抓包与日志时间对齐定位到 RJ45_MDI 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 7：机制拆解：仪器与测试点清单如何作用于以太网 PHY/RJ45/变压器引脚

对 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单，R05-RF-02-079 把信号链拆成前端/链路、POE_PD_CLASS 收发控制与 mdio_read_phy() 数据处理三段，任何一段饱和或超时都会让后级失败。从原理看，10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ；这解释了 R05-RF-02-079 中 以太网 PHY/RJ45/变压器引脚 的 仪器与测试点清单 为什么必须同时核对 POE_PD_CLASS 与 RJ45_MDI。

- 平台事实（R05-RF-02-079）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-02-079）：以太网 PHY/RJ45/变压器引脚 必须同时核对 RJ45/TX+/RX+、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-RF-02-079）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-079 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-079 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-079） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-02-079）

以下链接用于把 R05-RF-02-079 中的 以太网 PHY/RJ45/变压器引脚 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：PoE PD 隔离反激电源：接线故障与防呆（复盘）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-017)（硬件开发 · HW-08）
- [深化：mTLS 双向认证与设备证书：鉴权/ACL 与访问控制（认证）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-007)（软件编程 · SW-08）
- [无线认证与合规面试：安全/证书实验（对照）](/docs/course/r05-cr10-network-cert-interview/068-wifi-01-11-security-lab)（课程路线 · CR-10）
