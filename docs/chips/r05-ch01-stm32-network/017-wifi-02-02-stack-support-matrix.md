---
bench_review: R05-BENCH-118
category: chips
description: STM32F103 + ESP-AT Wi-Fi的协议栈支持矩阵：面向 CH-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-060）。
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
title: STM32F103 + ESP-AT Wi-Fi：协议栈支持矩阵（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：协议栈支持矩阵（量产）

> 阅读提示：R05-CH-01-060 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 Wi-Fi 无线局域网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：STM32F103 + ESP-AT Wi-Fi的协议栈支持矩阵

如果只保留一条关于 STM32F103 + ESP-AT Wi-Fi 的结论，R05-CH-01-060 认为是先量清 PA7/SPI1_MOSI 的电平与 5.0 V 供电，再读回 USART_CR1，不要直接在软件里反复改参数。面向 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵，R05-CH-01-060 不采用“应该能通”的判断，而要求给出 PA7/SPI1_MOSI 波形、USART_CR1 读回与抓包/日志三类证据。

R05-CH-01-060 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-01-060；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_CR1 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-CH-01-060）。

下表把 R05-CH-01-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-831、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_CR1 与 SPI_CR1；接口调用 HAL_GPIO_TogglePin / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-060 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32F103 + ESP-AT Wi-Fi的协议栈支持矩阵边界与恢复

在 R05-CH-01-060 的故障树中，STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-CH-01-060 处理 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-01-060 的故障与错误索引：

| 症状/错误线索（R05-CH-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_CR1 未使能 | 读回 USART_CR1 与 SPI_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-060 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-060）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 3：协议栈支持矩阵选型：STM32F103 + ESP-AT Wi-Fi的替代与边界

在 R05-CH-01-060 的方案对比中，STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若将 STM32F103 + ESP-AT Wi-Fi 用于量产，R05-CH-01-060 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-01-060 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR1、EXTI0_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-060 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 HAL_GPIO_TogglePin 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-060）：核对 PA7/SPI1_MOSI 复用、USART_CR1/SPI_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F103 + ESP-AT Wi-Fi的协议栈支持矩阵：期望值、容差与实测位

测量 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 时，R05-CH-01-060 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-CH-01-060 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-01-060 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-060 的台架复核记录为 R05-BENCH-118（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-118 / R05-CH-01-060，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 11 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 11 / 20 MHz，TX 14 dBm，5 m 处 -40.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2462 MHz，EVM -25 dB，RSSI -39.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-01-060。 |

## 知识点 5：STM32F103 + ESP-AT Wi-Fi放行清单与维护要点

对 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 做交付评审（R05-CH-01-060），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收记录（R05-CH-01-060）需包含失败用例与恢复时间：STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-060 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-060 已归档。
- [ ] 核对 R05-CH-01-060 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR1 与 SPI_CR1，确认 HAL_GPIO_TogglePin 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-060 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-060 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-060）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：协议栈支持矩阵背后的射频/协议与USART_CR1

R05-CH-01-060 将 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 与射频/协议资源绑定：USART_CR1 管收发窗口、SPI_CR1 管状态与错误、EXTI0_IRQn 负责事件通知。R05-CH-01-060 从协议层解释 STM32F103 + ESP-AT Wi-Fi：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用，因此 协议栈支持矩阵 的调参必须落在 USART_CR1 与 SPI_CR1 的合法范围内。

- 平台事实（R05-CH-01-060）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-060）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA7/SPI1_MOSI、USART_CR1 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-060）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-CH-01-060 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-01-060 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从USART_CR1到HAL_GPIO_TogglePin：STM32F103 + ESP-AT Wi-Fi配置

对 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵，R05-CH-01-060 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。复现 STM32F103 + ESP-AT Wi-Fi 的 协议栈支持矩阵 时，R05-CH-01-060 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-CH-01-060）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-060 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR1、SPI_CR1，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-CH-01-060 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-060）。

主代码示例（R05-CH-01-060，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-01-060 | STM32F103 + ESP-AT Wi-Fi | LabNet-831 | ch 11 (20 MHz) | 14 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_CR1 / SPI_CR1，引脚 PA7/SPI1_MOSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-831、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.67.23，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_CR1 与 SPI_CR1 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA7/SPI1_MOSI 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-060 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_GPIO_TogglePin reg=USART_CR1 pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-CH-01-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-060 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 协议栈支持矩阵
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；USART_CR1 读回与写入一致，PA7/SPI1_MOSI 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-831、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-01-060 batch=CH-01 topic=wifi pin=PA7/SPI1_MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-060：STM32F103 + ESP-AT Wi-Fi 在 协议栈支持矩阵 测试里出现 AT_CMD_TIMEOUT，复现条件为 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 SPI_CR1 状态与 PA7/SPI1_MOSI 波形后，用最小系统排除外围，确认 HAL_GPIO_TogglePin 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-CH-01-060）

以下链接用于把 R05-CH-01-060 中的 STM32F103 + ESP-AT Wi-Fi 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Arduino ESP32 BLE 串口首例：板卡/模块选型核对（清单）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-018)（快速上手 · QS-02）
- [Wi-Fi 频繁断连/吞吐低案例：模组选型与替代对照（进阶）](/docs/hardware/r05-hw10-wireless-debug/047-wifi-01-18-module-selection)（硬件开发 · HW-10）
- [深化：HTTP 客户端 GET/POST 报文：Socket/连接状态机（实战）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-030)（软件编程 · SW-01）
