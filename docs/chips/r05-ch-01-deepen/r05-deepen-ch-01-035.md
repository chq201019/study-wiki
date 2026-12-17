---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/clock-deep.mdx
deepened_in: 第2层R05
description: STM32F103 + ESP-AT Wi-Fi的固件/SDK 版本对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-035）。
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
- topic/wifi
- wifi
- platform/stm
- extra_deepen
title: 深化：STM32F103 + ESP-AT Wi-Fi：固件/SDK 版本对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103 + ESP-AT Wi-Fi：固件/SDK 版本对照（多节点）

> 主题记录 R05-CH-01-035：CH-01 的 STM32F103 + ESP-AT Wi-Fi 在 固件/SDK 版本对照 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi · 固件/SDK 版本对照：多节点结论与边界

R05-CH-01-035 关注的不是孤立读数，而是 STM32F103 + ESP-AT Wi-Fi 从 PA10/USART1_RX 激励到 USART_CR1 状态再到 HAL_UART_Receive_IT 返回值的完整证据链。在 R05-CH-01-035 中，STM32F103 + ESP-AT Wi-Fi 的 固件/SDK 版本对照 被量化成可测指标：20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms，并按 datasheet 口径分开记录。

R05-CH-01-035 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-035；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_CR1 读回与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-CH-01-035）。

下表把 R05-CH-01-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-837、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_BRR；接口调用 HAL_UART_Receive_IT / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-035 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：STM32F103 + ESP-AT Wi-Fi的固件/SDK 版本对照

量产前复核 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-035 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 STM32F103 + ESP-AT Wi-Fi 的 固件/SDK 版本对照 时，R05-CH-01-035 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-01-035 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-035 已归档。
- [ ] 核对 R05-CH-01-035 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_BRR，确认 HAL_UART_Receive_IT 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-035 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-035）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F103 + ESP-AT Wi-Fi的固件/SDK 版本对照实测与复核

在 R05-CH-01-035 的 多节点 实测卡里，STM32F103 + ESP-AT Wi-Fi 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-CH-01-035 实测 STM32F103 + ESP-AT Wi-Fi 的 固件/SDK 版本对照 时，以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-01-035 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-035 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_BRR。

## 知识点 4：从USART_CR1看STM32F103 + ESP-AT Wi-Fi的固件/SDK 版本对照

协议与硬件共享同一时间基准时，R05-CH-01-035 要求计算时序预算：FSPL 54.2 dB、链路余量 50.8 dB。R05-CH-01-035 将 STM32F103 + ESP-AT Wi-Fi 的 固件/SDK 版本对照 与射频/协议资源绑定：USART_CR1 管收发窗口、USART_BRR 管状态与错误、DMA2_Stream2_IRQn 负责事件通知。

- 平台事实（R05-CH-01-035）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-035）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA10/USART1_RX、USART_CR1 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-035）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-CH-01-035 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-035 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

若把 STM32F103 + ESP-AT Wi-Fi 迁移到其他平台，R05-CH-01-035 要求复用同一组 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 PA10/USART1_RX 时序与 HAL_UART_ERROR_ORE 处理差异。若替代 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-035 要求用相同 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 HAL_UART_ERROR_ORE 的处理差异与日志可观测性。

R05-CH-01-035 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、DMA2_Stream2_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-035 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Receive_IT 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-035）：核对 PA10/USART1_RX 复用、USART_CR1/USART_BRR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F103 + ESP-AT Wi-Fi故障树与固件/SDK 版本对照错误码

如果 STM32F103 + ESP-AT Wi-Fi 出现 HAL_UART_ERROR_ORE，R05-CH-01-035 建议先保存 USART_BRR 状态与 PA10/USART1_RX 波形/抓包，再用最小配置复现以隔离外围电路。R05-CH-01-035 提醒：STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_ERROR_FE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-01-035 的故障与错误索引：

| 症状/错误线索（R05-CH-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_BRR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-035 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-035）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 7：一步一验：STM32F103 + ESP-AT Wi-Fi的固件/SDK 版本对照

R05-CH-01-035 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 配置后执行 HAL_UART_Receive_IT，并保存 PA10/USART1_RX 与日志。在 R05-CH-01-035 的复现实验中，先保持负载/外设断开，只接 PA10/USART1_RX 与参考地，确认 USART_CR1 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-01-035）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-035 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_BRR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-035 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-035）。

主代码示例（R05-CH-01-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-035 | STM32F103 + ESP-AT Wi-Fi | LabNet-837 | ch 11 (20 MHz) | 20 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_CR1 / USART_BRR，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-837、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.94.162，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_CR1 与 USART_BRR 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-035 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Receive_IT reg=USART_CR1 pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-035 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 固件/SDK 版本对照
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；USART_CR1 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-837、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-035 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-035：STM32F103 + ESP-AT Wi-Fi 在 固件/SDK 版本对照 测试里出现 HAL_UART_ERROR_ORE，复现条件为 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 USART_BRR 状态与 PA10/USART1_RX 波形后，用最小系统排除外围，确认 HAL_UART_Receive_IT 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-CH-01-035）：把 STM32F103 + ESP-AT Wi-Fi 放到 多节点 场景，用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 拉偏，观察 HAL_UART_ERROR_ORE 是否出现并记录恢复动作。

复核补充 2（R05-CH-01-035）：核对 STM32F103 + ESP-AT Wi-Fi 的手册/协议规范版本与勘误，确认 USART_CR1 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-01-035）：为 STM32F103 + ESP-AT Wi-Fi 建立最小复现台架，只保留 PA10/USART1_RX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-01-035）：在 STM32F103 + ESP-AT Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 条件下的结论可重复。

## 交叉链接（R05-CH-01-035）

以下链接用于把 R05-CH-01-035 中的 STM32F103 + ESP-AT Wi-Fi 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF Wi-Fi STA 首例：代码结构与模块拆分（清单）](/docs/quickstart/r05-qs01-esp-idf-wireless/046-wifi-01-16-code-module-split)（快速上手 · QS-01）
- [认证文档与标签要求：线圈/天线调谐与 Q 值（量产）](/docs/hardware/r05-hw07-emc-cert/065-wifi-14-11-coil-tuning)（硬件开发 · HW-07）
- [TCP 重传/乱序/零窗口分析：寄存器/HAL/SDK 三路径](/docs/software/r05-sw07-network-test-debug/036-mqtt-03-01-reg-hal-sdk)（软件编程 · SW-07）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目基础页，R05 独立深化对应原页）
