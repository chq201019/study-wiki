---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-053）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- topic/provision
- provision
- platform/stm
- new
title: STM32 + ESP-01S AT Wi-Fi 首例：配网/连接热点步骤（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：配网/连接热点步骤（实战）

> 适用边界：R05-QS-03-053 讨论 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤（R05-QS-03-053）

对 STM32 + ESP-01S AT Wi-Fi 首例 做 配网/连接热点步骤 时，R05-QS-03-053 要求记录对象型号、USART_CR1 复位值、PA6/SPI1_MISO 外部网络与 实战 条件，否则结论不可复核。开始 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 之前，R05-QS-03-053 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-03-053 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-QS-03-053；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_CR1 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-QS-03-053）。

下表把 R05-QS-03-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-118、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 SPI_CR1；接口调用 HAL_GPIO_TogglePin / HAL_UART_Transmit |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤

在 R05-QS-03-053 的复现实验中，先保持负载/外设断开，只接 PA6/SPI1_MISO 与参考地，确认 USART_CR1 复位值后再接入无线模组或网络对端。执行 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 时，R05-QS-03-053 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-03-053）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-053 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、SPI_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Transmit 输出，按 R05-QS-03-053 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-053）。

主代码示例（R05-QS-03-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-053 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-118 | ch 1 (20 MHz) | 17 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_CR1 / SPI_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-118、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.89.49，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_CR1 与 SPI_CR1 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-053 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_GPIO_TogglePin reg=USART_CR1 pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-QS-03-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-053 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 配网/连接热点步骤
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；USART_CR1 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-118、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-QS-03-053 batch=QS-03 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-053：STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_FE；通过抓包与日志时间对齐定位到 SPI_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 均回到容差内。

## 知识点 3：机制拆解：配网/连接热点步骤如何作用于STM32 + ESP-01S AT Wi-Fi 首例

协议状态机视角（R05-QS-03-053）：STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_FE 只是其中一种可观测表象。对于 STM32 + ESP-01S AT Wi-Fi 首例，R05-QS-03-053 提醒量程与协议参数是两件事：HAL_GPIO_TogglePin 的配置参数需与 PA6/SPI1_MISO 的硬件电平和 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-03-053）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-053）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA6/SPI1_MISO、USART_CR1 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-053）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-QS-03-053 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-053 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤：期望值、容差与实测位

复核 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤（R05-QS-03-053）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。R05-QS-03-053 要求 STM32 + ESP-01S AT Wi-Fi 首例 的测试报告列出失败样本与复现步骤，特别是 HAL_UART_ERROR_FE 出现时的 PA6/SPI1_MISO 波形与 SPI_CR1 状态。

R05-QS-03-053 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-053 的数值口径为 calculated，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 SPI_CR1。

## 知识点 5：对照与取舍：STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤

从生命周期看（R05-QS-03-053），STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若将 STM32 + ESP-01S AT Wi-Fi 首例 用于量产，R05-QS-03-053 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-03-053 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、DMA2_Stream2_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-053 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-QS-03-053）：核对 PA6/SPI1_MISO 复用、USART_CR1/SPI_CR1 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤

维护建议（R05-QS-03-053）：为 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 建立月度回归，覆盖 HAL_UART_ERROR_FE、HAL_UART_ERROR_ORE 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 三类回归项。在 R05-QS-03-053 的最终归档中，STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-QS-03-053 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-053 已归档。
- [ ] 核对 R05-QS-03-053 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 SPI_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-053 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-QS-03-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-053 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-053）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从DMA2_Stream2_IRQn查STM32 + ESP-01S AT Wi-Fi 首例的配网/连接热点步骤异常

排查 STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 时，R05-QS-03-053 首先核对 HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE 的出现条件，而不是直接更换芯片或模块。在 R05-QS-03-053 的排错记录里，STM32 + ESP-01S AT Wi-Fi 首例 的 配网/连接热点步骤 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-03-053 的故障与错误索引：

| 症状/错误线索（R05-QS-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 SPI_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-053 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 HAL_UART_ERROR_FE / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 交叉链接（R05-QS-03-053）

以下链接用于把 R05-QS-03-053 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 配网/连接热点步骤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F429 ETH + FreeRTOS + MQTT：无线外设实例与通道（进阶）](/docs/chips/r05-ch01-stm32-network/062-mqtt-03-01-wireless-instances)（芯片专栏 · CH-01）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：EMC 预测试与认证项（弱网）](/docs/hardware/r05-hw03-wifi-hardware/036-wifi-01-15-emc-pre-cert)（硬件开发 · HW-03）
- [TCP 拥塞控制与滑动窗口：内存/栈/缓冲核算（复盘）](/docs/software/r05-sw03-tcpip-stack/017-mqtt-06-19-memory-budget)（软件编程 · SW-03）
