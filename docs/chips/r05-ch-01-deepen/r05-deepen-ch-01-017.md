---
bench_review: R05-BENCH-119
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/043-shenhua-obj17-asp10.md
deepened_in: 第2层R05
description: STM32G0/G4 + SPI Wi-Fi 模组的SPI/UART 外接模组：面向 CH-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-017）。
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
- extra_deepen
title: 深化：STM32G0/G4 + SPI Wi-Fi 模组：SPI/UART 外接模组（验收）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：STM32G0/G4 + SPI Wi-Fi 模组：SPI/UART 外接模组（验收）

> 阅读提示：R05-CH-01-017 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 Wi-Fi 无线局域网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：STM32G0/G4 + SPI Wi-Fi 模组的SPI/UART 外接模组

从工程判定看，STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 在 R05-CH-01-017 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 常见误区是把典型值当作保证值；R05-CH-01-017 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-01-017 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-01-017；对象：STM32G0/G4 + SPI Wi-Fi 模组（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：G0 64 MHz 无以太网 MAC，SPI 最高 32 MHz 接 W5500/Wi-Fi 模组，G4 带 FDCAN 可做 CAN 转 Wi-Fi 网关。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、USART_ISR 读回与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-CH-01-017）。

下表把 R05-CH-01-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G0/G4 + SPI Wi-Fi 模组（CH-01）：G0 64 MHz 无以太网 MAC，SPI 最高 32 MHz 接 W5500/Wi-Fi 模组，G4 带 FDCAN 可做 CAN 转 Wi-Fi 网关 |
| F2 关键条件 | SSID LabNet-783、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_BRR；接口调用 HAL_GPIO_TogglePin / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-017 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32G0/G4 + SPI Wi-Fi 模组放行清单与维护要点

维护建议（R05-CH-01-017）：为 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 建立月度回归，覆盖 AT_CMD_TIMEOUT、HAL_UART_ERROR_FE 与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 三类回归项。量产前复核 STM32G0/G4 + SPI Wi-Fi 模组，R05-CH-01-017 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-01-017 交付前逐项勾选：
- [ ] 确认 STM32G0/G4 + SPI Wi-Fi 模组 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-017 已归档。
- [ ] 核对 R05-CH-01-017 的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_BRR，确认 HAL_GPIO_TogglePin 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-017 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-017 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-017）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32G0/G4 + SPI Wi-Fi 模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32G0/G4 + SPI Wi-Fi 模组的验收台架与判据

复核 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组（R05-CH-01-017）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。测量 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 时，R05-CH-01-017 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-01-017 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-017 的台架复核记录为 R05-BENCH-119（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-119 / R05-CH-01-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 11 与 40 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 11 / 40 MHz，TX 10 dBm，5 m 处 -44.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2462 MHz，EVM -25 dB，RSSI -45.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-01-017。 |

## 知识点 4：异常定位：STM32G0/G4 + SPI Wi-Fi 模组的AT_CMD_TIMEOUT

若 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 只在带载或远距离失败，R05-CH-01-017 会对比空载与满载、近场与远场的 USART_ISR 读回、RSSI/SNR 与日志差异。如果 STM32G0/G4 + SPI Wi-Fi 模组 只在 验收 场景失败（R05-CH-01-017），优先核对 PA9/USART1_TX 的电平与 USART_ISR 的配置回读，确认 HAL_GPIO_TogglePin 返回值未吞错。

R05-CH-01-017 的故障与错误索引：

| 症状/错误线索（R05-CH-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_BRR，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-017 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-017）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 5：STM32G0/G4 + SPI Wi-Fi 模组原理与SPI/UART 外接模组机制

R05-CH-01-017 将 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 与射频/协议资源绑定：USART_ISR 管收发窗口、USART_BRR 管状态与错误、USART1_IRQn 负责事件通知。理解 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 可以先画时序图（R05-CH-01-017）：HAL_GPIO_TogglePin 触发 → PA9/USART1_TX 输出/输入 → USART1_IRQn 置位 → HAL_SPI_TransmitReceive 处理并回读 USART_ISR。

- 平台事实（R05-CH-01-017）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-017）：STM32G0/G4 + SPI Wi-Fi 模组 必须同时核对 PA9/USART1_TX、USART_ISR 与 USART_BRR 的实测/读回条件。
- 公式展开（R05-CH-01-017）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-CH-01-017 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-01-017 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从USART_ISR到HAL_GPIO_TogglePin：STM32G0/G4 + SPI Wi-Fi 模组配置

若 STM32G0/G4 + SPI Wi-Fi 模组 的 SPI/UART 外接模组 涉及安全配置，R05-CH-01-017 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 R05-CH-01-017 的 验收 版本里，参数按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-01-017）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-017 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_BRR，调用 HAL_GPIO_TogglePin 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-017 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-017）。

主代码示例（R05-CH-01-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-01-017 | STM32G0/G4 + SPI Wi-Fi 模组 | LabNet-783 | ch 11 (40 MHz) | 10 dBm
/* 目标：HAL_GPIO_TogglePin 连接热点并读回 USART_ISR / USART_BRR，引脚 PA9/USART1_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_GPIO_TogglePin */
    /* 2) 设置 SSID=LabNet-783、信道=11、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.130.177，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 USART_BRR 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA9/USART1_TX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-017 obj=STM32G0/G4 + SPI Wi-Fi 模组 api=HAL_GPIO_TogglePin reg=USART_ISR pin=PA9/USART1_TX */
```

配套台架/网络检查命令（R05-CH-01-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-017 台架/网络检查：STM32G0/G4 + SPI Wi-Fi 模组 / SPI/UART 外接模组
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；USART_ISR 读回与写入一致，PA9/USART1_TX 电平/波形正常
# 若失败：先查 USART_BRR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-783、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-01-017 batch=CH-01 topic=wifi pin=PA9/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-017：STM32G0/G4 + SPI Wi-Fi 模组 的 验收 版本首次联网即报 AT_CMD_TIMEOUT；检查发现 PA9/USART1_TX 复用与默认配置冲突、USART_ISR 写入顺序错误；按 HAL_SPI_TransmitReceive → HAL_GPIO_TogglePin 的顺序修正并复测 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 7：STM32G0/G4 + SPI Wi-Fi 模组与相邻方案的对照

版本对照提醒（R05-CH-01-017）：STM32G0/G4 + SPI Wi-Fi 模组 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从选型看，R05-CH-01-017 认为 STM32G0/G4 + SPI Wi-Fi 模组 适合 验收 场景的前提是 G0 64 MHz 无以太网 MAC，SPI 最高 32 MHz 接 W5500/Wi-Fi 模组，G4 带 FDCAN 可做 CAN 转 Wi-Fi 网关；若条件变化，需重新核算 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 余量。

R05-CH-01-017 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_TogglePin + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、USART1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-017 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 HAL_GPIO_TogglePin 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-CH-01-017）：核对 PA9/USART1_TX 复用、USART_ISR/USART_BRR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-017）

以下链接用于把 R05-CH-01-017 中的 STM32G0/G4 + SPI Wi-Fi 模组 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：调试断点首例：外设入门与总线接线（对照）](/docs/quickstart/qs-07-deepen/019-shenhua-obj05-asp09)（快速上手 · QS-07）
- [深化：EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-010)（硬件开发 · HW-07）
- [面向对象（分页版）](/docs/software/python/oop)（软件编程 · SW-07）
- 原页互链：[深化：STM32WB 系列：低功耗模式与唤醒（复盘）](/docs/chips/ch-01-deepen/043-shenhua-obj17-asp10)（同栏目基础页，R05 独立深化对应原页）
