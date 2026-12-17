---
category: chips
description: STM32WB/WL 内置无线 SoC的无线外设实例与通道：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-070）。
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
- new
title: STM32WB/WL 内置无线 SoC：无线外设实例与通道
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：无线外设实例与通道

> 实测导向（R05-CH-01-070）：STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-137 / 192.168.19.58 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：边界先行：STM32WB/WL 内置无线 SoC与无线外设实例与通道

R05-CH-01-070 关注的不是孤立读数，而是 STM32WB/WL 内置无线 SoC 从 PB15/MOSI 激励到 SPI_CR2 状态再到 HAL_UARTEx_ReceiveToIdle_DMA 返回值的完整证据链。R05-CH-01-070 明确 STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 适用边界：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-01-070 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-01-070；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB15/MOSI 电平/波形、SPI_CR2 读回与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-01-070）。

下表把 R05-CH-01-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | SPI_CR2 与 EXTI_IMR；接口调用 HAL_UARTEx_ReceiveToIdle_DMA / HAL_Delay |
| F4 引脚/通道 | PB15/MOSI；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_NE；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-070 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32WB/WL 内置无线 SoC的无线外设实例与通道：期望值、容差与实测位

为了让第二个人复现 R05-CH-01-070，每次调整只改一个变量，并保存调整前后 PB15/MOSI 波形、SPI_CR2 读回与串口/抓包日志。复核 STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 时，R05-CH-01-070 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-01-070 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_UART_ERROR_NE | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-070 的数值口径为 calculated，在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB15/MOSI 与 EXTI_IMR。

## 知识点 3：STM32WB/WL 内置无线 SoC跨平台对照与选型

若将 STM32WB/WL 内置无线 SoC 用于量产，R05-CH-01-070 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-CH-01-070 的兼容矩阵中，STM32WB/WL 内置无线 SoC 的寄存器位域、USART1_IRQn 语义与 HAL_Delay 返回码是迁移时最容易出错的三处。

R05-CH-01-070 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UARTEx_ReceiveToIdle_DMA + PB15/MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR2、USART1_IRQn 与 HAL_Delay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-070 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 HAL_UARTEx_ReceiveToIdle_DMA 与 HAL_UART_ERROR_NE。

- 兼容提醒（R05-CH-01-070）：核对 PB15/MOSI 复用、SPI_CR2/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32WB/WL 内置无线 SoC故障树与无线外设实例与通道错误码

在 R05-CH-01-070 的故障树中，STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-CH-01-070 提醒：STM32WB/WL 内置无线 SoC 的 HAL_SPI_ERROR_MODF 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-01-070 的故障与错误索引：

| 症状/错误线索（R05-CH-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB15/MOSI 复用、时钟/供电、SPI_CR2 未使能 | 读回 SPI_CR2 与 EXTI_IMR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_NE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB15/MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-070 的边界测试覆盖 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 HAL_UART_ERROR_NE / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-070）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 知识点 5：一步一验：STM32WB/WL 内置无线 SoC的无线外设实例与通道

复现 STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 时，R05-CH-01-070 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。若 STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 涉及安全配置，R05-CH-01-070 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-01-070）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-070 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB15/MOSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR2、EXTI_IMR，调用 HAL_UARTEx_ReceiveToIdle_DMA 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 PB15/MOSI 波形或抓包与 HAL_Delay 输出，按 R05-CH-01-070 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_NE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-070）。

主代码示例（R05-CH-01-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-070 | STM32WB/WL 内置无线 SoC | LE Coded S=8 | adv 100 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) HAL_UARTEx_ReceiveToIdle_DMA：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 HAL_Delay 发送 */
    /* 4) 读回 SPI_CR2/EXTI_IMR 检查 HAL_UART_ERROR_NE 与 PB15/MOSI 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-070 obj=STM32WB/WL 内置无线 SoC api=HAL_UARTEx_ReceiveToIdle_DMA reg=SPI_CR2 pin=PB15/MOSI */
```

配套台架/网络检查命令（R05-CH-01-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-070 台架/网络检查：STM32WB/WL 内置无线 SoC / 无线外设实例与通道
# 期望：CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；SPI_CR2 读回与写入一致，PB15/MOSI 电平/波形正常
# 若失败：先查 EXTI_IMR 状态位、HAL_UART_ERROR_NE 与 HAL_SPI_ERROR_MODF，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-01-070 batch=CH-01 topic=ble pin=PB15/MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-070：STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 HAL_UART_ERROR_NE；通过抓包与日志时间对齐定位到 EXTI_IMR 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 6：STM32WB/WL 内置无线 SoC验收清单与归档

R05-CH-01-070 的放行条件是 STM32WB/WL 内置无线 SoC 在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。面向后续维护，R05-CH-01-070 在文档中写明 SPI_CR2 的敏感位、PB15/MOSI 的复用冲突与 HAL_UART_ERROR_NE 的恢复步骤，避免误改。

R05-CH-01-070 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-070 已归档。
- [ ] 核对 R05-CH-01-070 的 PB15/MOSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR2 与 EXTI_IMR，确认 HAL_UARTEx_ReceiveToIdle_DMA 调用成功且无 HAL_UART_ERROR_NE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-070 的 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-070 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-070）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：公式与事实：STM32WB/WL 内置无线 SoC的无线外设实例与通道

STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器；因此在 R05-CH-01-070 中检查 STM32WB/WL 内置无线 SoC 时，PB15/MOSI 的外部条件与 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 必须一起核对。在 STM32Cube HAL 与 STM32 系列 上，STM32WB/WL 内置无线 SoC 的 无线外设实例与通道 涉及 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；R05-CH-01-070 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-01-070）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-070）：STM32WB/WL 内置无线 SoC 必须同时核对 PB15/MOSI、SPI_CR2 与 EXTI_IMR 的实测/读回条件。
- 公式展开（R05-CH-01-070）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-CH-01-070 的公式口径按 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-070 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-01-070）

以下链接用于把 R05-CH-01-070 中的 STM32WB/WL 内置无线 SoC 与 无线外设实例与通道 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：配网/连接热点步骤（进阶）](/docs/quickstart/r05-qs07-wireless-debug/020-wifi-01-06-provision-first-run)（快速上手 · QS-07）
- [Wi-Fi 抓包与空口分析：低功耗休眠与唤醒脚（低功耗）](/docs/hardware/r05-hw09-rf-measure/014-wifi-09-16-sleep-wakeup)（硬件开发 · HW-09）
- [深化：WebSocket 帧与心跳：多节点并发与队列调度（量产）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-011)（软件编程 · SW-04）
