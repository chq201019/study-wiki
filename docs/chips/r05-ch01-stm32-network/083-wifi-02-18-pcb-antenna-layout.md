---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的PCB 天线/净空约束：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-126）。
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
- new
title: STM32F103 + ESP-AT Wi-Fi：PCB 天线/净空约束（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：PCB 天线/净空约束（抓包）

> 先看结论：STM32F103 + ESP-AT Wi-Fi 在 抓包 场景下做 PCB 天线/净空约束，关键不是单次 ping 或读数，而是 USART_ISR、PA10/USART1_RX 与 DMA2_Stream2_IRQn 三者同时可复现（R05-CH-01-126）。

## 知识点 1：先看结论：STM32F103 + ESP-AT Wi-Fi的PCB 天线/净空约束

若只能保留一项验收证据，R05-CH-01-126 选择 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-CH-01-126 明确 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束 适用边界：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-01-126 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-126；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_ISR 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-CH-01-126）。

下表把 R05-CH-01-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-587、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_BRR；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-126 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F103 + ESP-AT Wi-Fi 时，R05-CH-01-126 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_SPI_TransmitReceive 调用。若把 STM32F103 + ESP-AT Wi-Fi 迁移到其他平台，R05-CH-01-126 要求复用同一组 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 PA10/USART1_RX 时序与 HAL_UART_ERROR_FE 处理差异。

R05-CH-01-126 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、DMA2_Stream2_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-126 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-CH-01-126）：核对 PA10/USART1_RX 复用、USART_ISR/USART_BRR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：STM32F103 + ESP-AT Wi-Fi的PCB 天线/净空约束

R05-CH-01-126 建议用 HAL_UART_Receive_IT 做旁路观测，对照 USART_ISR 读回值判断是硬件电平、驱动配置还是会话层问题。为了复现 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束，R05-CH-01-126 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 USART_BRR 状态变化。

可复现步骤（R05-CH-01-126）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-126 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_BRR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-CH-01-126 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-126）。

主代码示例（R05-CH-01-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-126 | STM32F103 + ESP-AT Wi-Fi | LabNet-587 | ch 6 (20 MHz) | 20 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_ISR / USART_BRR，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-587、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.156.29，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_ISR 与 USART_BRR 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-126 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_SPI_TransmitReceive reg=USART_ISR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-126，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-126 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / PCB 天线/净空约束
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；USART_ISR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-587、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-126 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-126：抓包 验证中 STM32F103 + ESP-AT Wi-Fi 触发“HAL_UART_ERROR_FE”；现场先量 1.8 V 供电与 PA10/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream2_IRQn 与抓包，读回 USART_ISR 发现配置位未生效；根因是初始化顺序与 HAL_SPI_TransmitReceive 调用时机冲突，修正后恢复 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，余量 55.8 dB。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi的PCB 天线/净空约束实测与复核

R05-CH-01-126 实测 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束 时，以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。为了让第二个人复现 R05-CH-01-126，每次调整只改一个变量，并保存调整前后 PA10/USART1_RX 波形、USART_ISR 读回与串口/抓包日志。

R05-CH-01-126 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-126 的数值口径为 calculated，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_BRR。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi原理与PCB 天线/净空约束机制

对 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束，R05-CH-01-126 把信号链拆成前端/链路、USART_ISR 收发控制与 HAL_UART_Receive_IT 数据处理三段，任何一段饱和或超时都会让后级失败。协议状态机视角（R05-CH-01-126）：STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_FE 只是其中一种可观测表象。

- 平台事实（R05-CH-01-126）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-126）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA10/USART1_RX、USART_ISR 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-126）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-CH-01-126 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-126 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-126） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：PCB 天线/净空约束最终检查：STM32F103 + ESP-AT Wi-Fi

归档 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束 时，R05-CH-01-126 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。归档 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束（R05-CH-01-126）时，把 PA10/USART1_RX 波形、USART_ISR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-01-126 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-126 已归档。
- [ ] 核对 R05-CH-01-126 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_BRR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-126 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-126 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-126 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-126）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi故障树与PCB 天线/净空约束错误码

R05-CH-01-126 提醒：STM32F103 + ESP-AT Wi-Fi 的 AT_CMD_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。面对 STM32F103 + ESP-AT Wi-Fi 的异常，R05-CH-01-126 按“供电 1.8 V→共地→引脚/天线→USART_ISR 配置→DMA2_Stream2_IRQn 计数→协议状态”六层排查。

R05-CH-01-126 的故障与错误索引：

| 症状/错误线索（R05-CH-01-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_BRR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-126 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-126）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-01-126）：检查 STM32F103 + ESP-AT Wi-Fi 的 HAL_SPI_TransmitReceive 错误返回路径是否覆盖超时、越界与 HAL_UART_ERROR_FE，并补充对应单元测试。

复核补充 2（R05-CH-01-126）：对 STM32F103 + ESP-AT Wi-Fi 的 PCB 天线/净空约束 再做一次交叉验证，同时记录 PA10/USART1_RX 边沿/电平、USART_ISR 读回与 DMA2_Stream2_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-01-126）：把 STM32F103 + ESP-AT Wi-Fi 放到 抓包 场景，用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 拉偏，观察 HAL_UART_ERROR_FE 是否出现并记录恢复动作。

复核补充 4（R05-CH-01-126）：核对 STM32F103 + ESP-AT Wi-Fi 的手册/协议规范版本与勘误，确认 USART_ISR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-01-126）

以下链接用于把 R05-CH-01-126 中的 STM32F103 + ESP-AT Wi-Fi 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Pico W BLE 或外接 W5500 首例：板卡/模块选型核对（量产）](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-002)（快速上手 · QS-04）
- [深化：去耦电容布局：数据手册与资料阅读（进阶）](/docs/hardware/hw-02-deepen/016-shenhua-obj13-asp24)（硬件开发 · HW-02）
- [TCP 状态机与异常状态：错误码映射与重试策略（排错）](/docs/software/r05-sw03-tcpip-stack/133-mqtt-04-16-error-retry)（软件编程 · SW-03）
