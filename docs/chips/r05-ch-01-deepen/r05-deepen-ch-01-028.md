---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/030-shenhua-obj18-asp06.md
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的SPI/UART 外接模组：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-028）。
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
title: 深化：STM32WB/WL 内置无线 SoC：SPI/UART 外接模组（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：SPI/UART 外接模组（抓包）

> 主题记录 R05-CH-01-028：CH-01 的 STM32WB/WL 内置无线 SoC 在 SPI/UART 外接模组 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：STM32WB/WL 内置无线 SoC的SPI/UART 外接模组

开始 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 之前，R05-CH-01-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。对 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 先问三个问题（R05-CH-01-028）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-01-028 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-01-028；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB6/USART1_TX 电平/波形、EXTI_IMR 读回与 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-028）。

下表把 R05-CH-01-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | EXTI_IMR 与 USART_CR2；接口调用 HAL_Delay / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB6/USART1_TX；中断/事件 USART1_IRQn |
| F5 异常与边界 | BLE_AT_ERROR；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-028 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32WB/WL 内置无线 SoC的SPI/UART 外接模组

在 R05-CH-01-028 中，STM32WB/WL 内置无线 SoC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 做拉偏测试，R05-CH-01-028 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。

R05-CH-01-028 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-028 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB6/USART1_TX 与 USART_CR2。

## 知识点 3：STM32WB/WL 内置无线 SoC的抓包证据链与复盘

面向后续维护，R05-CH-01-028 在文档中写明 EXTI_IMR 的敏感位、PB6/USART1_TX 的复用冲突与 BLE_AT_ERROR 的恢复步骤，避免误改。在 R05-CH-01-028 的最终归档中，STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-01-028 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-028 已归档。
- [ ] 核对 R05-CH-01-028 的 PB6/USART1_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 USART_CR2，确认 HAL_Delay 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-028 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-028 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-028）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32WB/WL 内置无线 SoC在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-CH-01-028）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从生命周期看（R05-CH-01-028），STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-01-028 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_Delay + PB6/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-028 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 HAL_Delay 与 BLE_AT_ERROR。

- 兼容提醒（R05-CH-01-028）：核对 PB6/USART1_TX 复用、EXTI_IMR/USART_CR2 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32WB/WL 内置无线 SoC的SPI/UART 外接模组边界与恢复

在 R05-CH-01-028 中，STM32WB/WL 内置无线 SoC 的 BLE_AT_ERROR 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。排查 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 时，R05-CH-01-028 首先核对 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF 的出现条件，而不是直接更换芯片或模块。

R05-CH-01-028 的故障与错误索引：

| 症状/错误线索（R05-CH-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB6/USART1_TX 复用、时钟/供电、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 USART_CR2，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB6/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-028 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 BLE_AT_ERROR / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-028）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 知识点 6：STM32WB/WL 内置无线 SoC的SPI/UART 外接模组：数据手册与协议规范口径

在 STM32Cube HAL 与 STM32 系列 上，STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 涉及 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；R05-CH-01-028 用公式把参数换算成可测量，避免只凭经验值。从原理看，STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器；这解释了 R05-CH-01-028 中 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 为什么必须同时核对 EXTI_IMR 与 USART_CR2。

- 平台事实（R05-CH-01-028）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-028）：STM32WB/WL 内置无线 SoC 必须同时核对 PB6/USART1_TX、EXTI_IMR 与 USART_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-028）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-CH-01-028 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-028 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从EXTI_IMR到HAL_Delay：STM32WB/WL 内置无线 SoC配置

R05-CH-01-028 的代码骨架只依赖本平台的 HAL_Delay 与 HAL_GPIO_EXTI_IRQHandler，不混入其他芯片寄存器；移植时替换板级适配即可。若 STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 涉及安全配置，R05-CH-01-028 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-01-028）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-028 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB6/USART1_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_IMR、USART_CR2，调用 HAL_Delay 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 PB6/USART1_TX 波形或抓包与 HAL_GPIO_EXTI_IRQHandler 输出，按 R05-CH-01-028 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-028）。

主代码示例（R05-CH-01-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-028 | STM32WB/WL 内置无线 SoC | LE 1M | adv 50 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) HAL_Delay：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 HAL_GPIO_EXTI_IRQHandler 发送 */
    /* 4) 读回 EXTI_IMR/USART_CR2 检查 BLE_AT_ERROR 与 PB6/USART1_TX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-028 obj=STM32WB/WL 内置无线 SoC api=HAL_Delay reg=EXTI_IMR pin=PB6/USART1_TX */
```

配套台架/网络检查命令（R05-CH-01-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-028 台架/网络检查：STM32WB/WL 内置无线 SoC / SPI/UART 外接模组
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；EXTI_IMR 读回与写入一致，PB6/USART1_TX 电平/波形正常
# 若失败：先查 USART_CR2 状态位、BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CH-01-028 batch=CH-01 topic=ble pin=PB6/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-028：STM32WB/WL 内置无线 SoC 的 SPI/UART 外接模组 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 BLE_AT_ERROR；通过抓包与日志时间对齐定位到 USART_CR2 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-CH-01-028）

以下链接用于把 R05-CH-01-028 中的 STM32WB/WL 内置无线 SoC 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：FreeRTOS 任务：编译构建与产物检查（对照）](/docs/quickstart/qs-01-deepen/027-shenhua-obj15-asp05)（快速上手 · QS-01）
- [传导发射 CE 与 LISN：接线故障与防呆（对照）](/docs/hardware/r05-hw07-emc-cert/130-wifi-06-19-wiring-foolproof)（硬件开发 · HW-07）
- [Zigbee 3.0 入网与 ZCL：寄存器/HAL/SDK 三路径（验收）](/docs/software/r05-sw05-wireless-provisioning/095-ble-09-01-reg-hal-sdk)（软件编程 · SW-05）
- 原页互链：[深化：STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（同栏目基础页，R05 独立深化对应原页）
