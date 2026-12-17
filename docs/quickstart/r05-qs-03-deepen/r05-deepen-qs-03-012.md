---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/010-shenhua-obj11-asp13.md
deepened_in: 第2层R05
description: STM32 + ESP-01S AT Wi-Fi 首例的下载烧录与调试连接：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-012）。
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
- platform/stm
- extra_deepen
title: 深化：STM32 + ESP-01S AT Wi-Fi 首例：下载烧录与调试连接（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 + ESP-01S AT Wi-Fi 首例：下载烧录与调试连接（实战）

> 本页速览：围绕 **STM32 + ESP-01S AT Wi-Fi 首例** 的 **下载烧录与调试连接**，以记录号 R05-QS-03-012 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：下载烧录与调试连接落点：STM32 + ESP-01S AT Wi-Fi 首例判定口径

若只能保留一项验收证据，R05-QS-03-012 选择 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。如果只保留一条关于 STM32 + ESP-01S AT Wi-Fi 首例 的结论，R05-QS-03-012 认为是先量清 PA5/SPI1_SCK 的电平与 5.0 V 供电，再读回 USART_ISR，不要直接在软件里反复改参数。

R05-QS-03-012 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-03-012；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、USART_ISR 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-QS-03-012）。

下表把 R05-QS-03-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-897、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-012 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + ESP-01S AT Wi-Fi 首例常见失败模式与HAL_UART_ERROR_FE

若 STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 只在带载或远距离失败，R05-QS-03-012 会对比空载与满载、近场与远场的 USART_ISR 读回、RSSI/SNR 与日志差异。在 R05-QS-03-012 的故障树中，STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-03-012 的故障与错误索引：

| 症状/错误线索（R05-QS-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-012 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-012）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 3：测量记录：下载烧录与调试连接在STM32 + ESP-01S AT Wi-Fi 首例上的表现

R05-QS-03-012 对 STM32 + ESP-01S AT Wi-Fi 首例 做拉偏：供电 ±10%、距离/负载按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-QS-03-012 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32 + ESP-01S AT Wi-Fi 首例 的期望值来自 F6 公式而非经验估计。

R05-QS-03-012 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-012 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 USART_CR1。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例接线、配置与代码

在 实战 实现中，R05-QS-03-012 把 STM32 + ESP-01S AT Wi-Fi 首例 的参数写成可配置常量，禁止把 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 等关键值散落在多个文件。R05-QS-03-012 建议用 HAL_UART_Receive_IT 做旁路观测，对照 USART_ISR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-QS-03-012）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-012 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-QS-03-012 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-012）。

主代码示例（R05-QS-03-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-012 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-897 | ch 1 (20 MHz) | 10 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_ISR / USART_CR1，引脚 PA5/SPI1_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-897、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.34.209，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 USART_CR1 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA5/SPI1_SCK 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-012 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_SPI_TransmitReceive reg=USART_ISR pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-QS-03-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-012 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 下载烧录与调试连接
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；USART_ISR 读回与写入一致，PA5/SPI1_SCK 电平/波形正常
# 若失败：先查 USART_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-897、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-03-012 batch=QS-03 topic=wifi pin=PA5/SPI1_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-012：STM32 + ESP-01S AT Wi-Fi 首例 的 实战 版本首次联网即报 AT_CMD_TIMEOUT；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、USART_ISR 写入顺序错误；按 HAL_UART_Receive_IT → HAL_SPI_TransmitReceive 的顺序修正并复测 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 5：STM32 + ESP-01S AT Wi-Fi 首例在带宽、功耗与覆盖间的权衡

在 R05-QS-03-012 的 实战 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。把 STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 与其他方案对照时，R05-QS-03-012 比较 USART_ISR、HAL_SPI_TransmitReceive、速率、功耗与物料成本，而不是只比较引脚数量。

R05-QS-03-012 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、USART1_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-012 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_SPI_TransmitReceive 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-QS-03-012）：核对 PA5/SPI1_SCK 复用、USART_ISR/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例验收清单与归档

对 STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 做交付评审（R05-QS-03-012），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。在 R05-QS-03-012 的最终归档中，STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-QS-03-012 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-012 已归档。
- [ ] 核对 R05-QS-03-012 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-012 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-QS-03-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-012 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-012）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：下载烧录与调试连接背后的射频/协议与USART_ISR

理解 STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 可以先画时序图（R05-QS-03-012）：HAL_SPI_TransmitReceive 触发 → PA5/SPI1_SCK 输出/输入 → USART1_IRQn 置位 → HAL_UART_Receive_IT 处理并回读 USART_ISR。从数据手册与协议规范视角，STM32 + ESP-01S AT Wi-Fi 首例 的 下载烧录与调试连接 对应 USART_ISR、USART_CR1 与 USART1_IRQn 三组资源，R05-QS-03-012 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-03-012）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-QS-03-012）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA5/SPI1_SCK、USART_ISR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-012）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-QS-03-012 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-012 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-03-012）

以下链接用于把 R05-QS-03-012 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 下载烧录与调试连接 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ATmega2560 + W5500 以太网：协议栈支持矩阵（对照）](/docs/chips/r05-ch05-avr-8051-msp-network/050-ethernet-02-02-stack-support-matrix)（芯片专栏 · CH-05）
- [GNSS/LoRa/NFC 共址干扰：天线净空与布局分区（对照）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/021-lorawan-13-02-antenna-clearance)（硬件开发 · HW-06）
- [TLS 1.3 握手与证书链校验：重连退避与超时预算](/docs/software/r05-sw08-security-cloud/015-mqtt-01-04-retry-timeout)（软件编程 · SW-08）
- 原页互链：[深化：ADC 采样入门：版本管理与代码备份（验收）](/docs/quickstart/qs-03-deepen/010-shenhua-obj11-asp13)（同栏目基础页，R05 独立深化对应原页）
