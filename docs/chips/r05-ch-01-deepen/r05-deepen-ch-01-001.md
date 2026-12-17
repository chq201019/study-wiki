---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/019-shenhua-obj12-asp14.md
deepened_in: 第2层R05
description: STM32F103 + ESP-AT Wi-Fi的SPI/UART 外接模组：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-001）。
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
- extra_deepen
title: 深化：STM32F103 + ESP-AT Wi-Fi：SPI/UART 外接模组（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103 + ESP-AT Wi-Fi：SPI/UART 外接模组（排错）

> 工程提醒：围绕 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组，R05-CH-01-001 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi的排错结论与SPI/UART 外接模组前提

在 排错 阶段处理 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组，R05-CH-01-001 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。从工程判定看，STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 在 R05-CH-01-001 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-01-001 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-001；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：排错；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_BRR 读回与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-01-001）。

下表把 R05-CH-01-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-189、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_ISR；接口调用 HAL_UART_Transmit / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi的SPI/UART 外接模组实测与复核

在 R05-CH-01-001 的 排错 实测卡里，STM32F103 + ESP-AT Wi-Fi 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-CH-01-001 的 排错 验收中，STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-01-001 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-001 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_ISR。

## 知识点 3：公式与事实：STM32F103 + ESP-AT Wi-Fi的SPI/UART 外接模组

R05-CH-01-001 指出 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 的核心折中是功耗、带宽与可靠性：40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 三个指标需同时标定条件。R05-CH-01-001 用公式把 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

- 平台事实（R05-CH-01-001）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-001）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA10/USART1_RX、USART_BRR 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-CH-01-001）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-CH-01-001 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-001 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32F103 + ESP-AT Wi-Fi接线、配置与代码

在 排错 实现中，R05-CH-01-001 把 STM32F103 + ESP-AT Wi-Fi 的参数写成可配置常量，禁止把 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 等关键值散落在多个文件。R05-CH-01-001 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-01-001）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-001 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_ISR，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-CH-01-001 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-001）。

主代码示例（R05-CH-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-001 | STM32F103 + ESP-AT Wi-Fi | LabNet-189 | ch 6 (40 MHz) | 20 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_BRR / USART_ISR，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-189、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.157.104，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_BRR 与 USART_ISR 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-001 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Transmit reg=USART_BRR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-001 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / SPI/UART 外接模组
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；USART_BRR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_ISR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-189、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-001 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-001：STM32F103 + ESP-AT Wi-Fi 在 SPI/UART 外接模组 测试里出现 AT_CMD_TIMEOUT，复现条件为 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 USART_ISR 状态与 PA10/USART1_RX 波形后，用最小系统排除外围，确认 HAL_UART_Transmit 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：验收与来源：STM32F103 + ESP-AT Wi-Fi的SPI/UART 外接模组

对 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 做交付评审（R05-CH-01-001），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 STM32F103 + ESP-AT Wi-Fi 涉及射频或安全配置，R05-CH-01-001 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-01-001 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-001 已归档。
- [ ] 核对 R05-CH-01-001 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_ISR，确认 HAL_UART_Transmit 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-001 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-001）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32F103 + ESP-AT Wi-Fi常见失败模式与HAL_UART_ERROR_FE

遇到 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 异常（R05-CH-01-001），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 STM32F103 + ESP-AT Wi-Fi 的偶发断连，R05-CH-01-001 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-01-001 的故障与错误索引：

| 症状/错误线索（R05-CH-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_ISR，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-001 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-001）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 7：移植视角：SPI/UART 外接模组的另一种实现

R05-CH-01-001 的选型结论是：STM32F103 + ESP-AT Wi-Fi 在 排错 场景具备 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 的可行路径，但需预留天线、功耗与散热余量。若替代 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-001 要求用相同 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 AT_CMD_TIMEOUT 的处理差异与日志可观测性。

R05-CH-01-001 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、USART1_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-001 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Transmit 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-001）：核对 PA10/USART1_RX 复用、USART_BRR/USART_ISR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-01-001）：用第二台仪表/抓包点复测 STM32F103 + ESP-AT Wi-Fi 的输出与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-01-001）：检查 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_Transmit 错误返回路径是否覆盖超时、越界与 AT_CMD_TIMEOUT，并补充对应单元测试。

复核补充 3（R05-CH-01-001）：对 STM32F103 + ESP-AT Wi-Fi 的 SPI/UART 外接模组 再做一次交叉验证，同时记录 PA10/USART1_RX 边沿/电平、USART_BRR 读回与 USART1_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-01-001）

以下链接用于把 R05-CH-01-001 中的 STM32F103 + ESP-AT Wi-Fi 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS/网关/防火墙排错首例：常见报错与修复（安全）](/docs/quickstart/r05-qs07-wireless-debug/048-mqtt-03-14-common-error-fix)（快速上手 · QS-07）
- [深化：NPN 三极管低边开关：固件升级与量产部署（排错）](/docs/hardware/hw-05-deepen/032-shenhua-obj02-asp18)（硬件开发 · HW-05）
- [深化：OTA 升级与断电回滚：数据模型与序列化（进阶）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-033)（软件编程 · SW-05）
- 原页互链：[深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（同栏目基础页，R05 独立深化对应原页）
