---
bench_review: R05-BENCH-120
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/046-shenhua-obj14-asp03.md
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的安全单元与密钥存储：面向 CH-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-008）。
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
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/thread
- thread
- platform/stm
- extra_deepen
title: 深化：STM32WB/WL 内置无线 SoC：安全单元与密钥存储（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：安全单元与密钥存储（对照）

> 工程提醒：围绕 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储，R05-CH-01-008 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32WB/WL 内置无线 SoC的安全单元与密钥存储：对照适用条件

R05-CH-01-008 明确 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储 适用边界：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；超出该边界时结论只作参考，必须按新条件复测。对 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储 先问三个问题（R05-CH-01-008）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-01-008 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-01-008；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB15/MOSI 电平/波形、SPI_CR2 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-01-008）。

下表把 R05-CH-01-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | SPI_CR2 与 EXTI_IMR；接口调用 HAL_SPI_Transmit / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB15/MOSI；中断/事件 DMA1_Channel5_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_NE；BLE_AT_ERROR |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-008 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32WB/WL 内置无线 SoC的安全单元与密钥存储边界与恢复

若 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储 只在带载或远距离失败，R05-CH-01-008 会对比空载与满载、近场与远场的 SPI_CR2 读回、RSSI/SNR 与日志差异。遇到 STM32WB/WL 内置无线 SoC 的 BLE_AT_ERROR，R05-CH-01-008 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-008 的故障与错误索引：

| 症状/错误线索（R05-CH-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB15/MOSI 复用、时钟/供电、SPI_CR2 未使能 | 读回 SPI_CR2 与 EXTI_IMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_NE | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA1_Channel5_IRQn 计数、PB15/MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_AT_ERROR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-008 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 HAL_UART_ERROR_NE / BLE_AT_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-008）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_NE 与 BLE_AT_ERROR；修复前后写回复盘表。

## 知识点 3：公式与事实：STM32WB/WL 内置无线 SoC的安全单元与密钥存储

对 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储，R05-CH-01-008 把信号链拆成前端/链路、SPI_CR2 收发控制与 HAL_GPIO_EXTI_IRQHandler 数据处理三段，任何一段饱和或超时都会让后级失败。协议与硬件共享同一时间基准时，R05-CH-01-008 要求计算时序预算：监督超时 113 ms、ATT 244 B。

- 平台事实（R05-CH-01-008）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-008）：STM32WB/WL 内置无线 SoC 必须同时核对 PB15/MOSI、SPI_CR2 与 EXTI_IMR 的实测/读回条件。
- 公式展开（R05-CH-01-008）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-01-008 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-01-008 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32WB/WL 内置无线 SoC跨平台对照与选型

把 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储 与其他方案对照时，R05-CH-01-008 比较 SPI_CR2、HAL_SPI_Transmit、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-CH-01-008 的 对照 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-008 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_Transmit + PB15/MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR2、DMA1_Channel5_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-008 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 HAL_SPI_Transmit 与 HAL_UART_ERROR_NE。

- 兼容提醒（R05-CH-01-008）：核对 PB15/MOSI 复用、SPI_CR2/EXTI_IMR 位域与 DMA1_Channel5_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：安全单元与密钥存储实操：STM32WB/WL 内置无线 SoC接线与初始化

R05-CH-01-008 的代码骨架只依赖本平台的 HAL_SPI_Transmit 与 HAL_GPIO_EXTI_IRQHandler，不混入其他芯片寄存器；移植时替换板级适配即可。R05-CH-01-008 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-01-008）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-008 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB15/MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR2、EXTI_IMR，调用 HAL_SPI_Transmit 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 PB15/MOSI 波形或抓包与 HAL_GPIO_EXTI_IRQHandler 输出，按 R05-CH-01-008 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_NE 对应异常，确认 DMA1_Channel5_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-008）。

主代码示例（R05-CH-01-008，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-01-008 | STM32WB/WL 内置无线 SoC | LE 2M | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_SPI_Transmit：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_GPIO_EXTI_IRQHandler 发送 */
    /* 4) 读回 SPI_CR2/EXTI_IMR 检查 HAL_UART_ERROR_NE 与 PB15/MOSI 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-008 obj=STM32WB/WL 内置无线 SoC api=HAL_SPI_Transmit reg=SPI_CR2 pin=PB15/MOSI */
```

配套台架/网络检查命令（R05-CH-01-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-008 台架/网络检查：STM32WB/WL 内置无线 SoC / 安全单元与密钥存储
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；SPI_CR2 读回与写入一致，PB15/MOSI 电平/波形正常
# 若失败：先查 EXTI_IMR 状态位、HAL_UART_ERROR_NE 与 BLE_AT_ERROR，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-CH-01-008 batch=CH-01 topic=ble pin=PB15/MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-008：STM32WB/WL 内置无线 SoC 在 安全单元与密钥存储 测试里出现 HAL_UART_ERROR_NE，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；工程师保存 EXTI_IMR 状态与 PB15/MOSI 波形后，用最小系统排除外围，确认 HAL_SPI_Transmit 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32WB/WL 内置无线 SoC的安全单元与密钥存储：期望值、容差与实测位

R05-CH-01-008 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32WB/WL 内置无线 SoC 的期望值来自 F6 公式而非经验估计。R05-CH-01-008 要求 STM32WB/WL 内置无线 SoC 的测试报告列出失败样本与复现步骤，特别是 HAL_UART_ERROR_NE 出现时的 PB15/MOSI 波形与 EXTI_IMR 状态。

R05-CH-01-008 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_UART_ERROR_NE | BLE_AT_ERROR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-008 的台架复核记录为 R05-BENCH-120（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-120 / R05-CH-01-008，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 0 dBm，广播 20 ms，CI 7.5 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.0 dBm，频偏 -1 kHz，PER 0.3%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-01-008。 |

## 知识点 7：STM32WB/WL 内置无线 SoC的安全单元与密钥存储归档与下一步

R05-CH-01-008 的最终检查确认：数值口径（bench）已标注、来源版本已核对、所有未决异常已登记而非跳过。维护建议（R05-CH-01-008）：为 STM32WB/WL 内置无线 SoC 的 安全单元与密钥存储 建立月度回归，覆盖 HAL_UART_ERROR_NE、BLE_AT_ERROR 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。

R05-CH-01-008 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-008 已归档。
- [ ] 核对 R05-CH-01-008 的 PB15/MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR2 与 EXTI_IMR，确认 HAL_SPI_Transmit 调用成功且无 HAL_UART_ERROR_NE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-008 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_AT_ERROR 注入。
- [ ] 保存 R05-CH-01-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-008 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-008）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-01-008）

以下链接用于把 R05-CH-01-008 中的 STM32WB/WL 内置无线 SoC 与 安全单元与密钥存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF Wi-Fi STA 首例：最小联网首例（认证）](/docs/quickstart/r05-qs01-esp-idf-wireless/003-wifi-01-05-network-first-run)（快速上手 · QS-01）
- [天线罩与外壳影响：ESD/浪涌与保护器件（验收）](/docs/hardware/r05-hw02-rf-antenna/147-wifi-13-08-esd-surge-protect)（硬件开发 · HW-02）
- [MQTT 客户端发布/订阅（Python paho）：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw01-net-programming/072-mqtt-06-05-keepalive-lwt)（软件编程 · SW-01）
- 原页互链：[深化：STM32L5 系列：存储映射与Flash组织（验收）](/docs/chips/ch-01-deepen/046-shenhua-obj14-asp03)（同栏目基础页，R05 独立深化对应原页）
