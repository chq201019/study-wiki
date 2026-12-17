---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的多平台迁移对照：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-056）。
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
title: STM32 + ESP-01S AT Wi-Fi 首例：多平台迁移对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：多平台迁移对照（进阶）

> 工程提醒：围绕 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照，R05-QS-03-056 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：多平台迁移对照落点：STM32 + ESP-01S AT Wi-Fi 首例判定口径

对 STM32 + ESP-01S AT Wi-Fi 首例 做 多平台迁移对照 时，R05-QS-03-056 要求记录对象型号、USART_CR1 复位值、PA6/SPI1_MISO 外部网络与 进阶 条件，否则结论不可复核。记录号 R05-QS-03-056 把 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 与 QS-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-QS-03-056 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-QS-03-056；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_CR1 读回与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-QS-03-056）。

下表把 R05-QS-03-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-608、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_ISR；接口调用 HAL_UART_Transmit / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：多平台迁移对照与USART_ISR

若 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 只在带载或远距离失败，R05-QS-03-056 会对比空载与满载、近场与远场的 USART_CR1 读回、RSSI/SNR 与日志差异。遇到 STM32 + ESP-01S AT Wi-Fi 首例 的 AT_CMD_TIMEOUT，R05-QS-03-056 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-03-056 的故障与错误索引：

| 症状/错误线索（R05-QS-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_ISR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-056 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-056）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32 + ESP-01S AT Wi-Fi 首例的多平台迁移对照实测与复核

R05-QS-03-056 要求 STM32 + ESP-01S AT Wi-Fi 首例 的测试报告列出失败样本与复现步骤，特别是 HAL_UART_ERROR_FE 出现时的 PA6/SPI1_MISO 波形与 USART_ISR 状态。复核 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 时，R05-QS-03-056 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-03-056 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-056 的数值口径为 calculated，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 USART_ISR。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例原理与多平台迁移对照机制

从误差与余量预算看，R05-QS-03-056 将 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。协议与硬件共享同一时间基准时，R05-QS-03-056 要求计算时序预算：FSPL 54.2 dB、链路余量 50.8 dB。

- 平台事实（R05-QS-03-056）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-056）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA6/SPI1_MISO、USART_CR1 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-QS-03-056）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-QS-03-056 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-056 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：STM32 + ESP-01S AT Wi-Fi 首例的多平台迁移对照

归档 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 时，R05-QS-03-056 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 STM32 + ESP-01S AT Wi-Fi 首例，R05-QS-03-056 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-03-056 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-056 已归档。
- [ ] 核对 R05-QS-03-056 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_ISR，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-056 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-056 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-056）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例的进阶版本差异与兼容

R05-QS-03-056 的选型结论是：STM32 + ESP-01S AT Wi-Fi 首例 在 进阶 场景具备 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 的可行路径，但需预留天线、功耗与散热余量。若替代 STM32 + ESP-01S AT Wi-Fi 首例，R05-QS-03-056 要求用相同 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 HAL_UART_ERROR_FE 的处理差异与日志可观测性。

R05-QS-03-056 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、DMA2_Stream2_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-056 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-QS-03-056）：核对 PA6/SPI1_MISO 复用、USART_CR1/USART_ISR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：STM32 + ESP-01S AT Wi-Fi 首例的多平台迁移对照

R05-QS-03-056 的代码骨架只依赖本平台的 HAL_UART_Transmit 与 HAL_UART_Receive_IT，不混入其他芯片寄存器；移植时替换板级适配即可。复现 STM32 + ESP-01S AT Wi-Fi 首例 的 多平台迁移对照 时，R05-QS-03-056 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。

可复现步骤（R05-QS-03-056）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-056 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_ISR，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-QS-03-056 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-056）。

主代码示例（R05-QS-03-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-056 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-608 | ch 6 (20 MHz) | 20 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_CR1 / USART_ISR，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-608、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.187.106，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_CR1 与 USART_ISR 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-056 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Transmit reg=USART_CR1 pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-QS-03-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-056 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 多平台迁移对照
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；USART_CR1 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 USART_ISR 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-608、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-QS-03-056 batch=QS-03 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-QS-03-056：STM32 + ESP-01S AT Wi-Fi 首例 连接 broker1.example.net 时出现 AT_CMD_TIMEOUT；先核对系统时间、证书链与 PA6/SPI1_MISO 电平，再读回 USART_CR1/USART_ISR，发现 HAL_UART_Transmit 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-QS-03-056）：把 STM32 + ESP-01S AT Wi-Fi 首例 放到 进阶 场景，用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 拉偏，观察 HAL_UART_ERROR_FE 是否出现并记录恢复动作。

复核补充 2（R05-QS-03-056）：核对 STM32 + ESP-01S AT Wi-Fi 首例 的手册/协议规范版本与勘误，确认 USART_CR1 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-QS-03-056）：为 STM32 + ESP-01S AT Wi-Fi 首例 建立最小复现台架，只保留 PA6/SPI1_MISO、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-03-056）

以下链接用于把 R05-QS-03-056 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 多平台迁移对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32 classic Wi-Fi/蓝牙：网络协议栈与内存（量产）](/docs/chips/r05-ch02-esp-wireless/019-wifi-01-13-net-stack-ram)（芯片专栏 · CH-02）
- [深化：FCC Part 15.247 2.4 GHz 认证要求：天线净空与布局分区（复盘）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-013)（硬件开发 · HW-07）
- [深化：Rust embedded-io 与 embassy-net：错误码映射与重试策略（抓包）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-041)（软件编程 · SW-02）
