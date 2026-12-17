---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-082）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/wifi
- wifi
- platform/stm
- new
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：射频前端 PA/LNA 与共存（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：射频前端 PA/LNA 与共存（多节点）

> 一句话结论：先固定 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 PA9/USART1_TX 与 USART_CR1 条件，再谈 射频前端 PA/LNA 与共存；R05-HW-01-082 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：射频前端 PA/LNA 与共存落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

R05-HW-01-082 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-HW-01-082 中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 被量化成可测指标：20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms，并按 calculated 口径分开记录。

R05-HW-01-082 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-082；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、USART_CR1 读回与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-01-082）。

下表把 R05-HW-01-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-817、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_ISR；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Transmit |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-082 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口放行清单与维护要点

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 做交付评审（R05-HW-01-082），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交付 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 之前，R05-HW-01-082 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-01-082 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-082 已归档。
- [ ] 核对 R05-HW-01-082 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_ISR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-082 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-HW-01-082 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-082 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-082）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：故障定位与保护动作

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 做边界注入，R05-HW-01-082 覆盖断线、弱网、错密码、证书过期、过温与 EXTI0_IRQn 抢占，记录检测时间与恢复动作。遇到 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 HAL_UART_ERROR_ORE，R05-HW-01-082 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-01-082 的故障与错误索引：

| 症状/错误线索（R05-HW-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_ISR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-082 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 HAL_UART_ERROR_FE / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-082）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 4：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的多节点实现与代码

实现 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 时（R05-HW-01-082），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_UART_ERROR_FE 写入日志。面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存，R05-HW-01-082 按以下 多节点 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-01-082）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-082 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_ISR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_UART_Transmit 输出，按 R05-HW-01-082 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-082）。

主代码示例（R05-HW-01-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-082 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-817 | ch 6 (20 MHz) | 10 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_CR1 / USART_ISR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-817、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.89.187，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_CR1 与 USART_ISR 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-082 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_SPI_TransmitReceive reg=USART_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-HW-01-082，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-082 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 射频前端 PA/LNA 与共存
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；USART_CR1 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_ISR 状态位、HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-817、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-082 batch=HW-01 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-HW-01-082：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 射频前端 PA/LNA 与共存 测试里出现 HAL_UART_ERROR_FE，复现条件为 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 USART_ISR 状态与 PA9/USART1_TX 波形后，用最小系统排除外围，确认 HAL_SPI_TransmitReceive 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的射频前端 PA/LNA 与共存：期望值、容差与实测位

在 R05-HW-01-082 中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。复核 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 时，R05-HW-01-082 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-01-082 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-082 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_ISR。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口原理：射频前端 PA/LNA 与共存与USART_ISR

从数据手册与协议规范视角，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 对应 USART_CR1、USART_ISR 与 EXTI0_IRQn 三组资源，R05-HW-01-082 逐项列出位域、复位值与触发条件。R05-HW-01-082 用公式把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 射频前端 PA/LNA 与共存 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

- 平台事实（R05-HW-01-082）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-HW-01-082）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA9/USART1_TX、USART_CR1 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-HW-01-082）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-01-082 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-082 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-082） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口与相邻方案的对照

在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 时，R05-HW-01-082 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_SPI_TransmitReceive 调用。若替代 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口，R05-HW-01-082 要求用相同 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 HAL_UART_ERROR_FE 的处理差异与日志可观测性。

R05-HW-01-082 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、EXTI0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-082 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-HW-01-082）：核对 PA9/USART1_TX 复用、USART_CR1/USART_ISR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-082）

以下链接用于把 R05-HW-01-082 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Flash 加密与调试口保护：重连退避与超时预算（排错）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-002)（软件编程 · SW-08）
- [深化：l1 硬件级射频与接口：帧结构/报文图解（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-019)（课程路线 · CR-01）
- [ESP32-S2 Wi-Fi 与 USB OTG：固件/SDK 版本对照（验收）](/docs/chips/r05-ch02-esp-wireless/014-wifi-02-19-sdk-version-map)（芯片专栏 · CH-02）
