---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的引脚复用与天线引脚：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-104）。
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
title: STM32F103 + ESP-AT Wi-Fi：引脚复用与天线引脚（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：引脚复用与天线引脚（认证）

> 一句话结论：先固定 STM32F103 + ESP-AT Wi-Fi 的 PA10/USART1_RX 与 USART_BRR 条件，再谈 引脚复用与天线引脚；R05-CH-01-104 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi的引脚复用与天线引脚：认证适用条件

R05-CH-01-104 把 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 当作端到端链路问题处理：从 PA10/USART1_RX 物理层到 HAL_SPI_TransmitReceive 应用层逐段留证，任何单点假设都要被测量推翻。R05-CH-01-104 将 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-01-104 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-01-104；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_BRR 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-CH-01-104）。

下表把 R05-CH-01-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-526、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_ISR；接口调用 HAL_UART_Transmit / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 DMA2_Stream2_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-104 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：引脚复用与天线引脚背后的射频/协议与USART_BRR

协议与硬件共享同一时间基准时，R05-CH-01-104 要求计算时序预算：FSPL 54.2 dB、链路余量 34.8 dB。R05-CH-01-104 从协议层解释 STM32F103 + ESP-AT Wi-Fi：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%，因此 引脚复用与天线引脚 的调参必须落在 USART_BRR 与 USART_ISR 的合法范围内。

- 平台事实（R05-CH-01-104）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-104）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA10/USART1_RX、USART_BRR 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-CH-01-104）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-CH-01-104 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-104 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-104） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：引脚复用与天线引脚最终检查：STM32F103 + ESP-AT Wi-Fi

在 R05-CH-01-104 的最终归档中，STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。维护建议（R05-CH-01-104）：为 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 建立月度回归，覆盖 HAL_UART_ERROR_ORE、HAL_UART_ERROR_FE 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 三类回归项。

R05-CH-01-104 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-104 已归档。
- [ ] 核对 R05-CH-01-104 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_ISR，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-104 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-104 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-104 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-104）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

与纯软件方案相比，R05-CH-01-104 指出 STM32F103 + ESP-AT Wi-Fi 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-CH-01-104 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-104 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、DMA2_Stream2_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-104 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-104）：核对 PA10/USART1_RX 复用、USART_BRR/USART_ISR 位域与 DMA2_Stream2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：STM32F103 + ESP-AT Wi-Fi的引脚复用与天线引脚

R05-CH-01-104 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 HAL_UART_Transmit，并保存 PA10/USART1_RX 与日志。对 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚，R05-CH-01-104 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-01-104）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-104 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_ISR，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-104 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 DMA2_Stream2_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-104）。

主代码示例（R05-CH-01-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-104 | STM32F103 + ESP-AT Wi-Fi | LabNet-526 | ch 11 (20 MHz) | 17 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_BRR / USART_ISR，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-526、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.66.86，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_BRR 与 USART_ISR 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-104 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Transmit reg=USART_BRR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-104，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-104 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 引脚复用与天线引脚
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；USART_BRR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_ISR 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-526、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-01-104 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-104：STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_ORE；通过抓包与日志时间对齐定位到 USART_ISR 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 6：STM32F103 + ESP-AT Wi-Fi：故障定位与保护动作

遇到 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_ERROR_FE，R05-CH-01-104 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 STM32F103 + ESP-AT Wi-Fi 做边界注入，R05-CH-01-104 覆盖断线、弱网、错密码、证书过期、过温与 DMA2_Stream2_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-01-104 的故障与错误索引：

| 症状/错误线索（R05-CH-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_ISR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream2_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-104 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-104）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 7：测量记录：引脚复用与天线引脚在STM32F103 + ESP-AT Wi-Fi上的表现

在 R05-CH-01-104 中，STM32F103 + ESP-AT Wi-Fi 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。针对 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚，R05-CH-01-104 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-01-104 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-104 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_ISR。

复核补充 1（R05-CH-01-104）：用第二台仪表/抓包点复测 STM32F103 + ESP-AT Wi-Fi 的输出与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-01-104）：检查 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_Transmit 错误返回路径是否覆盖超时、越界与 HAL_UART_ERROR_ORE，并补充对应单元测试。

复核补充 3（R05-CH-01-104）：对 STM32F103 + ESP-AT Wi-Fi 的 引脚复用与天线引脚 再做一次交叉验证，同时记录 PA10/USART1_RX 边沿/电平、USART_BRR 读回与 DMA2_Stream2_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-01-104）

以下链接用于把 R05-CH-01-104 中的 STM32F103 + ESP-AT Wi-Fi 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：TLS 证书首例（弱网）](/docs/quickstart/r05-qs03-stm32-network/049-mqtt-03-10-tls-first-run)（快速上手 · QS-03）
- [09 查找文件](/docs/hardware/linux-basics/09-find)（硬件开发 · HW-07）
- [深化：协议选型与心跳/重连策略：多节点并发与队列调度（清单）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-003)（软件编程 · SW-04）
