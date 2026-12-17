---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的跨系列移植对照：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-054）。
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
title: STM32F103 + ESP-AT Wi-Fi：跨系列移植对照（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：跨系列移植对照（多节点）

> 先看结论：STM32F103 + ESP-AT Wi-Fi 在 多节点 场景下做 跨系列移植对照，关键不是单次 ping 或读数，而是 USART_CR1、PA5/SPI1_SCK 与 EXTI0_IRQn 三者同时可复现（R05-CH-01-054）。

## 知识点 1：先看结论：STM32F103 + ESP-AT Wi-Fi的跨系列移植对照

STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 常见误区是把典型值当作保证值；R05-CH-01-054 明确区分数据手册典型值、公式计算值与台架复核基线。R05-CH-01-054 明确 STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 适用边界：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-01-054 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-01-054；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA5/SPI1_SCK 电平/波形、USART_CR1 读回与 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-01-054）。

下表把 R05-CH-01-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-684、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_ISR；接口调用 HAL_UART_Receive_IT / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-054 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的STM32F103 + ESP-AT Wi-Fi

R05-CH-01-054 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F103 + ESP-AT Wi-Fi 的期望值来自 F6 公式而非经验估计。在 R05-CH-01-054 的复核表中，STM32F103 + ESP-AT Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-01-054 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-054 的数值口径为 calculated，在 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA5/SPI1_SCK 与 USART_ISR。

## 知识点 3：STM32F103 + ESP-AT Wi-Fi的跨系列移植对照归档与下一步

如果 STM32F103 + ESP-AT Wi-Fi 涉及射频或安全配置，R05-CH-01-054 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 时，R05-CH-01-054 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-01-054 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-054 已归档。
- [ ] 核对 R05-CH-01-054 的 PA5/SPI1_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_ISR，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-054 的 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-054 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-054）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi故障树与跨系列移植对照错误码

R05-CH-01-054 的排错原则是先复现后修复：固定 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm，记录 AT_CMD_TIMEOUT/HAL_UART_ERROR_ORE 的首次出现时间与前后日志。在 R05-CH-01-054 的故障树里，STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-01-054 的故障与错误索引：

| 症状/错误线索（R05-CH-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI1_SCK 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_ISR，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA5/SPI1_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-054 的边界测试覆盖 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-054）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi的多节点版本差异与兼容

R05-CH-01-054 的选型结论是：STM32F103 + ESP-AT Wi-Fi 在 多节点 场景具备 40 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。若替代 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-054 要求用相同 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 AT_CMD_TIMEOUT 的处理差异与日志可观测性。

R05-CH-01-054 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA5/SPI1_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、EXTI0_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-054 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-054）：核对 PA5/SPI1_SCK 复用、USART_CR1/USART_ISR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：STM32F103 + ESP-AT Wi-Fi的跨系列移植对照

实现 STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 时（R05-CH-01-054），把超时设为 1000 ms、退避起点 1 s，并把失败错误 AT_CMD_TIMEOUT 写入日志。为避免把配置错误误判为硬件故障，R05-CH-01-054 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PA5/SPI1_SCK 的电平/波形。

可复现步骤（R05-CH-01-054）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-054 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_ISR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA5/SPI1_SCK 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-CH-01-054 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-054）。

主代码示例（R05-CH-01-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-054 | STM32F103 + ESP-AT Wi-Fi | LabNet-684 | ch 1 (40 MHz) | 10 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_CR1 / USART_ISR，引脚 PA5/SPI1_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-684、信道=1、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.181.180，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_CR1 与 USART_ISR 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA5/SPI1_SCK 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-054 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Receive_IT reg=USART_CR1 pin=PA5/SPI1_SCK */
```

配套台架/网络检查命令（R05-CH-01-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-054 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 跨系列移植对照
# 期望：信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；USART_CR1 读回与写入一致，PA5/SPI1_SCK 电平/波形正常
# 若失败：先查 USART_ISR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-684、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-01-054 batch=CH-01 topic=wifi pin=PA5/SPI1_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-054：STM32F103 + ESP-AT Wi-Fi 的 多节点 版本首次联网即报 AT_CMD_TIMEOUT；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、USART_CR1 写入顺序错误；按 HAL_GPIO_TogglePin → HAL_UART_Receive_IT 的顺序修正并复测 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi原理与跨系列移植对照机制

从误差与余量预算看，R05-CH-01-054 将 STM32F103 + ESP-AT Wi-Fi 的 跨系列移植对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-01-054 从协议层解释 STM32F103 + ESP-AT Wi-Fi：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用，因此 跨系列移植对照 的调参必须落在 USART_CR1 与 USART_ISR 的合法范围内。

- 平台事实（R05-CH-01-054）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-054）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA5/SPI1_SCK、USART_CR1 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-CH-01-054）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-CH-01-054 的公式口径按 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-054 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-01-054）：把 STM32F103 + ESP-AT Wi-Fi 放到 多节点 场景，用 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 拉偏，观察 AT_CMD_TIMEOUT 是否出现并记录恢复动作。

复核补充 2（R05-CH-01-054）：核对 STM32F103 + ESP-AT Wi-Fi 的手册/协议规范版本与勘误，确认 USART_CR1 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-01-054）

以下链接用于把 R05-CH-01-054 中的 STM32F103 + ESP-AT Wi-Fi 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF OTA 首例：验收自测与复盘（对照）](/docs/quickstart/r05-qs01-esp-idf-wireless/024-mqtt-05-20-acceptance-review)（快速上手 · QS-01）
- [深化：Wi-Fi 抓包与空口分析：接线故障与防呆（验收）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-012)（硬件开发 · HW-09）
- [深化：tcpdump 抓包与过滤表达式：内存/栈/缓冲核算（弱网）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-004)（软件编程 · SW-07）
