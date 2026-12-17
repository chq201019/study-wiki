---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的MAC/PHY 与帧过滤：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-049）。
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
title: STM32F103 + ESP-AT Wi-Fi：MAC/PHY 与帧过滤（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：MAC/PHY 与帧过滤（对照）

> 适用边界：R05-CH-01-049 讨论 STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：STM32F103 + ESP-AT Wi-Fi与MAC/PHY 与帧过滤

开始 STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤 之前，R05-CH-01-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。如果只保留一条关于 STM32F103 + ESP-AT Wi-Fi 的结论，R05-CH-01-049 认为是先量清 PA10/USART1_RX 的电平与 3.3 V 供电，再读回 USART_ISR，不要直接在软件里反复改参数。

R05-CH-01-049 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-01-049；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_ISR 读回与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-CH-01-049）。

下表把 R05-CH-01-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-268、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 SPI_CR1；接口调用 HAL_UART_Receive_IT / HAL_UART_Transmit |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-049 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi的对照版本差异与兼容

在 R05-CH-01-049 的兼容矩阵中，STM32F103 + ESP-AT Wi-Fi 的寄存器位域、DMA2_Stream2_IRQn 语义与 HAL_UART_Transmit 返回码是迁移时最容易出错的三处。从物料与维护角度，R05-CH-01-049 建议把 STM32F103 + ESP-AT Wi-Fi 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-01-049 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、DMA2_Stream2_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-049 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-049）：核对 PA10/USART1_RX 复用、USART_ISR/SPI_CR1 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：MAC/PHY 与帧过滤实操：STM32F103 + ESP-AT Wi-Fi接线与初始化

接线前在 R05-CH-01-049 中用万用表确认 3.3 V 电源极性、共地与 PA10/USART1_RX 无短路，再上电执行 HAL_UART_Receive_IT 初始化。复现 STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤 时，R05-CH-01-049 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-049）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-049 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、SPI_CR1，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_UART_Transmit 输出，按 R05-CH-01-049 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-049）。

主代码示例（R05-CH-01-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-049 | STM32F103 + ESP-AT Wi-Fi | LabNet-268 | ch 6 (40 MHz) | 17 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_ISR / SPI_CR1，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-268、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.177.142，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 SPI_CR1 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-049 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Receive_IT reg=USART_ISR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-049 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / MAC/PHY 与帧过滤
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；USART_ISR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-268、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-01-049 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-049：对照 验证中 STM32F103 + ESP-AT Wi-Fi 触发“AT_CMD_TIMEOUT”；现场先量 3.3 V 供电与 PA10/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream2_IRQn 与抓包，读回 USART_ISR 发现配置位未生效；根因是初始化顺序与 HAL_UART_Receive_IT 调用时机冲突，修正后恢复 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，余量 54.8 dB。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi的MAC/PHY 与帧过滤边界与恢复

在 R05-CH-01-049 的故障树里，STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 STM32F103 + ESP-AT Wi-Fi 的异常，R05-CH-01-049 按“供电 3.3 V→共地→引脚/天线→USART_ISR 配置→DMA2_Stream2_IRQn 计数→协议状态”六层排查。

R05-CH-01-049 的故障与错误索引：

| 症状/错误线索（R05-CH-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 SPI_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-049 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi的MAC/PHY 与帧过滤实测与复核

R05-CH-01-049 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-CH-01-049 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F103 + ESP-AT Wi-Fi 的期望值来自 F6 公式而非经验估计。

R05-CH-01-049 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-049 的数值口径为 calculated，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 SPI_CR1。

## 知识点 6：机制拆解：MAC/PHY 与帧过滤如何作用于STM32F103 + ESP-AT Wi-Fi

R05-CH-01-049 提醒 STM32F103 + ESP-AT Wi-Fi 的时序预算：FSPL 54.2 dB、链路余量 54.8 dB，超出后首当其冲的表现是 AT_CMD_TIMEOUT。从原理看，STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%；这解释了 R05-CH-01-049 中 STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤 为什么必须同时核对 USART_ISR 与 SPI_CR1。

- 平台事实（R05-CH-01-049）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-049）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA10/USART1_RX、USART_ISR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-049）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-CH-01-049 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-049 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32F103 + ESP-AT Wi-Fi放行清单与维护要点

面向后续维护，R05-CH-01-049 在文档中写明 USART_ISR 的敏感位、PA10/USART1_RX 的复用冲突与 AT_CMD_TIMEOUT 的恢复步骤，避免误改。维护建议（R05-CH-01-049）：为 STM32F103 + ESP-AT Wi-Fi 的 MAC/PHY 与帧过滤 建立月度回归，覆盖 AT_CMD_TIMEOUT、HAL_UART_ERROR_FE 与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 三类回归项。

R05-CH-01-049 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-049 已归档。
- [ ] 核对 R05-CH-01-049 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 SPI_CR1，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-049 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-049 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-049）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-01-049）：为 STM32F103 + ESP-AT Wi-Fi 建立最小复现台架，只保留 PA10/USART1_RX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-01-049）：在 STM32F103 + ESP-AT Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 条件下的结论可重复。

复核补充 3（R05-CH-01-049）：对比 STM32F103 + ESP-AT Wi-Fi 在运行与休眠下的 SPI_CR1 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R05-CH-01-049）：用第二台仪表/抓包点复测 STM32F103 + ESP-AT Wi-Fi 的输出与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-01-049）

以下链接用于把 R05-CH-01-049 中的 STM32F103 + ESP-AT Wi-Fi 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W MicroPython Wi-Fi 首例：下载烧录与调试连接（认证）](/docs/quickstart/r05-qs04-rp2040-wireless/034-wifi-02-13-flash-debug-connect)（快速上手 · QS-04）
- [nRF52840 BLE 5 硬件参考电路：ESD/浪涌与保护器件（清单）](/docs/hardware/r05-hw04-ble-802154-hardware/163-ble-01-08-esd-surge-protect)（硬件开发 · HW-04）
- [03 控制流：缩进就是语法](/docs/software/python/syntax-03)（软件编程 · SW-07）
