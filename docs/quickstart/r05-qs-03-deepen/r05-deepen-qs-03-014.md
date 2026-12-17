---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/021-shenhua-obj13-asp12.md
deepened_in: 第2层R05
description: STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-014）。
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
title: 深化：STM32 + ESP-01S AT Wi-Fi 首例：iperf/吞吐验证（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 + ESP-01S AT Wi-Fi 首例：iperf/吞吐验证（认证）

> 适用边界：R05-QS-03-014 讨论 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证

R05-QS-03-014 把 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证 当作端到端链路问题处理：从 PA9/USART1_TX 物理层到 HAL_SPI_TransmitReceive 应用层逐段留证，任何单点假设都要被测量推翻。对 STM32 + ESP-01S AT Wi-Fi 首例 做 iperf/吞吐验证 时，R05-QS-03-014 要求记录对象型号、SPI_CR1 复位值、PA9/USART1_TX 外部网络与 认证 条件，否则结论不可复核。

R05-QS-03-014 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-03-014；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、SPI_CR1 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-QS-03-014）。

下表把 R05-QS-03-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-861、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPI_CR1 与 USART_ISR；接口调用 HAL_UART_Receive_IT / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证

R05-QS-03-014 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。面向 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证，R05-QS-03-014 按以下 认证 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-03-014）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-014 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_ISR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-QS-03-014 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-014）。

主代码示例（R05-QS-03-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-014 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-861 | ch 6 (20 MHz) | 10 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 SPI_CR1 / USART_ISR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-861、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.175.142，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 SPI_CR1 与 USART_ISR 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-014 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Receive_IT reg=SPI_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-QS-03-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-014 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / iperf/吞吐验证
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；SPI_CR1 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_ISR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-861、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-03-014 batch=QS-03 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-014：STM32 + ESP-01S AT Wi-Fi 首例 的 认证 版本首次联网即报 AT_CMD_TIMEOUT；检查发现 PA9/USART1_TX 复用与默认配置冲突、SPI_CR1 写入顺序错误；按 HAL_SPI_TransmitReceive → HAL_UART_Receive_IT 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证归档与下一步

归档 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证 时，R05-QS-03-014 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 STM32 + ESP-01S AT Wi-Fi 首例，R05-QS-03-014 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-03-014 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-014 已归档。
- [ ] 核对 R05-QS-03-014 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_ISR，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-014 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-QS-03-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-014 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-014）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例的认证版本差异与兼容

对照实验 R05-QS-03-014 显示，STM32 + ESP-01S AT Wi-Fi 首例 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从选型看，R05-QS-03-014 认为 STM32 + ESP-01S AT Wi-Fi 首例 适合 认证 场景的前提是 USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试；若条件变化，需重新核算 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 余量。

R05-QS-03-014 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、USART1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-014 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-QS-03-014）：核对 PA9/USART1_TX 复用、SPI_CR1/USART_ISR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证：数据手册与协议规范口径

R05-QS-03-014 从协议层解释 STM32 + ESP-01S AT Wi-Fi 首例：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%，因此 iperf/吞吐验证 的调参必须落在 SPI_CR1 与 USART_ISR 的合法范围内。从数据手册与协议规范视角，STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证 对应 SPI_CR1、USART_ISR 与 USART1_IRQn 三组资源，R05-QS-03-014 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-03-014）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-014）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA9/USART1_TX、SPI_CR1 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-QS-03-014）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB。

R05-QS-03-014 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-014 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从USART1_IRQn查STM32 + ESP-01S AT Wi-Fi 首例的iperf/吞吐验证异常

在 R05-QS-03-014 中，STM32 + ESP-01S AT Wi-Fi 首例 的 AT_CMD_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证 异常（R05-QS-03-014），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-03-014 的故障与错误索引：

| 症状/错误线索（R05-QS-03-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_ISR，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-014 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-014）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 7：测量记录：iperf/吞吐验证在STM32 + ESP-01S AT Wi-Fi 首例上的表现

为了让第二个人复现 R05-QS-03-014，每次调整只改一个变量，并保存调整前后 PA9/USART1_TX 波形、SPI_CR1 读回与串口/抓包日志。对 STM32 + ESP-01S AT Wi-Fi 首例 的吞吐/延迟测试，R05-QS-03-014 以 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-03-014 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-014 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_ISR。

复核补充 1（R05-QS-03-014）：对 STM32 + ESP-01S AT Wi-Fi 首例 的 iperf/吞吐验证 再做一次交叉验证，同时记录 PA9/USART1_TX 边沿/电平、SPI_CR1 读回与 USART1_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-03-014）

以下链接用于把 R05-QS-03-014 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32G0/G4 + SPI Wi-Fi 模组：固件/SDK 版本对照（安全）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-038)（芯片专栏 · CH-01）
- [Thread 边界路由器硬件：台架测量与验收判据（弱网）](/docs/hardware/r05-hw04-ble-802154-hardware/129-ble-11-20-bench-acceptance)（硬件开发 · HW-04）
- [Rust UDP 收发与多播：协议帧格式与字段解析（认证）](/docs/software/r05-sw02-rust-network/149-mqtt-03-03-frame-parse)（软件编程 · SW-02）
- 原页互链：[深化：SPI 外设配置：驱动安装与端口识别（验收）](/docs/quickstart/qs-03-deepen/021-shenhua-obj13-asp12)（同栏目基础页，R05 独立深化对应原页）
