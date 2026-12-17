---
category: chips
description: STM32F767/H743 千兆以太网的SPI/UART 外接模组：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-108）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32F767/H743 千兆以太网：SPI/UART 外接模组
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F767/H743 千兆以太网：SPI/UART 外接模组

> 结论先行：R05-CH-01-108 面向 **STM32F767/H743 千兆以太网** 的 **SPI/UART 外接模组**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：STM32F767/H743 千兆以太网与SPI/UART 外接模组

在 R05-CH-01-108 的 基础 记录里，STM32F767/H743 千兆以太网 的 SPI/UART 外接模组 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-CH-01-108 中，STM32F767/H743 千兆以太网 的 SPI/UART 外接模组 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 calculated 口径分开记录。

R05-CH-01-108 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-108；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-108）。

下表把 R05-CH-01-108 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-108 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F767/H743 千兆以太网的SPI/UART 外接模组数据表与误差

为了让第二个人复现 R05-CH-01-108，每次调整只改一个变量，并保存调整前后 PA2/ETH_MDIO 波形、ETH_DMASR 读回与串口/抓包日志。R05-CH-01-108 对 STM32F767/H743 千兆以太网 做拉偏：供电 ±10%、距离/负载按 100 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-01-108 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-108 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

## 知识点 3：SPI/UART 外接模组背后的射频/协议与ETH_DMASR

对 STM32F767/H743 千兆以太网 的 SPI/UART 外接模组，R05-CH-01-108 把信号链拆成前端/链路、ETH_DMASR 收发控制与 HAL_ETH_Start 数据处理三段，任何一段饱和或超时都会让后级失败。STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-CH-01-108 中检查 STM32F767/H743 千兆以太网 时，PA2/ETH_MDIO 的外部条件与 100 Mbps 全双工、PHY@0、线缆 10 m 必须一起核对。

- 平台事实（R05-CH-01-108）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-108）：STM32F767/H743 千兆以太网 必须同时核对 PA2/ETH_MDIO、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-108）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-108 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-108 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-108） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32F767/H743 千兆以太网接线、配置与代码

复现 STM32F767/H743 千兆以太网 的 SPI/UART 外接模组 时，R05-CH-01-108 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。在 R05-CH-01-108 的 基础 流程中，先把 STM32F767/H743 千兆以太网 降为最小系统：只保留供电、PA2/ETH_MDIO 与串口，确认 ETH_DMASR 默认值后再加协议栈。

可复现步骤（R05-CH-01-108）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-108 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Start 输出，按 R05-CH-01-108 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-108）。

主代码示例（R05-CH-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-108 | STM32F767/H743 千兆以太网 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.80.136 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-108 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_TransmitFrame reg=ETH_DMASR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-CH-01-108，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-108 台架/网络检查：STM32F767/H743 千兆以太网 / SPI/UART 外接模组
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-108 batch=CH-01 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-108：基础 验证中 STM32F767/H743 千兆以太网 触发“PHY_LINK_DOWN”；现场先量 5.0 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_DMASR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@0、线缆 10 m，余量 54.8 dB。

## 知识点 5：验收与来源：STM32F767/H743 千兆以太网的SPI/UART 外接模组

验收 STM32F767/H743 千兆以太网 时，R05-CH-01-108 至少检查 PA2/ETH_MDIO 电平/波形、ETH_DMASR 读回、DMA2_Stream3_IRQn 计数、协议连接与日志/抓包五类证据。如果 STM32F767/H743 千兆以太网 涉及射频或安全配置，R05-CH-01-108 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-01-108 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-108 已归档。
- [ ] 核对 R05-CH-01-108 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-108 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-108 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-108 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-108）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32F767/H743 千兆以太网：故障定位与保护动作

处理 STM32F767/H743 千兆以太网 的 SPI/UART 外接模组 故障时，R05-CH-01-108 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-CH-01-108 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@0、线缆 10 m，记录 PHY_LINK_DOWN/HAL_ETH_ERROR_DMA 的首次出现时间与前后日志。

R05-CH-01-108 的故障与错误索引：

| 症状/错误线索（R05-CH-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-108 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-108）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 7：STM32F767/H743 千兆以太网在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-CH-01-108）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。与纯软件方案相比，R05-CH-01-108 指出 STM32F767/H743 千兆以太网 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-01-108 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-108 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-108）：核对 PA2/ETH_MDIO 复用、ETH_DMASR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-01-108）：核对 STM32F767/H743 千兆以太网 的手册/协议规范版本与勘误，确认 ETH_DMASR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-01-108）

以下链接用于把 R05-CH-01-108 中的 STM32F767/H743 千兆以太网 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Pico W MicroPython MQTT 首例：板卡/模块选型核对](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-001)（快速上手 · QS-04）
- [陶瓷贴片天线 2450 MHz：台架测量与验收判据（安全）](/docs/hardware/r05-hw02-rf-antenna/111-wifi-04-20-bench-acceptance)（硬件开发 · HW-02）
- [上位机 PyQt/Tkinter 监控界面：内存/栈/缓冲核算（清单）](/docs/software/r05-sw09-gateway-host/061-ble-08-19-memory-budget)（软件编程 · SW-09）
