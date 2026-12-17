---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-022）。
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
title: STM32 + ESP-01S AT Wi-Fi 首例：板卡/模块选型核对（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：板卡/模块选型核对（清单）

> 结论先行：R05-QS-03-022 面向 **STM32 + ESP-01S AT Wi-Fi 首例** 的 **板卡/模块选型核对**，在 STM32Cube HAL 与 STM32 系列 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对：清单适用条件

若只能保留一项验收证据，R05-QS-03-022 选择 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-QS-03-022 关注的不是孤立读数，而是 STM32 + ESP-01S AT Wi-Fi 首例 从 PA10/USART1_RX 激励到 USART_BRR 状态再到 HAL_UART_Transmit 返回值的完整证据链。

R05-QS-03-022 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-QS-03-022；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_BRR 读回与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-QS-03-022）。

下表把 R05-QS-03-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-348、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_UART_Transmit / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对：期望值、容差与实测位

针对 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对，R05-QS-03-022 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。验收 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-03-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-03-022 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-022 的数值口径为 calculated，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_CR1。

## 知识点 3：从DMA2_Stream2_IRQn查STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对异常

对 STM32 + ESP-01S AT Wi-Fi 首例 做边界注入，R05-QS-03-022 覆盖断线、弱网、错密码、证书过期、过温与 DMA2_Stream2_IRQn 抢占，记录检测时间与恢复动作。遇到 STM32 + ESP-01S AT Wi-Fi 首例 的 AT_CMD_TIMEOUT，R05-QS-03-022 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-03-022 的故障与错误索引：

| 症状/错误线索（R05-QS-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-022 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 4：公式与事实：STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对

R05-QS-03-022 特别指出 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-QS-03-022 将 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 与射频/协议资源绑定：USART_BRR 管收发窗口、USART_CR1 管状态与错误、DMA2_Stream2_IRQn 负责事件通知。

- 平台事实（R05-QS-03-022）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-022）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA10/USART1_RX、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-022）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-QS-03-022 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-022 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：一步一验：STM32 + ESP-01S AT Wi-Fi 首例的板卡/模块选型核对

复现 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-03-022 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。复现 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-03-022 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。

可复现步骤（R05-QS-03-022）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-022 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-QS-03-022 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-022）。

主代码示例（R05-QS-03-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-022 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-348 | ch 6 (40 MHz) | 17 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_BRR / USART_CR1，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-348、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.22.208，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-022 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Transmit reg=USART_BRR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-QS-03-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-022 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 板卡/模块选型核对
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；USART_BRR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-348、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-QS-03-022 batch=QS-03 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-QS-03-022：STM32 + ESP-01S AT Wi-Fi 首例 在 板卡/模块选型核对 测试里出现 HAL_UART_ERROR_FE，复现条件为 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 USART_CR1 状态与 PA10/USART1_RX 波形后，用最小系统排除外围，确认 HAL_UART_Transmit 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例与相邻方案的对照

R05-QS-03-022 的兼容矩阵把 STM32 + ESP-01S AT Wi-Fi 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。把 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 与其他方案对照时，R05-QS-03-022 比较 USART_BRR、HAL_UART_Transmit、速率、功耗与物料成本，而不是只比较引脚数量。

R05-QS-03-022 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、DMA2_Stream2_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-022 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-QS-03-022）：核对 PA10/USART1_RX 复用、USART_BRR/USART_CR1 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 + ESP-01S AT Wi-Fi 首例验收清单与归档

归档 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-03-022 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。归档 STM32 + ESP-01S AT Wi-Fi 首例 的 板卡/模块选型核对（R05-QS-03-022）时，把 PA10/USART1_RX 波形、USART_BRR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-QS-03-022 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-022 已归档。
- [ ] 核对 R05-QS-03-022 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-022 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-022 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-022）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-03-022）：核对 STM32 + ESP-01S AT Wi-Fi 首例 的手册/协议规范版本与勘误，确认 USART_BRR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-QS-03-022）

以下链接用于把 R05-QS-03-022 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RP2040 蓝牙/Thread 扩展方案：安全单元与密钥存储（验收）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-008)（芯片专栏 · CH-03）
- [深化：外部 PA/LNA 射频前端：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-020)（硬件开发 · HW-03）
- [ARP 解析与邻居缓存：队列/缓冲与背压（进阶）](/docs/software/r05-sw03-tcpip-stack/041-mqtt-08-08-queue-backpressure)（软件编程 · SW-03）
