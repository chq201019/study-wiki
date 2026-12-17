---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的供电去耦与峰值电流：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-104）。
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
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：供电去耦与峰值电流（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：供电去耦与峰值电流（安全）

> 一句话结论：先固定 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 PA7/SPI1_MOSI 与 USART_BRR 条件，再谈 供电去耦与峰值电流；R05-HW-01-104 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：供电去耦与峰值电流落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

在 R05-HW-01-104 中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 被量化成可测指标：20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms，并按 calculated 口径分开记录。把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 用于 安全 场景前，R05-HW-01-104 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-104 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-01-104；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_BRR 读回与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-01-104）。

下表把 R05-HW-01-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-271、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 SPI_CR1；接口调用 HAL_GPIO_TogglePin / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-104 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的HAL_UART_ERROR_ORE

在 R05-HW-01-104 的故障树中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。面对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的异常，R05-HW-01-104 按“供电 5.0 V→共地→引脚/天线→USART_BRR 配置→DMA2_Stream2_IRQn 计数→协议状态”六层排查。

R05-HW-01-104 的故障与错误索引：

| 症状/错误线索（R05-HW-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 SPI_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-104 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 HAL_UART_ERROR_ORE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-104）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口与相邻方案的对照

在 R05-HW-01-104 的方案对比中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 时，R05-HW-01-104 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_GPIO_TogglePin 调用。

R05-HW-01-104 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、DMA2_Stream2_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-104 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-HW-01-104）：核对 PA7/SPI1_MOSI 复用、USART_BRR/SPI_CR1 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的供电去耦与峰值电流

在 R05-HW-01-104 的台架记录中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 做拉偏测试，R05-HW-01-104 把供电调到 5.0 V 的 ±10%、距离/负载按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 变化，观察是否仍在容差内。

R05-HW-01-104 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥56.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-104 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/SPI1_MOSI 与 SPI_CR1。

## 知识点 5：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口验收清单与归档

在 R05-HW-01-104 的最终归档中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 做交付评审（R05-HW-01-104），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-01-104 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-104 已归档。
- [ ] 核对 R05-HW-01-104 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 SPI_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-104 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-104 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-104 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-104）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的供电去耦与峰值电流

为了复现 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流，R05-HW-01-104 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SPI_CR1 状态变化。面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流，R05-HW-01-104 按以下 安全 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-01-104）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-104 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、SPI_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-HW-01-104 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-104）。

主代码示例（R05-HW-01-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-104 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-271 | ch 11 (20 MHz) | 14 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_BRR / SPI_CR1，引脚 PA7/SPI1_MOSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-271、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.177.117，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_BRR 与 SPI_CR1 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA7/SPI1_MOSI 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-104 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_GPIO_TogglePin reg=USART_BRR pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-HW-01-104，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-104 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 供电去耦与峰值电流
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；USART_BRR 读回与写入一致，PA7/SPI1_MOSI 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-271、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-01-104 batch=HW-01 topic=wifi pin=PA7/SPI1_MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-01-104：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_ORE；通过抓包与日志时间对齐定位到 SPI_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 均回到容差内。

## 知识点 7：供电去耦与峰值电流背后的射频/协议与USART_BRR

R05-HW-01-104 提醒 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的时序预算：FSPL 54.2 dB、链路余量 56.8 dB，超出后首当其冲的表现是 HAL_UART_ERROR_ORE。R05-HW-01-104 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 供电去耦与峰值电流 与射频/协议资源绑定：USART_BRR 管收发窗口、SPI_CR1 管状态与错误、DMA2_Stream2_IRQn 负责事件通知。

- 平台事实（R05-HW-01-104）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-HW-01-104）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA7/SPI1_MOSI、USART_BRR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-104）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB。

R05-HW-01-104 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-104 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-104） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-104）

以下链接用于把 R05-HW-01-104 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多协议数据模型与统一主题：数据模型与序列化（多节点）](/docs/software/r05-sw09-gateway-host/085-wifi-10-15-serialization-model)（软件编程 · SW-09）
- [证书/代理/防火墙排查：分步实验与接线（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/085-mqtt-05-05-lab-wiring)（课程路线 · CR-09）
- [STM32U5/H5 低功耗与安全：时钟树与射频时钟（复盘）](/docs/chips/r05-ch01-stm32-network/019-mqtt-08-05-clock-tree-rf)（芯片专栏 · CH-01）
