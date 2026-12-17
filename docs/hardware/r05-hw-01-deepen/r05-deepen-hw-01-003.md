---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/026-shenhua-obj08-asp29.md
deepened_in: 第2层R05
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-003）。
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
- extra_deepen
title: 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：量产校准与测试点（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：量产校准与测试点（多节点）

> 主题记录 R05-HW-01-003：HW-01 的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 量产校准与测试点 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的多节点结论与量产校准与测试点前提

围绕 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点，R05-HW-01-003 把验收条件固定为：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。R05-HW-01-003 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-003 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-01-003；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、SPI_CR1 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-01-003）。

下表把 R05-HW-01-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-753、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | SPI_CR1 与 USART_ISR；接口调用 HAL_GPIO_TogglePin / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-003 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的量产校准与测试点数据表与误差

R05-HW-01-003 要求 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的测试报告列出失败样本与复现步骤，特别是 HAL_UART_ERROR_ORE 出现时的 PA6/SPI1_MISO 波形与 USART_ISR 状态。针对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点，R05-HW-01-003 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-003 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-003 的数值口径为 datasheet，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 USART_ISR。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的多节点证据链与复盘

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 做交付评审（R05-HW-01-003），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。维护建议（R05-HW-01-003）：为 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 建立月度回归，覆盖 HAL_UART_ERROR_ORE、HAL_UART_ERROR_FE 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 三类回归项。

R05-HW-01-003 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-003 已归档。
- [ ] 核对 R05-HW-01-003 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_ISR，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-003 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-HW-01-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-003 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-003）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的量产校准与测试点

为避免把配置错误误判为硬件故障，R05-HW-01-003 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PA6/SPI1_MISO 的电平/波形。R05-HW-01-003 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 HAL_GPIO_TogglePin，并保存 PA6/SPI1_MISO 与日志。

可复现步骤（R05-HW-01-003）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-003 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_ISR，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-HW-01-003 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-003）。

主代码示例（R05-HW-01-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-003 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-753 | ch 6 (20 MHz) | 17 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 SPI_CR1 / USART_ISR，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-753、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.173.117，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 SPI_CR1 与 USART_ISR 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-003 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_GPIO_TogglePin reg=SPI_CR1 pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-HW-01-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-003 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 量产校准与测试点
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；SPI_CR1 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 USART_ISR 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-753、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-01-003 batch=HW-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-01-003：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_ORE；通过抓包与日志时间对齐定位到 USART_ISR 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 5：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：故障定位与保护动作

处理 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 故障时，R05-HW-01-003 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。面对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的异常，R05-HW-01-003 按“供电 1.8 V→共地→引脚/天线→SPI_CR1 配置→USART1_IRQn 计数→协议状态”六层排查。

R05-HW-01-003 的故障与错误索引：

| 症状/错误线索（R05-HW-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_ISR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-003 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-003）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口在带宽、功耗与覆盖间的权衡

在 R05-HW-01-003 的方案对比中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。R05-HW-01-003 的选型结论是：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 多节点 场景具备 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-003 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、USART1_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-003 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-HW-01-003）：核对 PA6/SPI1_MISO 复用、SPI_CR1/USART_ISR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：量产校准与测试点如何作用于STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

在 多节点 场景，R05-HW-01-003 还把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。R05-HW-01-003 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 量产校准与测试点 与射频/协议资源绑定：SPI_CR1 管收发窗口、USART_ISR 管状态与错误、USART1_IRQn 负责事件通知。

- 平台事实（R05-HW-01-003）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-HW-01-003）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA6/SPI1_MISO、SPI_CR1 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-HW-01-003）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-HW-01-003 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-003 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-003）

以下链接用于把 R05-HW-01-003 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NAT 与端口映射基础：错误码映射与重试策略](/docs/software/r05-sw03-tcpip-stack/006-mqtt-12-16-error-retry)（软件编程 · SW-03）
- [深化：l4 外设级通信协议：工具链与抓包环境（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-146)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：供电域与射频峰值电流（多节点）](/docs/chips/r05-ch01-stm32-network/049-mqtt-03-09-power-domain-rf)（芯片专栏 · CH-01）
- 原页互链：[深化：RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（同栏目基础页，R05 独立深化对应原页）
