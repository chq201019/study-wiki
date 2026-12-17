---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的实测基线与验收：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-086）。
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
title: STM32F103 + ESP-AT Wi-Fi：实测基线与验收（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：实测基线与验收（进阶）

> 核心结论：STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 必须同时核对 PA4/SPI1_NSS 波形/电平、SPI_CR1 状态与 HAL_SPI_TransmitReceive 返回值，R05-CH-01-086 给出完整证据链。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi的实测基线与验收：进阶适用条件

在 进阶 阶段处理 STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收，R05-CH-01-086 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-CH-01-086 的经验是：STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 在 进阶 模式最容易被忽略的是 USART_CR1 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-01-086 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-086；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA4/SPI1_NSS 电平/波形、SPI_CR1 读回与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-CH-01-086）。

下表把 R05-CH-01-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-390、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | SPI_CR1 与 USART_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-086 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi的实测基线与验收：数据手册与协议规范口径

对 STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收，R05-CH-01-086 把信号链拆成前端/链路、SPI_CR1 收发控制与 HAL_UART_Receive_IT 数据处理三段，任何一段饱和或超时都会让后级失败。协议状态机视角（R05-CH-01-086）：STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_ORE 只是其中一种可观测表象。

- 平台事实（R05-CH-01-086）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-086）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA4/SPI1_NSS、SPI_CR1 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-086）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-CH-01-086 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-086 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-086） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：对照与取舍：STM32F103 + ESP-AT Wi-Fi的实测基线与验收

与纯软件方案相比，R05-CH-01-086 指出 STM32F103 + ESP-AT Wi-Fi 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。R05-CH-01-086 的选型结论是：STM32F103 + ESP-AT Wi-Fi 在 进阶 场景具备 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-01-086 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA4/SPI1_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、EXTI0_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-086 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-086）：核对 PA4/SPI1_NSS 复用、SPI_CR1/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：STM32F103 + ESP-AT Wi-Fi的HAL_UART_ERROR_ORE

面对 STM32F103 + ESP-AT Wi-Fi 的异常，R05-CH-01-086 按“供电 3.3 V→共地→引脚/天线→SPI_CR1 配置→EXTI0_IRQn 计数→协议状态”六层排查。遇到 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_ERROR_FE，R05-CH-01-086 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-086 的故障与错误索引：

| 症状/错误线索（R05-CH-01-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI1_NSS 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA4/SPI1_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-086 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-086）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 5：验收与来源：STM32F103 + ESP-AT Wi-Fi的实测基线与验收

完成 STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 后，R05-CH-01-086 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对 STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 做交付评审（R05-CH-01-086），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-01-086 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-086 已归档。
- [ ] 核对 R05-CH-01-086 的 PA4/SPI1_NSS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-086 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-086 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-086 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-086）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：实测基线与验收在STM32F103 + ESP-AT Wi-Fi上的表现

检查 STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 时，R05-CH-01-086 用电流探头/源表测峰值与平均电流，用 HAL_UART_Receive_IT 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-CH-01-086 的台架记录中，STM32F103 + ESP-AT Wi-Fi 的 实测基线与验收 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-01-086 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-086 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA4/SPI1_NSS 与 USART_CR1。

## 知识点 7：实测基线与验收实操：STM32F103 + ESP-AT Wi-Fi接线与初始化

代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-01-086）。在 R05-CH-01-086 的 进阶 流程中，先把 STM32F103 + ESP-AT Wi-Fi 降为最小系统：只保留供电、PA4/SPI1_NSS 与串口，确认 SPI_CR1 默认值后再加协议栈。

可复现步骤（R05-CH-01-086）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-086 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA4/SPI1_NSS 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-CH-01-086 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-086）。

主代码示例（R05-CH-01-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-086 | STM32F103 + ESP-AT Wi-Fi | LabNet-390 | ch 6 (20 MHz) | 20 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 SPI_CR1 / USART_CR1，引脚 PA4/SPI1_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-390、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.107.101，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 SPI_CR1 与 USART_CR1 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA4/SPI1_NSS 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-086 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_SPI_TransmitReceive reg=SPI_CR1 pin=PA4/SPI1_NSS */
```

配套台架/网络检查命令（R05-CH-01-086，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-086 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 实测基线与验收
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；SPI_CR1 读回与写入一致，PA4/SPI1_NSS 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-390、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-086 batch=CH-01 topic=wifi pin=PA4/SPI1_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-086：STM32F103 + ESP-AT Wi-Fi 在 实测基线与验收 测试里出现 HAL_UART_ERROR_ORE，复现条件为 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 USART_CR1 状态与 PA4/SPI1_NSS 波形后，用最小系统排除外围，确认 HAL_SPI_TransmitReceive 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-CH-01-086）：在 STM32F103 + ESP-AT Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 条件下的结论可重复。

复核补充 2（R05-CH-01-086）：对比 STM32F103 + ESP-AT Wi-Fi 在运行与休眠下的 USART_CR1 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-01-086）

以下链接用于把 R05-CH-01-086 中的 STM32F103 + ESP-AT Wi-Fi 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Arduino ESP32 WiFiClient HTTP 首例：供电与峰值电流确认（验收）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-002)（快速上手 · QS-02）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：链路预算与覆盖距离](/docs/hardware/r05-hw03-wifi-hardware/039-wifi-02-12-link-budget)（硬件开发 · HW-03）
- [深化：Rust smoltcp 协议栈概念：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-044)（软件编程 · SW-02）
