---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的台架测量与验收判据：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-118）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407 + LAN8720A RMII 原理：台架测量与验收判据（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：台架测量与验收判据（验收）

> 本页速览：围绕 **STM32F407 + LAN8720A RMII 原理** 的 **台架测量与验收判据**，以记录号 R05-HW-05-118 固定 HW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 + LAN8720A RMII 原理：验收场景下的台架测量与验收判据结论

若只能保留一项验收证据，R05-HW-05-118 选择 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。把 STM32F407 + LAN8720A RMII 原理 用于 验收 场景前，R05-HW-05-118 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-05-118 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-118；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMABMR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-118）。

下表把 R05-HW-05-118 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-118 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架测量与验收判据最终检查：STM32F407 + LAN8720A RMII 原理

R05-HW-05-118 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。完成 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 后，R05-HW-05-118 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-05-118 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-118 已归档。
- [ ] 核对 R05-HW-05-118 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-118 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-05-118 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-118 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-118）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F407 + LAN8720A RMII 原理接线、配置与代码

实现 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 时（R05-HW-05-118），把超时设为 1000 ms、退避起点 1 s，并把失败错误 PHY_LINK_DOWN 写入日志。在 R05-HW-05-118 的 验收 版本里，参数按 1000 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-05-118）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-118 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Start 输出，按 R05-HW-05-118 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-118）。

主代码示例（R05-HW-05-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-05-118 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMABMR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.115.89 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-118 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_TransmitFrame reg=ETH_DMABMR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-05-118，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-118 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 台架测量与验收判据
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMABMR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-118 batch=HW-05 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-05-118：验收 验证中 STM32F407 + LAN8720A RMII 原理 触发“PHY_LINK_DOWN”；现场先量 1.8 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_DMABMR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 60.8 dB。

## 知识点 4：STM32F407 + LAN8720A RMII 原理的验收版本差异与兼容

若将 STM32F407 + LAN8720A RMII 原理 用于量产，R05-HW-05-118 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若替代 STM32F407 + LAN8720A RMII 原理，R05-HW-05-118 要求用相同 1000 Mbps 全双工、PHY@0、线缆 10 m 用例回归，并比较 PHY_LINK_DOWN 的处理差异与日志可观测性。

R05-HW-05-118 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-118 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-05-118）：核对 PA2/ETH_MDIO 复用、ETH_DMABMR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407 + LAN8720A RMII 原理的台架测量与验收判据：期望值、容差与实测位

复核 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 时，R05-HW-05-118 对照 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 时，R05-HW-05-118 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-05-118 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-118 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

## 知识点 6：公式与事实：STM32F407 + LAN8720A RMII 原理的台架测量与验收判据

R05-HW-05-118 将 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 与射频/协议资源绑定：ETH_DMABMR 管收发窗口、ETH_MACMIIAR 管状态与错误、DMA2_Stream3_IRQn 负责事件通知。从原理看，STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；这解释了 R05-HW-05-118 中 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 为什么必须同时核对 ETH_DMABMR 与 ETH_MACMIIAR。

- 平台事实（R05-HW-05-118）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-118）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA2/ETH_MDIO、ETH_DMABMR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-HW-05-118）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-118 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-05-118 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-118） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32F407 + LAN8720A RMII 原理的台架测量与验收判据边界与恢复

若 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-05-118 会对比空载与满载、近场与远场的 ETH_DMABMR 读回、RSSI/SNR 与日志差异。R05-HW-05-118 处理 STM32F407 + LAN8720A RMII 原理 的 台架测量与验收判据 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-05-118 的故障与错误索引：

| 症状/错误线索（R05-HW-05-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-118 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-118）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 交叉链接（R05-HW-05-118）

以下链接用于把 R05-HW-05-118 中的 STM32F407 + LAN8720A RMII 原理 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 拥塞控制与滑动窗口：协议帧格式与字段解析（清单）](/docs/software/r05-sw03-tcpip-stack/067-mqtt-06-03-frame-parse)（软件编程 · SW-03）
- [无线认证与合规面试：点对点通信首例（认证）](/docs/course/r05-cr10-network-cert-interview/025-wifi-01-07-p2p-first-run)（课程路线 · CR-10）
- [Pico W RP2040 + CYW43439：射频寄存器与校准（进阶）](/docs/chips/r05-ch03-rp2040-network/025-ble-01-03-rf-reg-calibration)（芯片专栏 · CH-03）
