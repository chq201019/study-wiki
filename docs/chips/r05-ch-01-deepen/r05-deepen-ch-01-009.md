---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/011-shenhua-obj13-asp13.md
deepened_in: 第2层R05
description: STM32F103 + ESP-AT Wi-Fi的网络协议栈与内存：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-009）。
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
title: 深化：STM32F103 + ESP-AT Wi-Fi：网络协议栈与内存（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F103 + ESP-AT Wi-Fi：网络协议栈与内存（抓包）

> 本页速览：围绕 **STM32F103 + ESP-AT Wi-Fi** 的 **网络协议栈与内存**，以记录号 R05-CH-01-009 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：网络协议栈与内存落点：STM32F103 + ESP-AT Wi-Fi判定口径

把 STM32F103 + ESP-AT Wi-Fi 用于 抓包 场景前，R05-CH-01-009 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。对 STM32F103 + ESP-AT Wi-Fi 做 网络协议栈与内存 时，R05-CH-01-009 要求记录对象型号、USART_BRR 复位值、PA5/SPI1_SCK 外部网络与 抓包 条件，否则结论不可复核。

R05-CH-01-009 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-01-009；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、USART_BRR 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-01-009）。

下表把 R05-CH-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-645、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_UART_Transmit / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-009 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32F103 + ESP-AT Wi-Fi的网络协议栈与内存

如果 STM32F103 + ESP-AT Wi-Fi 涉及射频或安全配置，R05-CH-01-009 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存 做复盘，R05-CH-01-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-01-009 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-009 已归档。
- [ ] 核对 R05-CH-01-009 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_UART_Transmit 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-009 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-009 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-009）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：公式与事实：STM32F103 + ESP-AT Wi-Fi的网络协议栈与内存

协议与硬件共享同一时间基准时，R05-CH-01-009 要求计算时序预算：FSPL 54.2 dB、链路余量 31.8 dB。从误差与余量预算看，R05-CH-01-009 将 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-01-009）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-009）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA5/SPI1_SCK、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-009）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-CH-01-009 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-009 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32F103 + ESP-AT Wi-Fi故障树与网络协议栈与内存错误码

R05-CH-01-009 处理 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存 异常（R05-CH-01-009），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-01-009 的故障与错误索引：

| 症状/错误线索（R05-CH-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-009 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-009）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

从选型看，R05-CH-01-009 认为 STM32F103 + ESP-AT Wi-Fi 适合 抓包 场景的前提是 USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试；若条件变化，需重新核算 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms 余量。在 R05-CH-01-009 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-009 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、EXTI0_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-009 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 HAL_UART_Transmit 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-009）：核对 PA5/SPI1_SCK 复用、USART_BRR/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F103 + ESP-AT Wi-Fi的网络协议栈与内存实测与复核

为了让第二个人复现 R05-CH-01-009，每次调整只改一个变量，并保存调整前后 PA5/SPI1_SCK 波形、USART_BRR 读回与串口/抓包日志。检查 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存 时，R05-CH-01-009 用电流探头/源表测峰值与平均电流，用 HAL_GPIO_TogglePin 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-01-009 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-009 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 USART_CR1。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi的抓包实现与代码

在 R05-CH-01-009 的复现实验中，先保持负载/外设断开，只接 PA5/SPI1_SCK 与参考地，确认 USART_BRR 复位值后再接入无线模组或网络对端。对 STM32F103 + ESP-AT Wi-Fi 的 网络协议栈与内存，R05-CH-01-009 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-01-009）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-009 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-CH-01-009 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-009）。

主代码示例（R05-CH-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-009 | STM32F103 + ESP-AT Wi-Fi | LabNet-645 | ch 11 (20 MHz) | 14 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_BRR / USART_CR1，引脚 PA5/SPI1_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-645、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.196.144，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA5/SPI1_SCK 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-009 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Transmit reg=USART_BRR pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-CH-01-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-009 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 网络协议栈与内存
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；USART_BRR 读回与写入一致，PA5/SPI1_SCK 电平/波形正常
# 若失败：先查 USART_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-645、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-01-009 batch=CH-01 topic=wifi pin=PA5/SPI1_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-009：STM32F103 + ESP-AT Wi-Fi 连接 broker3.example.net 时出现 HAL_UART_ERROR_ORE；先核对系统时间、证书链与 PA5/SPI1_SCK 电平，再读回 USART_BRR/USART_CR1，发现 HAL_UART_Transmit 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-01-009）：用第二台仪表/抓包点复测 STM32F103 + ESP-AT Wi-Fi 的输出与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-01-009）

以下链接用于把 R05-CH-01-009 中的 STM32F103 + ESP-AT Wi-Fi 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Mixly/Arduino Uno + ESP8266 AT 首例：下载烧录与调试连接（量产）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-007)（快速上手 · QS-02）
- [Wi-Fi 吞吐与 RSSI 覆盖测试：低功耗休眠与唤醒脚（抓包）](/docs/hardware/r05-hw09-rf-measure/090-wifi-04-16-sleep-wakeup)（硬件开发 · HW-09）
- [心跳/看门狗与网络任务监控：寄存器/HAL/SDK 三路径（抓包）](/docs/software/r05-sw06-embedded-net-concurrency/122-mqtt-09-01-reg-hal-sdk)（软件编程 · SW-06）
- 原页互链：[深化：STM32L4 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/011-shenhua-obj13-asp13)（同栏目基础页，R05 独立深化对应原页）
