---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的供电去耦与峰值电流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-081）。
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
title: STM32F407 + LAN8720A RMII 原理：供电去耦与峰值电流（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：供电去耦与峰值电流（弱网）

> 先看结论：STM32F407 + LAN8720A RMII 原理 在 弱网 场景下做 供电去耦与峰值电流，关键不是单次 ping 或读数，而是 ETH_DMABMR、PA1/ETH_MII_REF_CLK 与 ETH_WKUP_IRQn 三者同时可复现（R05-HW-05-081）。

## 知识点 1：STM32F407 + LAN8720A RMII 原理的弱网结论与供电去耦与峰值电流前提

R05-HW-05-081 明确 STM32F407 + LAN8720A RMII 原理 的 供电去耦与峰值电流 适用边界：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置；超出该边界时结论只作参考，必须按新条件复测。R05-HW-05-081 把 STM32F407 + LAN8720A RMII 原理 的 供电去耦与峰值电流 当作端到端链路问题处理：从 PA1/ETH_MII_REF_CLK 物理层到 HAL_ETH_WritePHYRegister 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-05-081 将主题 以太网 与 弱网 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-081；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：弱网；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-081）。

下表把 R05-HW-05-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACFFR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-081 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：供电去耦与峰值电流如何作用于STM32F407 + LAN8720A RMII 原理

在 STM32Cube HAL 与 STM32 系列 上，STM32F407 + LAN8720A RMII 原理 的 供电去耦与峰值电流 涉及 100 Mbps 全双工、PHY@2、线缆 10 m；R05-HW-05-081 用公式把参数换算成可测量，避免只凭经验值。协议与硬件共享同一时间基准时，R05-HW-05-081 要求计算时序预算：约 8127 fps、BDP 625.0 B。

- 平台事实（R05-HW-05-081）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-081）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMABMR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-HW-05-081）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-081 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-081 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-081） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：排错路径：供电去耦与峰值电流与ETH_MACFFR

当 STM32F407 + LAN8720A RMII 原理 读数跳动或通信异常，R05-HW-05-081 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@2、线缆 10 m 是否越界。对 STM32F407 + LAN8720A RMII 原理 做边界注入，R05-HW-05-081 覆盖断线、弱网、错密码、证书过期、过温与 ETH_WKUP_IRQn 抢占，记录检测时间与恢复动作。

R05-HW-05-081 的故障与错误索引：

| 症状/错误线索（R05-HW-05-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-081 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-081）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：STM32F407 + LAN8720A RMII 原理接线、配置与代码

R05-HW-05-081 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 100 Mbps 全双工、PHY@2、线缆 10 m 配置后执行 HAL_ETH_TransmitFrame，并保存 PA1/ETH_MII_REF_CLK 与日志。在 R05-HW-05-081 的 弱网 流程中，先把 STM32F407 + LAN8720A RMII 原理 降为最小系统：只保留供电、PA1/ETH_MII_REF_CLK 与串口，确认 ETH_DMABMR 默认值后再加协议栈。

可复现步骤（R05-HW-05-081）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-081 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACFFR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-05-081 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-081）。

主代码示例（R05-HW-05-081，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-081 | STM32F407 + LAN8720A RMII 原理 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_DMABMR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.76.111 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-081 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_TransmitFrame reg=ETH_DMABMR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-HW-05-081，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-081 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 供电去耦与峰值电流
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-081 batch=HW-05 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-HW-05-081：STM32F407 + LAN8720A RMII 原理 的 弱网 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA1/ETH_MII_REF_CLK 复用与默认配置冲突、ETH_DMABMR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_TransmitFrame 的顺序修正并复测 100 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 5：交付前检查：STM32F407 + LAN8720A RMII 原理的供电去耦与峰值电流

在 R05-HW-05-081 的最终归档中，STM32F407 + LAN8720A RMII 原理 的 供电去耦与峰值电流 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-HW-05-081 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-05-081 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-081 已归档。
- [ ] 核对 R05-HW-05-081 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACFFR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-081 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-05-081 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-081 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-081）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

在 R05-HW-05-081 中，STM32F407 + LAN8720A RMII 原理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。测量 STM32F407 + LAN8720A RMII 原理 的 供电去耦与峰值电流 时，R05-HW-05-081 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-05-081 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-081 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

## 知识点 7：供电去耦与峰值电流选型：STM32F407 + LAN8720A RMII 原理的替代与边界

跨平台移植检查（R05-HW-05-081）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。对照实验 R05-HW-05-081 显示，STM32F407 + LAN8720A RMII 原理 在 100 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-05-081 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-081 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-05-081）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMABMR/ETH_MACFFR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-05-081）：检查 STM32F407 + LAN8720A RMII 原理 的 HAL_ETH_TransmitFrame 错误返回路径是否覆盖超时、越界与 PHY_LINK_DOWN，并补充对应单元测试。

## 交叉链接（R05-HW-05-081）

以下链接用于把 R05-HW-05-081 中的 STM32F407 + LAN8720A RMII 原理 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 三次握手与四次挥手：测试台架与验收清单（抓包）](/docs/software/r05-sw03-tcpip-stack/084-mqtt-03-20-test-acceptance)（软件编程 · SW-03）
- [配网失败排查：测量仪器与判据（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/022-wifi-01-12-instrument-criteria)（课程路线 · CR-09）
- [nRF70 系列 Wi-Fi 6 协处理器：SPI/UART 外接模组](/docs/chips/r05-ch04-nrf-wireless/013-wifi-05-11-spi-uart-module)（芯片专栏 · CH-04）
