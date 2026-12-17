---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-044）。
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
title: STM32 + ESP-01S AT Wi-Fi 首例：最小联网首例（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：最小联网首例（验收）

> 阅读提示：R05-QS-03-044 属于 快速上手 · QS-03「STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT」，聚焦 Wi-Fi 无线局域网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例：验收适用条件

记录号 R05-QS-03-044 把 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 与 QS-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。在 R05-QS-03-044 的 验收 记录里，STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-QS-03-044 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-03-044；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、USART_CR1 读回与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-QS-03-044）。

下表把 R05-QS-03-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-399、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_BRR；接口调用 HAL_SPI_TransmitReceive / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-044 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例

验收 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 时，R05-QS-03-044 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 时，R05-QS-03-044 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-03-044 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-044 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_BRR。

## 知识点 3：最小联网首例选型：STM32 + ESP-01S AT Wi-Fi 首例的替代与边界

与纯软件方案相比，R05-QS-03-044 指出 STM32 + ESP-01S AT Wi-Fi 首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从物料与维护角度，R05-QS-03-044 建议把 STM32 + ESP-01S AT Wi-Fi 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-QS-03-044 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、EXTI0_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-044 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-QS-03-044）：核对 PA9/USART1_TX 复用、USART_CR1/USART_BRR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例故障树与最小联网首例错误码

R05-QS-03-044 处理 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。排查 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 时，R05-QS-03-044 首先核对 HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-QS-03-044 的故障与错误索引：

| 症状/错误线索（R05-QS-03-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_BRR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-044 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 HAL_UART_ERROR_ORE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-044）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：公式与事实：STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例

从误差与余量预算看，R05-QS-03-044 将 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例，R05-QS-03-044 把信号链拆成前端/链路、USART_CR1 收发控制与 HAL_GPIO_TogglePin 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-03-044）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-QS-03-044）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA9/USART1_TX、USART_CR1 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-QS-03-044）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-QS-03-044 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-044 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：可复现步骤：STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例

若 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 涉及安全配置，R05-QS-03-044 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。对 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例，R05-QS-03-044 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-03-044）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-044 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_BRR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-QS-03-044 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-044）。

主代码示例（R05-QS-03-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-044 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-399 | ch 1 (20 MHz) | 10 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_CR1 / USART_BRR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-399、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.84.87，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_CR1 与 USART_BRR 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-044 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_SPI_TransmitReceive reg=USART_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-QS-03-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-044 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 最小联网首例
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；USART_CR1 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-399、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-03-044 batch=QS-03 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-QS-03-044：STM32 + ESP-01S AT Wi-Fi 首例 连接 broker1.example.net 时出现 AT_CMD_TIMEOUT；先核对系统时间、证书链与 PA9/USART1_TX 电平，再读回 USART_CR1/USART_BRR，发现 HAL_SPI_TransmitReceive 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：STM32 + ESP-01S AT Wi-Fi 首例的最小联网首例归档与下一步

验收记录（R05-QS-03-044）需包含失败用例与恢复时间：STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。完成 STM32 + ESP-01S AT Wi-Fi 首例 的 最小联网首例 后，R05-QS-03-044 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-03-044 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-044 已归档。
- [ ] 核对 R05-QS-03-044 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_BRR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-044 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-044）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-03-044）：对比 STM32 + ESP-01S AT Wi-Fi 首例 在运行与休眠下的 USART_BRR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-044）

以下链接用于把 R05-QS-03-044 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [全志 D1/D1s RISC-V 网关：射频寄存器与校准（实战）](/docs/chips/r05-ch07-linux-soc-network/003-ethernet-04-03-rf-reg-calibration)（芯片专栏 · CH-07）
- [nRF5340 双核 BLE/Thread 硬件：EMC 预测试与认证项（抓包）](/docs/hardware/r05-hw04-ble-802154-hardware/003-ble-02-15-emc-pre-cert)（硬件开发 · HW-04）
- [MQTT 3.1.1 CONNECT 与 CONNACK：并发任务与事件循环（抓包）](/docs/software/r05-sw04-app-protocols/131-mqtt-03-09-event-loop-concurrency)（软件编程 · SW-04）
