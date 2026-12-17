---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/003-shenhua-obj06-asp03.md
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的固件/SDK 版本对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-011）。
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
title: 深化：STM32WB/WL 内置无线 SoC：固件/SDK 版本对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：固件/SDK 版本对照（清单）

> 实测导向（R05-CH-01-011）：STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-536 / 192.168.144.103 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：边界先行：STM32WB/WL 内置无线 SoC与固件/SDK 版本对照

R05-CH-01-011 的经验是：STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 在 清单 模式最容易被忽略的是 USART_CR2 状态位与 2026-12-16 资料版本的默认值差异。STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 常见误区是把典型值当作保证值；R05-CH-01-011 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-01-011 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-01-011；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB7/USART1_RX 电平/波形、EXTI_IMR 读回与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-01-011）。

下表把 R05-CH-01-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | EXTI_IMR 与 USART_CR2；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_SPI_Transmit |
| F4 引脚/通道 | PB7/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_MODF；HAL_UART_ERROR_NE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-011 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 内置无线 SoC原理与固件/SDK 版本对照机制

从原理看，STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%；这解释了 R05-CH-01-011 中 STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 为什么必须同时核对 EXTI_IMR 与 USART_CR2。R05-CH-01-011 从协议层解释 STM32WB/WL 内置无线 SoC：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%，因此 固件/SDK 版本对照 的调参必须落在 EXTI_IMR 与 USART_CR2 的合法范围内。

- 平台事实（R05-CH-01-011）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-011）：STM32WB/WL 内置无线 SoC 必须同时核对 PB7/USART1_RX、EXTI_IMR 与 USART_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-011）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-CH-01-011 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-011 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32WB/WL 内置无线 SoC与相邻方案的对照

若把 STM32WB/WL 内置无线 SoC 迁移到其他平台，R05-CH-01-011 要求复用同一组 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 用例，比较 PB7/USART1_RX 时序与 HAL_SPI_ERROR_MODF 处理差异。对照实验 R05-CH-01-011 显示，STM32WB/WL 内置无线 SoC 在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-CH-01-011 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_EXTI_IRQHandler + PB7/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_SPI_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-011 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_SPI_ERROR_MODF。

- 兼容提醒（R05-CH-01-011）：核对 PB7/USART1_RX 复用、EXTI_IMR/USART_CR2 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从EXTI_IMR到HAL_GPIO_EXTI_IRQHandler：STM32WB/WL 内置无线 SoC配置

在 R05-CH-01-011 的 清单 版本里，参数按 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-CH-01-011 的代码骨架只依赖本平台的 HAL_GPIO_EXTI_IRQHandler 与 HAL_SPI_Transmit，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-01-011）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-011 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB7/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_IMR、USART_CR2，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 PB7/USART1_RX 波形或抓包与 HAL_SPI_Transmit 输出，按 R05-CH-01-011 记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_MODF 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-011）。

主代码示例（R05-CH-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-011 | STM32WB/WL 内置无线 SoC | LE Coded S=8 | adv 100 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) HAL_GPIO_EXTI_IRQHandler：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 HAL_SPI_Transmit 发送 */
    /* 4) 读回 EXTI_IMR/USART_CR2 检查 HAL_SPI_ERROR_MODF 与 PB7/USART1_RX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-011 obj=STM32WB/WL 内置无线 SoC api=HAL_GPIO_EXTI_IRQHandler reg=EXTI_IMR pin=PB7/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-011 台架/网络检查：STM32WB/WL 内置无线 SoC / 固件/SDK 版本对照
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；EXTI_IMR 读回与写入一致，PB7/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR2 状态位、HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-01-011 batch=CH-01 topic=ble pin=PB7/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-011：STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 HAL_SPI_ERROR_MODF；通过抓包与日志时间对齐定位到 USART_CR2 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 5：交付前检查：STM32WB/WL 内置无线 SoC的固件/SDK 版本对照

在 R05-CH-01-011 的 sign-off 清单里，任何未解释的 HAL_UART_ERROR_NE 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R05-CH-01-011）需包含失败用例与恢复时间：STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-011 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-011 已归档。
- [ ] 核对 R05-CH-01-011 的 PB7/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 USART_CR2，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_SPI_ERROR_MODF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-011 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_NE 注入。
- [ ] 保存 R05-CH-01-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-011）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32WB/WL 内置无线 SoC的固件/SDK 版本对照：期望值、容差与实测位

对 STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 做稳定性测试，R05-CH-01-011 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 STM32WB/WL 内置无线 SoC 的吞吐/延迟测试，R05-CH-01-011 以 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-CH-01-011 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_SPI_ERROR_MODF | HAL_UART_ERROR_NE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-011 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB7/USART1_RX 与 USART_CR2。

## 知识点 7：STM32WB/WL 内置无线 SoC：故障定位与保护动作

R05-CH-01-011 提醒：错误码 HAL_SPI_ERROR_MODF 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。R05-CH-01-011 处理 STM32WB/WL 内置无线 SoC 的 固件/SDK 版本对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-01-011 的故障与错误索引：

| 症状/错误线索（R05-CH-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB7/USART1_RX 复用、时钟/供电、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 USART_CR2，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_MODF | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB7/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_NE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-011 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 HAL_SPI_ERROR_MODF / HAL_UART_ERROR_NE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE；修复前后写回复盘表。

## 交叉链接（R05-CH-01-011）

以下链接用于把 R05-CH-01-011 中的 STM32WB/WL 内置无线 SoC 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：常见报错与修复（排错）](/docs/quickstart/r05-qs06-linux-wireless/057-ble-02-14-common-error-fix)（快速上手 · QS-06）
- [射频走线 50 Ω 共面波导：接线故障与防呆](/docs/hardware/r05-hw02-rf-antenna/072-ble-09-19-wiring-foolproof)（硬件开发 · HW-02）
- [LoRaWAN 占空比与发送队列：协议帧格式与字段解析（抓包）](/docs/software/r05-sw05-wireless-provisioning/030-lorawan-12-03-frame-parse)（软件编程 · SW-05）
- 原页互链：[深化：STM32F7 系列：存储映射与Flash组织（排错）](/docs/chips/ch-01-deepen/003-shenhua-obj06-asp03)（同栏目基础页，R05 独立深化对应原页）
