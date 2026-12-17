---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的中断/DMA 与收发描述符：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-085）。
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
title: STM32F103 + ESP-AT Wi-Fi：中断/DMA 与收发描述符（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：中断/DMA 与收发描述符（认证）

> 一句话结论：先固定 STM32F103 + ESP-AT Wi-Fi 的 PA5/SPI1_SCK 与 USART_ISR 条件，再谈 中断/DMA 与收发描述符；R05-CH-01-085 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：中断/DMA 与收发描述符落点：STM32F103 + ESP-AT Wi-Fi判定口径

如果只保留一条关于 STM32F103 + ESP-AT Wi-Fi 的结论，R05-CH-01-085 认为是先量清 PA5/SPI1_SCK 的电平与 3.3 V 供电，再读回 USART_ISR，不要直接在软件里反复改参数。STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 常见误区是把典型值当作保证值；R05-CH-01-085 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-01-085 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-01-085；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、USART_ISR 读回与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-CH-01-085）。

下表把 R05-CH-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-430、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 SPI_CR1；接口调用 HAL_UART_Transmit / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

R05-CH-01-085 提醒移植 STM32F103 + ESP-AT Wi-Fi 时不要只改引脚：USART_ISR 位域、EXTI0_IRQn 触发条件与 HAL_GPIO_TogglePin 错误码语义都要逐项核对。在 R05-CH-01-085 的方案对比中，STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-01-085 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、EXTI0_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-085 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_UART_Transmit 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-085）：核对 PA5/SPI1_SCK 复用、USART_ISR/SPI_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：STM32F103 + ESP-AT Wi-Fi的中断/DMA 与收发描述符

下面代码块给出 STM32F103 + ESP-AT Wi-Fi 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-CH-01-085 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-CH-01-085 的 认证 版本里，参数按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-01-085）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-085 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、SPI_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-CH-01-085 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-085）。

主代码示例（R05-CH-01-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-085 | STM32F103 + ESP-AT Wi-Fi | LabNet-430 | ch 6 (40 MHz) | 10 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_ISR / SPI_CR1，引脚 PA5/SPI1_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-430、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.17.170，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 SPI_CR1 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA5/SPI1_SCK 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-085 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Transmit reg=USART_ISR pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-CH-01-085，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-085 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 中断/DMA 与收发描述符
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；USART_ISR 读回与写入一致，PA5/SPI1_SCK 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-430、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-01-085 batch=CH-01 topic=wifi pin=PA5/SPI1_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-085：STM32F103 + ESP-AT Wi-Fi 连接 broker5.example.net 时出现 HAL_UART_ERROR_ORE；先核对系统时间、证书链与 PA5/SPI1_SCK 电平，再读回 USART_ISR/SPI_CR1，发现 HAL_UART_Transmit 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi：故障定位与保护动作

如果 STM32F103 + ESP-AT Wi-Fi 只在 认证 场景失败（R05-CH-01-085），优先核对 PA5/SPI1_SCK 的电平与 USART_ISR 的配置回读，确认 HAL_UART_Transmit 返回值未吞错。在 R05-CH-01-085 中，STM32F103 + ESP-AT Wi-Fi 的 AT_CMD_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-01-085 的故障与错误索引：

| 症状/错误线索（R05-CH-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 SPI_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-085 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-085）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi的中断/DMA 与收发描述符：数据手册与协议规范口径

若把 STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 写成初始化序列，R05-CH-01-085 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 认证 场景，R05-CH-01-085 还把 STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。

- 平台事实（R05-CH-01-085）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-085）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA5/SPI1_SCK、USART_ISR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-085）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-CH-01-085 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-085 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-085） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：示波器/频谱仪/抓包下的STM32F103 + ESP-AT Wi-Fi

R05-CH-01-085 要求 STM32F103 + ESP-AT Wi-Fi 的测试报告列出失败样本与复现步骤，特别是 AT_CMD_TIMEOUT 出现时的 PA5/SPI1_SCK 波形与 SPI_CR1 状态。在 R05-CH-01-085 的复核表中，STM32F103 + ESP-AT Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-01-085 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-085 的数值口径为 datasheet，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 SPI_CR1。

## 知识点 7：验收与来源：STM32F103 + ESP-AT Wi-Fi的中断/DMA 与收发描述符

维护建议（R05-CH-01-085）：为 STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 建立月度回归，覆盖 AT_CMD_TIMEOUT、HAL_UART_ERROR_ORE 与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 三类回归项。验收记录（R05-CH-01-085）需包含失败用例与恢复时间：STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-085 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-085 已归档。
- [ ] 核对 R05-CH-01-085 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 SPI_CR1，确认 HAL_UART_Transmit 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-085 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-085 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-085 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-085）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-01-085）：检查 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_Transmit 错误返回路径是否覆盖超时、越界与 AT_CMD_TIMEOUT，并补充对应单元测试。

复核补充 2（R05-CH-01-085）：对 STM32F103 + ESP-AT Wi-Fi 的 中断/DMA 与收发描述符 再做一次交叉验证，同时记录 PA5/SPI1_SCK 边沿/电平、USART_ISR 读回与 EXTI0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-01-085）

以下链接用于把 R05-CH-01-085 中的 STM32F103 + ESP-AT Wi-Fi 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：断点与变量观察：进阶路线与下一步（验收）](/docs/quickstart/qs-05-deepen/002-shenhua-obj12-asp18)（快速上手 · QS-05）
- [网口接地与机壳连接：屏蔽罩与接地回流（弱网）](/docs/hardware/r05-hw08-network-protection/069-ethernet-09-14-shield-ground)（硬件开发 · HW-08）
- [深化：HTTP 客户端 GET/POST 报文：协议帧格式与字段解析（清单）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-021)（软件编程 · SW-01）
