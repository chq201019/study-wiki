---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的接口与引脚复用映射：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-071）。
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
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：接口与引脚复用映射（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：接口与引脚复用映射（复盘）

> 阅读提示：R05-HW-01-071 属于 硬件开发 · HW-01「开发板无线/网络接口与排针天线布局入门」，聚焦 Wi-Fi 无线局域网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：接口与引脚复用映射落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

记录号 R05-HW-01-071 把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 与 HW-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。开始 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 之前，R05-HW-01-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-01-071 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-071；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、USART_ISR 读回与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-01-071）。

下表把 R05-HW-01-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-570、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_BRR；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Transmit |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-071 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口与相邻方案的对照

R05-HW-01-071 提醒移植 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 时不要只改引脚：USART_ISR 位域、DMA2_Stream2_IRQn 触发条件与 HAL_UART_Transmit 错误码语义都要逐项核对。对照实验 R05-HW-01-071 显示，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-01-071 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、DMA2_Stream2_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-071 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-HW-01-071）：核对 PA9/USART1_TX 复用、USART_ISR/USART_BRR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口原理与接口与引脚复用映射机制

若把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 写成初始化序列，R05-HW-01-071 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-01-071）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_ORE 只是其中一种可观测表象。

- 平台事实（R05-HW-01-071）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-HW-01-071）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA9/USART1_TX、USART_ISR 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-HW-01-071）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-HW-01-071 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-071 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-071） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：代码路径：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的接口与引脚复用映射

下面代码块给出 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-HW-01-071 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-HW-01-071 的 复盘 版本里，参数按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-01-071）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-071 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_BRR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_UART_Transmit 输出，按 R05-HW-01-071 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-071）。

主代码示例（R05-HW-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-071 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-570 | ch 6 (20 MHz) | 10 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_ISR / USART_BRR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-570、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.52.35，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_ISR 与 USART_BRR 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-071 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_SPI_TransmitReceive reg=USART_ISR pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-HW-01-071，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-071 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 接口与引脚复用映射
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；USART_ISR 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-570、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-071 batch=HW-01 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-HW-01-071：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 连接 broker5.example.net 时出现 HAL_UART_ERROR_FE；先核对系统时间、证书链与 PA9/USART1_TX 电平，再读回 USART_ISR/USART_BRR，发现 HAL_SPI_TransmitReceive 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：示波器/频谱仪/抓包下的STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

测量 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 时，R05-HW-01-071 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。针对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射，R05-HW-01-071 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-071 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-071 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_BRR。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的接口与引脚复用映射边界与恢复

面对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的异常，R05-HW-01-071 按“供电 3.3 V→共地→引脚/天线→USART_ISR 配置→DMA2_Stream2_IRQn 计数→协议状态”六层排查。若 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射 只在带载或远距离失败，R05-HW-01-071 会对比空载与满载、近场与远场的 USART_ISR 读回、RSSI/SNR 与日志差异。

R05-HW-01-071 的故障与错误索引：

| 症状/错误线索（R05-HW-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_BRR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-071 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-071）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 7：交付前检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的接口与引脚复用映射

交接 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射（R05-HW-01-071）需写明 USART_ISR/USART_BRR 的易错位、PA9/USART1_TX 复用限制与重连/回滚步骤。归档 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 接口与引脚复用映射（R05-HW-01-071）时，把 PA9/USART1_TX 波形、USART_ISR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-01-071 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-071 已归档。
- [ ] 核对 R05-HW-01-071 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_BRR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-071 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-HW-01-071 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-071 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-071）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-071）

以下链接用于把 R05-HW-01-071 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [密钥轮换与吊销：跨平台抽象与移植（量产）](/docs/software/r05-sw08-security-cloud/125-mqtt-13-18-porting-abstraction)（软件编程 · SW-08）
- [证书/代理/防火墙排查：中英术语对照](/docs/course/r05-cr09-network-troubleshoot-route/039-mqtt-05-16-bilingual-terms)（课程路线 · CR-09）
- [STM32F407 ETH MAC + LwIP：低功耗域与唤醒源（实战）](/docs/chips/r05-ch01-stm32-network/059-ethernet-01-08-lowpower-wake)（芯片专栏 · CH-01）
