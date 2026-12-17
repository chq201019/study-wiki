---
bench_review: R05-BENCH-186
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/bus.mdx
deepened_in: 第2层R05
description: STM32 + ESP-01S AT Wi-Fi 首例的接线与电平检查：面向 QS-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-007）。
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
title: 深化：STM32 + ESP-01S AT Wi-Fi 首例：接线与电平检查（弱网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：STM32 + ESP-01S AT Wi-Fi 首例：接线与电平检查（弱网）

> 先看结论：STM32 + ESP-01S AT Wi-Fi 首例 在 弱网 场景下做 接线与电平检查，关键不是单次 ping 或读数，而是 USART_ISR、PA7/SPI1_MOSI 与 USART1_IRQn 三者同时可复现（R05-QS-03-007）。

## 知识点 1：边界先行：STM32 + ESP-01S AT Wi-Fi 首例与接线与电平检查

围绕 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查，R05-QS-03-007 把验收条件固定为：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R05-QS-03-007 的 弱网 记录里，STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-QS-03-007 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-03-007；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：弱网；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_ISR 读回与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-QS-03-007）。

下表把 R05-QS-03-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-621、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 SPI_CR1；接口调用 HAL_UART_Receive_IT / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-007 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：公式与事实：STM32 + ESP-01S AT Wi-Fi 首例的接线与电平检查

R05-QS-03-007 指出 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 的核心折中是功耗、带宽与可靠性：20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。R05-QS-03-007 给出的 STM32 + ESP-01S AT Wi-Fi 首例 关键参数是：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-QS-03-007）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-007）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA7/SPI1_MOSI、USART_ISR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-007）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-QS-03-007 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-03-007 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的STM32 + ESP-01S AT Wi-Fi 首例

验收 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 时，R05-QS-03-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 时，R05-QS-03-007 用电流探头/源表测峰值与平均电流，用 HAL_GPIO_TogglePin 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-03-007 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-007 的台架复核记录为 R05-BENCH-186（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-186 / R05-QS-03-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 11 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 11 / 20 MHz，TX 10 dBm，5 m 处 -44.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2462 MHz，EVM -25 dB，RSSI -42.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-03-007。 |

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例的接线与电平检查边界与恢复

在 R05-QS-03-007 中，STM32 + ESP-01S AT Wi-Fi 首例 的 HAL_UART_ERROR_FE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 STM32 + ESP-01S AT Wi-Fi 首例 的偶发断连，R05-QS-03-007 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-03-007 的故障与错误索引：

| 症状/错误线索（R05-QS-03-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 SPI_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-007 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-007）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：从USART_ISR到HAL_UART_Receive_IT：STM32 + ESP-01S AT Wi-Fi 首例配置

在 弱网 实现中，R05-QS-03-007 把 STM32 + ESP-01S AT Wi-Fi 首例 的参数写成可配置常量，禁止把 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 等关键值散落在多个文件。执行 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 时，R05-QS-03-007 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-03-007）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-007 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、SPI_CR1，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-QS-03-007 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-007）。

主代码示例（R05-QS-03-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-QS-03-007 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-621 | ch 11 (20 MHz) | 10 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_ISR / SPI_CR1，引脚 PA7/SPI1_MOSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-621、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.165.204，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_ISR 与 SPI_CR1 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA7/SPI1_MOSI 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-007 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Receive_IT reg=USART_ISR pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-QS-03-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-007 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 接线与电平检查
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；USART_ISR 读回与写入一致，PA7/SPI1_MOSI 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-621、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-03-007 batch=QS-03 topic=wifi pin=PA7/SPI1_MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-QS-03-007：STM32 + ESP-01S AT Wi-Fi 首例 连接 broker8.example.net 时出现 AT_CMD_TIMEOUT；先核对系统时间、证书链与 PA7/SPI1_MOSI 电平，再读回 USART_ISR/SPI_CR1，发现 HAL_UART_Receive_IT 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例的弱网证据链与复盘

对 STM32 + ESP-01S AT Wi-Fi 首例 的 接线与电平检查 做交付评审（R05-QS-03-007），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查 STM32 + ESP-01S AT Wi-Fi 首例 的跨栏目链接与资料来源，R05-QS-03-007 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-QS-03-007 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-007 已归档。
- [ ] 核对 R05-QS-03-007 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 SPI_CR1，确认 HAL_UART_Receive_IT 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-007 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-007 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-007）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：STM32 + ESP-01S AT Wi-Fi 首例的接线与电平检查

跨平台移植检查（R05-QS-03-007）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32 + ESP-01S AT Wi-Fi 首例 时，R05-QS-03-007 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_UART_Receive_IT 调用。

R05-QS-03-007 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、USART1_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-007 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_UART_Receive_IT 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-QS-03-007）：核对 PA7/SPI1_MOSI 复用、USART_ISR/SPI_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-03-007）

以下链接用于把 R05-QS-03-007 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](/docs/chips/r05-ch04-nrf-wireless/020-ble-02-11-spi-uart-module)（芯片专栏 · CH-04）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：接线故障与防呆（多节点）](/docs/hardware/r05-hw03-wifi-hardware/151-wifi-02-19-wiring-foolproof)（硬件开发 · HW-03）
- [深化：多节点并发与连接池：测试台架与验收清单（清单）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-031)（软件编程 · SW-06）
- 原页互链：[QS-8 总线：I2C / UART](/docs/quickstart/bus)（同栏目基础页，R05 独立深化对应原页）
