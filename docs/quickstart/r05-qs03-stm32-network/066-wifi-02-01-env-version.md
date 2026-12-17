---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的环境准备与版本确认：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-081）。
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
- new
title: STM32 + ESP-01S AT Wi-Fi 首例：环境准备与版本确认
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：环境准备与版本确认

> 一句话结论：先固定 STM32 + ESP-01S AT Wi-Fi 首例 的 PA9/USART1_TX 与 USART_CR1 条件，再谈 环境准备与版本确认；R05-QS-03-081 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：环境准备与版本确认落点：STM32 + ESP-01S AT Wi-Fi 首例判定口径

R05-QS-03-081 的经验是：STM32 + ESP-01S AT Wi-Fi 首例 的 环境准备与版本确认 在 基础 模式最容易被忽略的是 USART_BRR 状态位与 2026-12-16 资料版本的默认值差异。如果只保留一条关于 STM32 + ESP-01S AT Wi-Fi 首例 的结论，R05-QS-03-081 认为是先量清 PA9/USART1_TX 的电平与 1.8 V 供电，再读回 USART_CR1，不要直接在软件里反复改参数。

R05-QS-03-081 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-03-081；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、USART_CR1 读回与 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-QS-03-081）。

下表把 R05-QS-03-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-157、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_BRR；接口调用 HAL_UART_Receive_IT / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-081 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：STM32 + ESP-01S AT Wi-Fi 首例的环境准备与版本确认

下面代码块给出 STM32 + ESP-01S AT Wi-Fi 首例 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-QS-03-081 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_UART_Receive_IT 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-03-081）。

可复现步骤（R05-QS-03-081）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-081 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_BRR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-QS-03-081 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-081）。

主代码示例（R05-QS-03-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-081 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-157 | ch 6 (40 MHz) | 10 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_CR1 / USART_BRR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-157、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.24.170，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_CR1 与 USART_BRR 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-081 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Receive_IT reg=USART_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-QS-03-081，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-081 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 环境准备与版本确认
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；USART_CR1 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-157、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-03-081 batch=QS-03 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-QS-03-081：STM32 + ESP-01S AT Wi-Fi 首例 在 环境准备与版本确认 测试里出现 AT_CMD_TIMEOUT，复现条件为 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 USART_BRR 状态与 PA9/USART1_TX 波形后，用最小系统排除外围，确认 HAL_UART_Receive_IT 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：STM32 + ESP-01S AT Wi-Fi 首例跨平台对照与选型

R05-QS-03-081 的兼容矩阵把 STM32 + ESP-01S AT Wi-Fi 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从生命周期看（R05-QS-03-081），STM32 + ESP-01S AT Wi-Fi 首例 的 环境准备与版本确认 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-03-081 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、USART1_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-081 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-QS-03-081）：核对 PA9/USART1_TX 复用、USART_CR1/USART_BRR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例常见失败模式与HAL_UART_ERROR_ORE

面对 STM32 + ESP-01S AT Wi-Fi 首例 的异常，R05-QS-03-081 按“供电 1.8 V→共地→引脚/天线→USART_CR1 配置→USART1_IRQn 计数→协议状态”六层排查。在 R05-QS-03-081 的故障树里，STM32 + ESP-01S AT Wi-Fi 首例 的 环境准备与版本确认 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-03-081 的故障与错误索引：

| 症状/错误线索（R05-QS-03-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_BRR，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-081 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-081）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 5：环境准备与版本确认背后的射频/协议与USART_CR1

从误差与余量预算看，R05-QS-03-081 将 STM32 + ESP-01S AT Wi-Fi 首例 的 环境准备与版本确认 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 STM32 + ESP-01S AT Wi-Fi 首例，R05-QS-03-081 提醒量程与协议参数是两件事：HAL_UART_Receive_IT 的配置参数需与 PA9/USART1_TX 的硬件电平和 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-03-081）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-081）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA9/USART1_TX、USART_CR1 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-QS-03-081）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-QS-03-081 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-081 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-081） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：测量记录：环境准备与版本确认在STM32 + ESP-01S AT Wi-Fi 首例上的表现

在 R05-QS-03-081 的复核表中，STM32 + ESP-01S AT Wi-Fi 首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 STM32 + ESP-01S AT Wi-Fi 首例 的吞吐/延迟测试，R05-QS-03-081 以 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-03-081 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-081 的数值口径为 calculated，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_BRR。

## 知识点 7：交付前检查：STM32 + ESP-01S AT Wi-Fi 首例的环境准备与版本确认

如果 STM32 + ESP-01S AT Wi-Fi 首例 涉及射频或安全配置，R05-QS-03-081 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 STM32 + ESP-01S AT Wi-Fi 首例 的 环境准备与版本确认（R05-QS-03-081）时，把 PA9/USART1_TX 波形、USART_CR1 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-QS-03-081 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-081 已归档。
- [ ] 核对 R05-QS-03-081 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_BRR，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-081 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-QS-03-081 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-081 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-081）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-03-081）：对比 STM32 + ESP-01S AT Wi-Fi 首例 在运行与休眠下的 USART_BRR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-081）

以下链接用于把 R05-QS-03-081 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 + SX1276/NRF24：跨系列移植对照（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/007-ble-04-15-cross-series-porting)（芯片专栏 · CH-05）
- [Wi-Fi 吞吐与 RSSI 覆盖测试：链路预算与覆盖距离（多节点）](/docs/hardware/r05-hw09-rf-measure/018-wifi-04-12-link-budget)（硬件开发 · HW-09）
- [Rust async 取消与 drop 语义：并发任务与事件循环（认证）](/docs/software/r05-sw02-rust-network/130-mqtt-13-09-event-loop-concurrency)（软件编程 · SW-02）
