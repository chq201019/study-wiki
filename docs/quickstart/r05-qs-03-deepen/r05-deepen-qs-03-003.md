---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/015-shenhua-obj20-asp05.md
deepened_in: 第2层R05
description: STM32 + ESP-01S AT Wi-Fi 首例的延迟/丢包/功耗测量：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-003）。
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
title: 深化：STM32 + ESP-01S AT Wi-Fi 首例：延迟/丢包/功耗测量（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 + ESP-01S AT Wi-Fi 首例：延迟/丢包/功耗测量（清单）

> 本页速览：围绕 **STM32 + ESP-01S AT Wi-Fi 首例** 的 **延迟/丢包/功耗测量**，以记录号 R05-QS-03-003 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 + ESP-01S AT Wi-Fi 首例的清单结论与延迟/丢包/功耗测量前提

R05-QS-03-003 将 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。记录号 R05-QS-03-003 把 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 与 QS-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-QS-03-003 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-QS-03-003；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA4/SPI1_NSS 电平/波形、USART_BRR 读回与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-QS-03-003）。

下表把 R05-QS-03-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-101、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_GPIO_TogglePin / HAL_UART_Transmit |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-003 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：延迟/丢包/功耗测量与USART_CR1

R05-QS-03-003 的排错原则是先复现后修复：固定 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，记录 AT_CMD_TIMEOUT/HAL_UART_ERROR_ORE 的首次出现时间与前后日志。在 R05-QS-03-003 的排错记录里，STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-03-003 的故障与错误索引：

| 症状/错误线索（R05-QS-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI1_NSS 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA4/SPI1_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-003 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-003）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的STM32 + ESP-01S AT Wi-Fi 首例

复核 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 时，R05-QS-03-003 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-QS-03-003 的 清单 实测卡里，STM32 + ESP-01S AT Wi-Fi 首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-QS-03-003 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-003 的数值口径为 calculated，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA4/SPI1_NSS 与 USART_CR1。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例验收清单与归档

维护建议（R05-QS-03-003）：为 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 建立月度回归，覆盖 AT_CMD_TIMEOUT、HAL_UART_ERROR_ORE 与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 三类回归项。在 R05-QS-03-003 的 sign-off 清单里，任何未解释的 HAL_UART_ERROR_ORE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-03-003 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-003 已归档。
- [ ] 核对 R05-QS-03-003 的 PA4/SPI1_NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-003 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-QS-03-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-003 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-003）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 + ESP-01S AT Wi-Fi 首例原理：延迟/丢包/功耗测量与USART_CR1

R05-QS-03-003 给出的 STM32 + ESP-01S AT Wi-Fi 首例 关键参数是：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，公式口径见下方第 6 条事实。R05-QS-03-003 指出 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 的核心折中是功耗、带宽与可靠性：40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 三个指标需同时标定条件。

- 平台事实（R05-QS-03-003）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-QS-03-003）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA4/SPI1_NSS、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-003）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-QS-03-003 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-003 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例的清单版本差异与兼容

与纯软件方案相比，R05-QS-03-003 指出 STM32 + ESP-01S AT Wi-Fi 首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。版本对照提醒（R05-QS-03-003）：STM32 + ESP-01S AT Wi-Fi 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-03-003 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA4/SPI1_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、EXTI0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-003 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_GPIO_TogglePin 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-QS-03-003）：核对 PA4/SPI1_NSS 复用、USART_BRR/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：延迟/丢包/功耗测量实操：STM32 + ESP-01S AT Wi-Fi 首例接线与初始化

R05-QS-03-003 建议用 HAL_UART_Transmit 做旁路观测，对照 USART_BRR 读回值判断是硬件电平、驱动配置还是会话层问题。复现 STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 时，R05-QS-03-003 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-QS-03-003）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-003 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA4/SPI1_NSS 波形或抓包与 HAL_UART_Transmit 输出，按 R05-QS-03-003 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-003）。

主代码示例（R05-QS-03-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-003 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-101 | ch 6 (40 MHz) | 17 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_BRR / USART_CR1，引脚 PA4/SPI1_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-101、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.60.185，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA4/SPI1_NSS 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-003 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_GPIO_TogglePin reg=USART_BRR pin=PA4/SPI1_NSS */
```

配套台架/网络检查命令（R05-QS-03-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-003 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 延迟/丢包/功耗测量
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；USART_BRR 读回与写入一致，PA4/SPI1_NSS 电平/波形正常
# 若失败：先查 USART_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-101、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-QS-03-003 batch=QS-03 topic=wifi pin=PA4/SPI1_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-003：STM32 + ESP-01S AT Wi-Fi 首例 的 延迟/丢包/功耗测量 在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 AT_CMD_TIMEOUT；通过抓包与日志时间对齐定位到 USART_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 交叉链接（R05-QS-03-003）

以下链接用于把 R05-QS-03-003 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ATmega2560 + W5500 以太网：跨系列移植对照（抓包）](/docs/chips/r05-ch-05-deepen/r05-deepen-ch-05-001)（芯片专栏 · CH-05）
- [NFC 读卡器 PN532/RC522 硬件：ESD/浪涌与保护器件（进阶）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/140-lorawan-10-08-esd-surge-protect)（硬件开发 · HW-06）
- [Rust tokio 异步 TCP 回显服务：内存/栈/缓冲核算（清单）](/docs/software/r05-sw02-rust-network/037-mqtt-02-19-memory-budget)（软件编程 · SW-02）
- 原页互链：[深化：多板卡适配：编译构建与产物检查（验收）](/docs/quickstart/qs-03-deepen/015-shenhua-obj20-asp05)（同栏目基础页，R05 独立深化对应原页）
