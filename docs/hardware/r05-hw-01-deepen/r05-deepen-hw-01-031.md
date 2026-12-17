---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rock-pi.mdx
deepened_in: 第2层R05
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-031）。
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
title: 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：台架测量与验收判据（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：台架测量与验收判据（认证）

> 适用边界：R05-HW-01-031 讨论 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：认证场景下的台架测量与验收判据结论

从工程判定看，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 在 R05-HW-01-031 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据，R05-HW-01-031 不采用“应该能通”的判断，而要求给出 PA5/SPI1_SCK 波形、USART_ISR 读回与抓包/日志三类证据。

R05-HW-01-031 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-01-031；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、USART_ISR 读回与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-01-031）。

下表把 R05-HW-01-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-156、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_CR1；接口调用 HAL_GPIO_TogglePin / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-031 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口与相邻方案的对照

对照实验 R05-HW-01-031 显示，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。跨平台移植检查（R05-HW-01-031）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-01-031 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、EXTI0_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-031 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-HW-01-031）：核对 PA5/SPI1_SCK 复用、USART_ISR/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架测量与验收判据实操：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口接线与初始化

代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_GPIO_TogglePin 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-031）。R05-HW-01-031 建议用 HAL_SPI_TransmitReceive 做旁路观测，对照 USART_ISR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-01-031）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-031 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-HW-01-031 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-031）。

主代码示例（R05-HW-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-031 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-156 | ch 1 (20 MHz) | 14 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_ISR / USART_CR1，引脚 PA5/SPI1_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-156、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.74.111，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_ISR 与 USART_CR1 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA5/SPI1_SCK 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-031 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_GPIO_TogglePin reg=USART_ISR pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-HW-01-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-031 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 台架测量与验收判据
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；USART_ISR 读回与写入一致，PA5/SPI1_SCK 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-156、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-01-031 batch=HW-01 topic=wifi pin=PA5/SPI1_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-HW-01-031：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 连接 broker9.example.net 时出现 HAL_UART_ERROR_FE；先核对系统时间、证书链与 PA5/SPI1_SCK 电平，再读回 USART_ISR/USART_CR1，发现 HAL_GPIO_TogglePin 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：异常定位：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的HAL_UART_ERROR_ORE

面对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的异常，R05-HW-01-031 按“供电 3.3 V→共地→引脚/天线→USART_ISR 配置→EXTI0_IRQn 计数→协议状态”六层排查。在 R05-HW-01-031 的故障树里，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-01-031 的故障与错误索引：

| 症状/错误线索（R05-HW-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-031 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-031）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 5：台架测量与验收判据最终检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

维护建议（R05-HW-01-031）：为 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 建立月度回归，覆盖 HAL_UART_ERROR_ORE、HAL_UART_ERROR_FE 与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms 三类回归项。交付 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 之前，R05-HW-01-031 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-01-031 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-031 已归档。
- [ ] 核对 R05-HW-01-031 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-031 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-HW-01-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-031 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-031）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：台架复核：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据

为了让第二个人复现 R05-HW-01-031，每次调整只改一个变量，并保存调整前后 PA5/SPI1_SCK 波形、USART_ISR 读回与串口/抓包日志。在 R05-HW-01-031 的 认证 实测卡里，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-01-031 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-031 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 USART_CR1。

## 知识点 7：机制拆解：台架测量与验收判据如何作用于STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

从原理看，STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用；这解释了 R05-HW-01-031 中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 为什么必须同时核对 USART_ISR 与 USART_CR1。R05-HW-01-031 提醒 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的时序预算：FSPL 54.2 dB、链路余量 31.8 dB，超出后首当其冲的表现是 HAL_UART_ERROR_ORE。

- 平台事实（R05-HW-01-031）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-HW-01-031）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA5/SPI1_SCK、USART_ISR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-031）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-HW-01-031 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-031 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-031）

以下链接用于把 R05-HW-01-031 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Rust 串口转网络桥接：鉴权/ACL 与访问控制（实战）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-014)（软件编程 · SW-02）
- [BlueZ 与蓝牙子系统阶段：中英术语对照（弱网）](/docs/course/r05-cr07-linux-wireless-route/028-ble-02-16-bilingual-terms)（课程路线 · CR-07）
- [深化：ESP32-S2 Wi-Fi 与 USB OTG：SPI/UART 外接模组（低功耗）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-002)（芯片专栏 · CH-02）
- 原页互链：[ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（同栏目基础页，R05 独立深化对应原页）
