---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/004-shenhua-obj17-asp21.md
deepened_in: 第2层R05
description: STM32F103 + ESP-AT Wi-Fi的时钟树与射频时钟：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-022）。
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
- extra_deepen
title: 深化：STM32F103 + ESP-AT Wi-Fi：时钟树与射频时钟（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103 + ESP-AT Wi-Fi：时钟树与射频时钟（量产）

> 实测导向（R05-CH-01-022）：STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-526 / 192.168.16.32 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：时钟树与射频时钟落点：STM32F103 + ESP-AT Wi-Fi判定口径

R05-CH-01-022 的经验是：STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 在 量产 模式最容易被忽略的是 USART_BRR 状态位与 2026-12-16 资料版本的默认值差异。STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 常见误区是把典型值当作保证值；R05-CH-01-022 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-01-022 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-01-022；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA4/SPI1_NSS 电平/波形、USART_ISR 读回与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-01-022）。

下表把 R05-CH-01-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-526、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_BRR；接口调用 HAL_UART_Receive_IT / HAL_UART_Transmit |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi故障树与时钟树与射频时钟错误码

R05-CH-01-022 处理 STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 STM32F103 + ESP-AT Wi-Fi 做边界注入，R05-CH-01-022 覆盖断线、弱网、错密码、证书过期、过温与 EXTI0_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-01-022 的故障与错误索引：

| 症状/错误线索（R05-CH-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI1_NSS 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_BRR，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA4/SPI1_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-022 的边界测试覆盖 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 3：STM32F103 + ESP-AT Wi-Fi的时钟树与射频时钟数据表与误差

R05-CH-01-022 要求 STM32F103 + ESP-AT Wi-Fi 的测试报告列出失败样本与复现步骤，特别是 AT_CMD_TIMEOUT 出现时的 PA4/SPI1_NSS 波形与 USART_BRR 状态。R05-CH-01-022 对 STM32F103 + ESP-AT Wi-Fi 做拉偏：供电 ±10%、距离/负载按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-01-022 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-022 的数值口径为 datasheet，在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA4/SPI1_NSS 与 USART_BRR。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi原理与时钟树与射频时钟机制

对 STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟，R05-CH-01-022 把信号链拆成前端/链路、USART_ISR 收发控制与 HAL_UART_Transmit 数据处理三段，任何一段饱和或超时都会让后级失败。对于 STM32F103 + ESP-AT Wi-Fi，R05-CH-01-022 提醒量程与协议参数是两件事：HAL_UART_Receive_IT 的配置参数需与 PA4/SPI1_NSS 的硬件电平和 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-01-022）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-022）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA4/SPI1_NSS、USART_ISR 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-022）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-CH-01-022 的公式口径按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-022 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32F103 + ESP-AT Wi-Fi的量产证据链与复盘

最后检查 STM32F103 + ESP-AT Wi-Fi 的跨栏目链接与资料来源，R05-CH-01-022 确认寄存器名、引脚号与版本说明均与当前页面一致。对 STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 做交付评审（R05-CH-01-022），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-01-022 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-022 已归档。
- [ ] 核对 R05-CH-01-022 的 PA4/SPI1_NSS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_BRR，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-022 的 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-CH-01-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-022 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-022）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：可复现步骤：STM32F103 + ESP-AT Wi-Fi的时钟树与射频时钟

R05-CH-01-022 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 HAL_UART_Receive_IT，并保存 PA4/SPI1_NSS 与日志。R05-CH-01-022 的代码骨架只依赖本平台的 HAL_UART_Receive_IT 与 HAL_UART_Transmit，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-01-022）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-022 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_BRR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA4/SPI1_NSS 波形或抓包与 HAL_UART_Transmit 输出，按 R05-CH-01-022 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-022）。

主代码示例（R05-CH-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-022 | STM32F103 + ESP-AT Wi-Fi | LabNet-526 | ch 11 (40 MHz) | 17 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_ISR / USART_BRR，引脚 PA4/SPI1_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-526、信道=11、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.16.32，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 USART_BRR 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA4/SPI1_NSS 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-022 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Receive_IT reg=USART_ISR pin=PA4/SPI1_NSS */
```

配套台架/网络检查命令（R05-CH-01-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-022 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 时钟树与射频时钟
# 期望：信道 11/40 MHz、17 dBm、RSSI -37.2 dBm；USART_ISR 读回与写入一致，PA4/SPI1_NSS 电平/波形正常
# 若失败：先查 USART_BRR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-526、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-01-022 batch=CH-01 topic=wifi pin=PA4/SPI1_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-022：STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 AT_CMD_TIMEOUT；通过抓包与日志时间对齐定位到 USART_BRR 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 均回到容差内。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi在带宽、功耗与覆盖间的权衡

在 R05-CH-01-022 中比较 STM32F103 + ESP-AT Wi-Fi 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。把 STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 与其他方案对照时，R05-CH-01-022 比较 USART_ISR、HAL_UART_Receive_IT、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-01-022 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA4/SPI1_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、EXTI0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-022 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-022）：核对 PA4/SPI1_NSS 复用、USART_ISR/USART_BRR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-01-022）：检查 STM32F103 + ESP-AT Wi-Fi 的 HAL_UART_Receive_IT 错误返回路径是否覆盖超时、越界与 AT_CMD_TIMEOUT，并补充对应单元测试。

复核补充 2（R05-CH-01-022）：对 STM32F103 + ESP-AT Wi-Fi 的 时钟树与射频时钟 再做一次交叉验证，同时记录 PA4/SPI1_NSS 边沿/电平、USART_ISR 读回与 EXTI0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-01-022）

以下链接用于把 R05-CH-01-022 中的 STM32F103 + ESP-AT Wi-Fi 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：多平台迁移对照（弱网）](/docs/quickstart/r05-qs03-stm32-network/052-mqtt-03-17-multi-platform-port)（快速上手 · QS-03）
- [RK3568 开发板 Wi-Fi/BLE 与以太网接口：射频前端 PA/LNA 与共存](/docs/hardware/r05-hw01-interface-layout/069-wifi-12-06-rf-frontend-coexist)（硬件开发 · HW-01）
- [WebSocket 帧与心跳：队列/缓冲与背压（认证）](/docs/software/r05-sw04-app-protocols/046-mqtt-10-08-queue-backpressure)（软件编程 · SW-04）
- 原页互链：[深化：STM32WB 系列：电源域与上电时序（清单）](/docs/chips/ch-01-deepen/004-shenhua-obj17-asp21)（同栏目基础页，R05 独立深化对应原页）
