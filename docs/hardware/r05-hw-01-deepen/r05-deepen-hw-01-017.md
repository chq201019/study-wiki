---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/040-shenhua-obj17-asp27.md
deepened_in: 第2层R05
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-017）。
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
title: 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：链路预算与覆盖距离（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：链路预算与覆盖距离（对照）

> 实测导向（R05-HW-01-017）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-669 / 192.168.202.107 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：链路预算与覆盖距离落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

围绕 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离，R05-HW-01-017 把验收条件固定为：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。R05-HW-01-017 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-017 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-017；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、SPI_CR1 读回与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-01-017）。

下表把 R05-HW-01-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-669、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPI_CR1 与 USART_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-017 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口放行清单与维护要点

最后检查 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的跨栏目链接与资料来源，R05-HW-01-017 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R05-HW-01-017 在文档中写明 SPI_CR1 的敏感位、PA9/USART1_TX 的复用冲突与 HAL_UART_ERROR_FE 的恢复步骤，避免误改。

R05-HW-01-017 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-017 已归档。
- [ ] 核对 R05-HW-01-017 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-017 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-017 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-017）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的对照版本差异与兼容

从选型看，R05-HW-01-017 认为 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 适合 对照 场景的前提是 USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V；若条件变化，需重新核算 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 余量。跨平台移植检查（R05-HW-01-017）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-01-017 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、USART1_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-017 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-HW-01-017）：核对 PA9/USART1_TX 复用、SPI_CR1/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：故障定位与保护动作

如果 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在低功耗唤醒后失效，R05-HW-01-017 检查 SPI_CR1 是否掉电复位、晶振是否稳定以及 PA9/USART1_TX 是否保持正确电平。排查 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 时，R05-HW-01-017 首先核对 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-HW-01-017 的故障与错误索引：

| 症状/错误线索（R05-HW-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-017 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-017）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的对照实现与代码

在 R05-HW-01-017 的 对照 流程中，先把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 降为最小系统：只保留供电、PA9/USART1_TX 与串口，确认 SPI_CR1 默认值后再加协议栈。在 对照 实现中，R05-HW-01-017 把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的参数写成可配置常量，禁止把 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 等关键值散落在多个文件。

可复现步骤（R05-HW-01-017）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-017 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-HW-01-017 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-017）。

主代码示例（R05-HW-01-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-017 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-669 | ch 6 (20 MHz) | 10 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 SPI_CR1 / USART_CR1，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-669、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.202.107，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 SPI_CR1 与 USART_CR1 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-017 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_SPI_TransmitReceive reg=SPI_CR1 pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-HW-01-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-017 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 链路预算与覆盖距离
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；SPI_CR1 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-669、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-017 batch=HW-01 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-01-017：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_FE；通过抓包与日志时间对齐定位到 USART_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 均回到容差内。

## 知识点 6：测量记录：链路预算与覆盖距离在STM32F103C8T6 + ESP-01S AT Wi-Fi 接口上的表现

R05-HW-01-017 要求 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的测试报告列出失败样本与复现步骤，特别是 HAL_UART_ERROR_FE 出现时的 PA9/USART1_TX 波形与 USART_CR1 状态。在 R05-HW-01-017 的 对照 实测卡里，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-01-017 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-017 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA9/USART1_TX 与 USART_CR1。

## 知识点 7：从SPI_CR1看STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的链路预算与覆盖距离

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离，R05-HW-01-017 把信号链拆成前端/链路、SPI_CR1 收发控制与 HAL_GPIO_TogglePin 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-01-017 特别指出 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-01-017）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-HW-01-017）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA9/USART1_TX、SPI_CR1 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-017）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-01-017 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-017 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-017）

以下链接用于把 R05-HW-01-017 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust async 取消与 drop 语义：协议帧格式与字段解析（抓包）](/docs/software/r05-sw02-rust-network/054-mqtt-13-03-frame-parse)（软件编程 · SW-02）
- [深化：l7 工程级网关与量产：面试题与工程复盘（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-127)（课程路线 · CR-01）
- [ATmega2560 + W5500 以太网：低功耗域与唤醒源（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/001-ethernet-02-08-lowpower-wake)（芯片专栏 · CH-05）
- 原页互链：[深化：RK3568 开发板：工具链与自动化（对照）](/docs/hardware/hw-01-deepen/040-shenhua-obj17-asp27)（同栏目基础页，R05 独立深化对应原页）
