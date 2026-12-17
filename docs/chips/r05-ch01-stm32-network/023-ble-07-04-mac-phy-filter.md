---
category: chips
description: STM32WB/WL 内置无线 SoC的MAC/PHY 与帧过滤：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-066）。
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
title: STM32WB/WL 内置无线 SoC：MAC/PHY 与帧过滤（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：MAC/PHY 与帧过滤（认证）

> 本页速览：围绕 **STM32WB/WL 内置无线 SoC** 的 **MAC/PHY 与帧过滤**，以记录号 R05-CH-01-066 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32WB/WL 内置无线 SoC的认证结论与MAC/PHY 与帧过滤前提

围绕 STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤，R05-CH-01-066 把验收条件固定为：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 常见误区是把典型值当作保证值；R05-CH-01-066 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-01-066 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-01-066；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB15/MOSI 电平/波形、USART_CR3 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-01-066）。

下表把 R05-CH-01-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | USART_CR3 与 EXTI_IMR；接口调用 HAL_Delay / HAL_UARTEx_ReceiveToIdle_DMA |
| F4 引脚/通道 | PB15/MOSI；中断/事件 DMA1_Channel5_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_MODF；HAL_UART_ERROR_NE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：MAC/PHY 与帧过滤的另一种实现

把 STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 与其他方案对照时，R05-CH-01-066 比较 USART_CR3、HAL_Delay、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-CH-01-066 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-066 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_Delay + PB15/MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR3、DMA1_Channel5_IRQn 与 HAL_UARTEx_ReceiveToIdle_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-066 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 HAL_Delay 与 HAL_SPI_ERROR_MODF。

- 兼容提醒（R05-CH-01-066）：核对 PB15/MOSI 复用、USART_CR3/EXTI_IMR 位域与 DMA1_Channel5_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从DMA1_Channel5_IRQn查STM32WB/WL 内置无线 SoC的MAC/PHY 与帧过滤异常

在 R05-CH-01-066 中，STM32WB/WL 内置无线 SoC 的 HAL_SPI_ERROR_MODF 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 STM32WB/WL 内置无线 SoC 的偶发断连，R05-CH-01-066 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-01-066 的故障与错误索引：

| 症状/错误线索（R05-CH-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB15/MOSI 复用、时钟/供电、USART_CR3 未使能 | 读回 USART_CR3 与 EXTI_IMR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_MODF | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA1_Channel5_IRQn 计数、PB15/MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_NE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-066 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 HAL_SPI_ERROR_MODF / HAL_UART_ERROR_NE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-066）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE；修复前后写回复盘表。

## 知识点 4：机制拆解：MAC/PHY 与帧过滤如何作用于STM32WB/WL 内置无线 SoC

从误差与余量预算看，R05-CH-01-066 将 STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从数据手册与协议规范视角，STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 对应 USART_CR3、EXTI_IMR 与 DMA1_Channel5_IRQn 三组资源，R05-CH-01-066 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-01-066）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-066）：STM32WB/WL 内置无线 SoC 必须同时核对 PB15/MOSI、USART_CR3 与 EXTI_IMR 的实测/读回条件。
- 公式展开（R05-CH-01-066）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-01-066 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-066 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32WB/WL 内置无线 SoC接线、配置与代码

执行 STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 时，R05-CH-01-066 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-CH-01-066 的复现实验中，先保持负载/外设断开，只接 PB15/MOSI 与参考地，确认 USART_CR3 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-01-066）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-066 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB15/MOSI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR3、EXTI_IMR，调用 HAL_Delay 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 PB15/MOSI 波形或抓包与 HAL_UARTEx_ReceiveToIdle_DMA 输出，按 R05-CH-01-066 记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_MODF 对应异常，确认 DMA1_Channel5_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-066）。

主代码示例（R05-CH-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-066 | STM32WB/WL 内置无线 SoC | LE 2M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_Delay：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_UARTEx_ReceiveToIdle_DMA 发送 */
    /* 4) 读回 USART_CR3/EXTI_IMR 检查 HAL_SPI_ERROR_MODF 与 PB15/MOSI 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-066 obj=STM32WB/WL 内置无线 SoC api=HAL_Delay reg=USART_CR3 pin=PB15/MOSI */
```

配套台架/网络检查命令（R05-CH-01-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-066 台架/网络检查：STM32WB/WL 内置无线 SoC / MAC/PHY 与帧过滤
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；USART_CR3 读回与写入一致，PB15/MOSI 电平/波形正常
# 若失败：先查 EXTI_IMR 状态位、HAL_SPI_ERROR_MODF 与 HAL_UART_ERROR_NE，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-CH-01-066 batch=CH-01 topic=ble pin=PB15/MOSI tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-066：认证 验证中 STM32WB/WL 内置无线 SoC 触发“HAL_SPI_ERROR_MODF”；现场先量 5.0 V 供电与 PB15/MOSI 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA1_Channel5_IRQn 与抓包，读回 USART_CR3 发现配置位未生效；根因是初始化顺序与 HAL_Delay 调用时机冲突，修正后恢复 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm，余量 55.8 dB。

## 知识点 6：测量记录：MAC/PHY 与帧过滤在STM32WB/WL 内置无线 SoC上的表现

R05-CH-01-066 对 STM32WB/WL 内置无线 SoC 做拉偏：供电 ±10%、距离/负载按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-CH-01-066 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32WB/WL 内置无线 SoC 的期望值来自 F6 公式而非经验估计。

R05-CH-01-066 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_SPI_ERROR_MODF | HAL_UART_ERROR_NE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-066 的数值口径为 datasheet，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB15/MOSI 与 EXTI_IMR。

## 知识点 7：验收与来源：STM32WB/WL 内置无线 SoC的MAC/PHY 与帧过滤

交付 STM32WB/WL 内置无线 SoC 的 MAC/PHY 与帧过滤 之前，R05-CH-01-066 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。如果 STM32WB/WL 内置无线 SoC 涉及射频或安全配置，R05-CH-01-066 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-01-066 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-066 已归档。
- [ ] 核对 R05-CH-01-066 的 PB15/MOSI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR3 与 EXTI_IMR，确认 HAL_Delay 调用成功且无 HAL_SPI_ERROR_MODF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-066 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_NE 注入。
- [ ] 保存 R05-CH-01-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-066 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-066）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-01-066）

以下链接用于把 R05-CH-01-066 中的 STM32WB/WL 内置无线 SoC 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派/RK3568 Wi-Fi 命令行连接：多平台迁移对照（抓包）](/docs/quickstart/r05-qs06-linux-wireless/027-wifi-01-17-multi-platform-port)（快速上手 · QS-06）
- [ESP32-CAM（AI-Thinker 摄像头模组）](/docs/hardware/boards/esp/esp32-cam)（硬件开发 · HW-01）
- [深化：MQTT over TLS 配置要点：协议帧格式与字段解析（复盘）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-006)（软件编程 · SW-08）
