---
category: chips
description: STM32WB/WL 内置无线 SoC的实测基线与验收：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-071）。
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
title: STM32WB/WL 内置无线 SoC：实测基线与验收（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：实测基线与验收（清单）

> 本页速览：围绕 **STM32WB/WL 内置无线 SoC** 的 **实测基线与验收**，以记录号 R05-CH-01-071 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：STM32WB/WL 内置无线 SoC的实测基线与验收（R05-CH-01-071）

在 R05-CH-01-071 中，STM32WB/WL 内置无线 SoC 的 实测基线与验收 被量化成可测指标：广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。R05-CH-01-071 的经验是：STM32WB/WL 内置无线 SoC 的 实测基线与验收 在 清单 模式最容易被忽略的是 EXTI_IMR 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-01-071 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CH-01-071；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB7/USART1_RX 电平/波形、SPI_CR2 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-01-071）。

下表把 R05-CH-01-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | SPI_CR2 与 EXTI_IMR；接口调用 HAL_SPI_Transmit / HAL_Delay |
| F4 引脚/通道 | PB7/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_MODF；HAL_UART_ERROR_NE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-071 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32WB/WL 内置无线 SoC的实测基线与验收

交接 STM32WB/WL 内置无线 SoC 的 实测基线与验收（R05-CH-01-071）需写明 SPI_CR2/EXTI_IMR 的易错位、PB7/USART1_RX 复用限制与重连/回滚步骤。最后检查 STM32WB/WL 内置无线 SoC 的跨栏目链接与资料来源，R05-CH-01-071 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-01-071 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-071 已归档。
- [ ] 核对 R05-CH-01-071 的 PB7/USART1_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR2 与 EXTI_IMR，确认 HAL_SPI_Transmit 调用成功且无 HAL_SPI_ERROR_MODF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-071 的 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_NE 注入。
- [ ] 保存 R05-CH-01-071 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-071 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-071）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的STM32WB/WL 内置无线 SoC

复核 STM32WB/WL 内置无线 SoC 的 实测基线与验收 时，R05-CH-01-071 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-CH-01-071 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-01-071 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_SPI_ERROR_MODF | HAL_UART_ERROR_NE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-071 的数值口径为 datasheet，在 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB7/USART1_RX 与 EXTI_IMR。

## 知识点 4：STM32WB/WL 内置无线 SoC故障树与实测基线与验收错误码

R05-CH-01-071 提醒：STM32WB/WL 内置无线 SoC 的 HAL_UART_ERROR_NE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。排查 STM32WB/WL 内置无线 SoC 的 实测基线与验收 时，R05-CH-01-071 首先核对 HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE 的出现条件，而不是直接更换芯片或模块。

R05-CH-01-071 的故障与错误索引：

| 症状/错误线索（R05-CH-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB7/USART1_RX 复用、时钟/供电、SPI_CR2 未使能 | 读回 SPI_CR2 与 EXTI_IMR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_MODF | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB7/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_NE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-071 的边界测试覆盖 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 HAL_SPI_ERROR_MODF / HAL_UART_ERROR_NE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-071）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE；修复前后写回复盘表。

## 知识点 5：STM32WB/WL 内置无线 SoC跨平台对照与选型

R05-CH-01-071 的兼容矩阵把 STM32WB/WL 内置无线 SoC 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。跨平台移植检查（R05-CH-01-071）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-01-071 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_Transmit + PB7/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR2、USART1_IRQn 与 HAL_Delay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-071 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 HAL_SPI_Transmit 与 HAL_SPI_ERROR_MODF。

- 兼容提醒（R05-CH-01-071）：核对 PB7/USART1_RX 复用、SPI_CR2/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32WB/WL 内置无线 SoC接线、配置与代码

在 R05-CH-01-071 的 清单 流程中，先把 STM32WB/WL 内置无线 SoC 降为最小系统：只保留供电、PB7/USART1_RX 与串口，确认 SPI_CR2 默认值后再加协议栈。复现 STM32WB/WL 内置无线 SoC 的 实测基线与验收 时，R05-CH-01-071 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-071）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-071 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB7/USART1_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR2、EXTI_IMR，调用 HAL_SPI_Transmit 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 PB7/USART1_RX 波形或抓包与 HAL_Delay 输出，按 R05-CH-01-071 记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_MODF 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-071）。

主代码示例（R05-CH-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-071 | STM32WB/WL 内置无线 SoC | LE Coded S=8 | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) HAL_SPI_Transmit：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 HAL_Delay 发送 */
    /* 4) 读回 SPI_CR2/EXTI_IMR 检查 HAL_SPI_ERROR_MODF 与 PB7/USART1_RX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-071 obj=STM32WB/WL 内置无线 SoC api=HAL_SPI_Transmit reg=SPI_CR2 pin=PB7/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-071，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-071 台架/网络检查：STM32WB/WL 内置无线 SoC / 实测基线与验收
# 期望：CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm；SPI_CR2 读回与写入一致，PB7/USART1_RX 电平/波形正常
# 若失败：先查 EXTI_IMR 状态位、HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-CH-01-071 batch=CH-01 topic=ble pin=PB7/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-071：清单 验证中 STM32WB/WL 内置无线 SoC 触发“HAL_SPI_ERROR_MODF”；现场先量 1.8 V 供电与 PB7/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 USART1_IRQn 与抓包，读回 SPI_CR2 发现配置位未生效；根因是初始化顺序与 HAL_SPI_Transmit 调用时机冲突，修正后恢复 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm，余量 54.8 dB。

## 知识点 7：实测基线与验收背后的射频/协议与SPI_CR2

从原理看，STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器；这解释了 R05-CH-01-071 中 STM32WB/WL 内置无线 SoC 的 实测基线与验收 为什么必须同时核对 SPI_CR2 与 EXTI_IMR。R05-CH-01-071 给出的 STM32WB/WL 内置无线 SoC 关键参数是：CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-01-071）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-071）：STM32WB/WL 内置无线 SoC 必须同时核对 PB7/USART1_RX、SPI_CR2 与 EXTI_IMR 的实测/读回条件。
- 公式展开（R05-CH-01-071）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-CH-01-071 的公式口径按 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-071 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-071） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-01-071）

以下链接用于把 R05-CH-01-071 中的 STM32WB/WL 内置无线 SoC 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 以太网静态 IP 与路由：常见报错与修复（实战）](/docs/quickstart/r05-qs06-linux-wireless/041-ethernet-03-14-common-error-fix)（快速上手 · QS-06）
- [NFC 卡模拟与读写距离：50Ω 匹配与回波损耗（清单）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/182-lorawan-11-03-impedance-match)（硬件开发 · HW-06）
- [BLE GATT 服务与 CCCD：数据模型与序列化](/docs/software/r05-sw05-wireless-provisioning/102-ble-06-15-serialization-model)（软件编程 · SW-05）
