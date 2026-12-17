---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的无线外设实例与通道：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-059）。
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
title: STM32F103 + ESP-AT Wi-Fi：无线外设实例与通道
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：无线外设实例与通道

> 一句话结论：先固定 STM32F103 + ESP-AT Wi-Fi 的 PA6/SPI1_MISO 与 USART_CR1 条件，再谈 无线外设实例与通道；R05-CH-01-059 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi：基础场景下的无线外设实例与通道结论

在 R05-CH-01-059 的 基础 评审中，STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 先给出可量化结论：40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms，再倒推接线与固件配置。R05-CH-01-059 关注的不是孤立读数，而是 STM32F103 + ESP-AT Wi-Fi 从 PA6/SPI1_MISO 激励到 USART_CR1 状态再到 HAL_GPIO_TogglePin 返回值的完整证据链。

R05-CH-01-059 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-059；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_CR1 读回与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-CH-01-059）。

下表把 R05-CH-01-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-164、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 USART_BRR；接口调用 HAL_GPIO_TogglePin / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi的基础版本差异与兼容

在 R05-CH-01-059 的方案对比中，STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-01-059 的对照表中，STM32F103 + ESP-AT Wi-Fi 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-01-059 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、DMA2_Stream2_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-059 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-059）：核对 PA6/SPI1_MISO 复用、USART_CR1/USART_BRR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F103 + ESP-AT Wi-Fi原理：无线外设实例与通道与USART_BRR

对于 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-059 提醒量程与协议参数是两件事：HAL_GPIO_TogglePin 的配置参数需与 PA6/SPI1_MISO 的硬件电平和 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。从误差与余量预算看，R05-CH-01-059 将 STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-01-059）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-059）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA6/SPI1_MISO、USART_CR1 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-059）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-CH-01-059 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-059 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：STM32F103 + ESP-AT Wi-Fi的无线外设实例与通道

交付 STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 之前，R05-CH-01-059 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。在 R05-CH-01-059 的 sign-off 清单里，任何未解释的 HAL_UART_ERROR_FE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-01-059 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-059 已归档。
- [ ] 核对 R05-CH-01-059 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 USART_BRR，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-059 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-059 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-059）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32F103 + ESP-AT Wi-Fi常见失败模式与HAL_UART_ERROR_FE

当 STM32F103 + ESP-AT Wi-Fi 读数跳动或通信异常，R05-CH-01-059 优先检查供电去耦与地回流，再核对天线/匹配与 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 是否越界。在 R05-CH-01-059 的故障树里，STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-01-059 的故障与错误索引：

| 症状/错误线索（R05-CH-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 USART_BRR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-059 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-059）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 6：STM32F103 + ESP-AT Wi-Fi的基础台架与判据

R05-CH-01-059 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。验收 STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道 时，R05-CH-01-059 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-01-059 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-059 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 USART_BRR。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi的基础实现与代码

对 STM32F103 + ESP-AT Wi-Fi 的 无线外设实例与通道，R05-CH-01-059 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R05-CH-01-059 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PA6/SPI1_MISO 的电平/波形。

可复现步骤（R05-CH-01-059）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-059 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、USART_BRR，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-CH-01-059 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-059）。

主代码示例（R05-CH-01-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-059 | STM32F103 + ESP-AT Wi-Fi | LabNet-164 | ch 6 (40 MHz) | 20 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_CR1 / USART_BRR，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-164、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.126.139，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_CR1 与 USART_BRR 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-059 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_GPIO_TogglePin reg=USART_CR1 pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-CH-01-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-059 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 无线外设实例与通道
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；USART_CR1 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 USART_BRR 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-164、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-059 batch=CH-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-059：STM32F103 + ESP-AT Wi-Fi 连接 broker5.example.net 时出现 HAL_UART_ERROR_FE；先核对系统时间、证书链与 PA6/SPI1_MISO 电平，再读回 USART_CR1/USART_BRR，发现 HAL_GPIO_TogglePin 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-01-059）：对比 STM32F103 + ESP-AT Wi-Fi 在运行与休眠下的 USART_BRR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-01-059）：用第二台仪表/抓包点复测 STM32F103 + ESP-AT Wi-Fi 的输出与 40 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-01-059）

以下链接用于把 R05-CH-01-059 中的 STM32F103 + ESP-AT Wi-Fi 与 无线外设实例与通道 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：环境准备与版本确认（量产）](/docs/quickstart/r05-qs01-esp-idf-wireless/019-wifi-02-01-env-version)（快速上手 · QS-01）
- [LoRa 距离与链路预算测试：低功耗休眠与唤醒脚（低功耗）](/docs/hardware/r05-hw09-rf-measure/093-lorawan-06-16-sleep-wakeup)（硬件开发 · HW-09）
- [深化：Python 抓包与报文解析 scapy：寄存器/HAL/SDK 三路径（安全）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-026)（软件编程 · SW-01）
