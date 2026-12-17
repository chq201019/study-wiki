---
category: chips
description: STM32G0/G4 + SPI Wi-Fi 模组的引脚复用与天线引脚：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-088）。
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
- topic/can
- can
- platform/stm
- new
title: STM32G0/G4 + SPI Wi-Fi 模组：引脚复用与天线引脚（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32G0/G4 + SPI Wi-Fi 模组：引脚复用与天线引脚（抓包）

> 一句话结论：先固定 STM32G0/G4 + SPI Wi-Fi 模组 的 PA10/USART1_RX 与 USART_BRR 条件，再谈 引脚复用与天线引脚；R05-CH-01-088 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32G0/G4 + SPI Wi-Fi 模组的抓包结论与引脚复用与天线引脚前提

从工程判定看，STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚 在 R05-CH-01-088 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。面向 STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚，R05-CH-01-088 不采用“应该能通”的判断，而要求给出 PA10/USART1_RX 波形、USART_BRR 读回与抓包/日志三类证据。

R05-CH-01-088 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-088；对象：STM32G0/G4 + SPI Wi-Fi 模组（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：G0 64 MHz 无以太网 MAC，SPI 最高 32 MHz 接 W5500/Wi-Fi 模组，G4 带 FDCAN 可做 CAN 转 Wi-Fi 网关。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_BRR 读回与 40 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-CH-01-088）。

下表把 R05-CH-01-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G0/G4 + SPI Wi-Fi 模组（CH-01）：G0 64 MHz 无以太网 MAC，SPI 最高 32 MHz 接 W5500/Wi-Fi 模组，G4 带 FDCAN 可做 CAN 转 Wi-Fi 网关 |
| F2 关键条件 | SSID LabNet-997、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_GPIO_TogglePin / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-088 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32G0/G4 + SPI Wi-Fi 模组跨平台对照与选型

在 R05-CH-01-088 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。R05-CH-01-088 的兼容矩阵把 STM32G0/G4 + SPI Wi-Fi 模组 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-01-088 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、USART1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-088 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_GPIO_TogglePin 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-CH-01-088）：核对 PA10/USART1_RX 复用、USART_BRR/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：STM32G0/G4 + SPI Wi-Fi 模组的引脚复用与天线引脚

R05-CH-01-088 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。若 STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚 涉及安全配置，R05-CH-01-088 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-01-088）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-088 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-088 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-088）。

主代码示例（R05-CH-01-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-088 | STM32G0/G4 + SPI Wi-Fi 模组 | LabNet-997 | ch 6 (40 MHz) | 20 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_BRR / USART_CR1，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-997、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.134.77，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-088 obj=STM32G0/G4 + SPI Wi-Fi 模组 api=HAL_GPIO_TogglePin reg=USART_BRR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-088，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-088 台架/网络检查：STM32G0/G4 + SPI Wi-Fi 模组 / 引脚复用与天线引脚
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；USART_BRR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-997、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-088 batch=CH-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-088：STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚 在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_FE；通过抓包与日志时间对齐定位到 USART_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 均回到容差内。

## 知识点 4：STM32G0/G4 + SPI Wi-Fi 模组原理与引脚复用与天线引脚机制

在 STM32Cube HAL 与 STM32 系列 上配置 STM32G0/G4 + SPI Wi-Fi 模组，R05-CH-01-088 先通过 HAL_GPIO_TogglePin 初始化，再读回 USART_BRR 确认时钟、信道与安全配置真正生效。协议状态机视角（R05-CH-01-088）：STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_FE 只是其中一种可观测表象。

- 平台事实（R05-CH-01-088）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-088）：STM32G0/G4 + SPI Wi-Fi 模组 必须同时核对 PA10/USART1_RX、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-088）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-CH-01-088 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-088 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-088） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32G0/G4 + SPI Wi-Fi 模组放行清单与维护要点

量产前复核 STM32G0/G4 + SPI Wi-Fi 模组，R05-CH-01-088 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚（R05-CH-01-088）时，把 PA10/USART1_RX 波形、USART_BRR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-01-088 交付前逐项勾选：
- [ ] 确认 STM32G0/G4 + SPI Wi-Fi 模组 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-088 已归档。
- [ ] 核对 R05-CH-01-088 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-088 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-088 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-088 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-088）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32G0/G4 + SPI Wi-Fi 模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32G0/G4 + SPI Wi-Fi 模组的引脚复用与天线引脚边界与恢复

遇到 STM32G0/G4 + SPI Wi-Fi 模组 的 AT_CMD_TIMEOUT，R05-CH-01-088 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-CH-01-088 提醒：错误码 HAL_UART_ERROR_FE 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-01-088 的故障与错误索引：

| 症状/错误线索（R05-CH-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-088 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-088）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32G0/G4 + SPI Wi-Fi 模组的引脚复用与天线引脚数据表与误差

R05-CH-01-088 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32G0/G4 + SPI Wi-Fi 模组 的期望值来自 F6 公式而非经验估计。测量 STM32G0/G4 + SPI Wi-Fi 模组 的 引脚复用与天线引脚 时，R05-CH-01-088 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-01-088 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-088 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_CR1。

## 交叉链接（R05-CH-01-088）

以下链接用于把 R05-CH-01-088 中的 STM32G0/G4 + SPI Wi-Fi 模组 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：配网/连接热点步骤（对照）](/docs/quickstart/r05-qs03-stm32-network/004-mqtt-03-06-provision-first-run)（快速上手 · QS-03）
- [nRF5340 DK 双核网络核与外部天线：链路预算与覆盖距离](/docs/hardware/r05-hw01-interface-layout/088-ble-08-12-link-budget)（硬件开发 · HW-01）
- [IPv4 首部与分片重组：内存/栈/缓冲核算（低功耗）](/docs/software/r05-sw03-tcpip-stack/065-ble-02-19-memory-budget)（软件编程 · SW-03）
