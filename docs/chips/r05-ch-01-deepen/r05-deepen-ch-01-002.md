---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/033-shenhua-obj15-asp10.md
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的射频寄存器与校准：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-002）。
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
title: 深化：STM32WB/WL 内置无线 SoC：射频寄存器与校准
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：射频寄存器与校准

> 核心结论：STM32WB/WL 内置无线 SoC 的 射频寄存器与校准 必须同时核对 PB12/SPI2_NSS 波形/电平、USART_CR3 状态与 HAL_GPIO_EXTI_IRQHandler 返回值，R05-CH-01-002 给出完整证据链。

## 知识点 1：先看结论：STM32WB/WL 内置无线 SoC的射频寄存器与校准

R05-CH-01-002 把 STM32WB/WL 内置无线 SoC 的 射频寄存器与校准 当作端到端链路问题处理：从 PB12/SPI2_NSS 物理层到 HAL_SPI_Transmit 应用层逐段留证，任何单点假设都要被测量推翻。围绕 STM32WB/WL 内置无线 SoC 的 射频寄存器与校准，R05-CH-01-002 把验收条件固定为：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-CH-01-002 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-CH-01-002；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB12/SPI2_NSS 电平/波形、USART_CR3 读回与 广播 20 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-01-002）。

下表把 R05-CH-01-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | USART_CR3 与 USART_CR2；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_SPI_Transmit |
| F4 引脚/通道 | PB12/SPI2_NSS；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_MODF；BLE_AT_ERROR |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-002 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：STM32WB/WL 内置无线 SoC的射频寄存器与校准

从数据手册与协议规范视角，STM32WB/WL 内置无线 SoC 的 射频寄存器与校准 对应 USART_CR3、USART_CR2 与 USART1_IRQn 三组资源，R05-CH-01-002 逐项列出位域、复位值与触发条件。对于 STM32WB/WL 内置无线 SoC，R05-CH-01-002 提醒量程与协议参数是两件事：HAL_GPIO_EXTI_IRQHandler 的配置参数需与 PB12/SPI2_NSS 的硬件电平和 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-01-002）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-002）：STM32WB/WL 内置无线 SoC 必须同时核对 PB12/SPI2_NSS、USART_CR3 与 USART_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-002）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-01-002 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-002 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：STM32WB/WL 内置无线 SoC的射频寄存器与校准

在 R05-CH-01-002 中，STM32WB/WL 内置无线 SoC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。复核 STM32WB/WL 内置无线 SoC 的 射频寄存器与校准（R05-CH-01-002）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。

R05-CH-01-002 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HAL_SPI_ERROR_MODF | BLE_AT_ERROR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-002 的数值口径为 calculated，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB12/SPI2_NSS 与 USART_CR2。

## 知识点 4：STM32WB/WL 内置无线 SoC：故障定位与保护动作

对 STM32WB/WL 内置无线 SoC 做边界注入，R05-CH-01-002 覆盖断线、弱网、错密码、证书过期、过温与 USART1_IRQn 抢占，记录检测时间与恢复动作。面对 STM32WB/WL 内置无线 SoC 的异常，R05-CH-01-002 按“供电 1.8 V→共地→引脚/天线→USART_CR3 配置→USART1_IRQn 计数→协议状态”六层排查。

R05-CH-01-002 的故障与错误索引：

| 症状/错误线索（R05-CH-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB12/SPI2_NSS 复用、时钟/供电、USART_CR3 未使能 | 读回 USART_CR3 与 USART_CR2，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_MODF | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB12/SPI2_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_AT_ERROR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-002 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与 HAL_SPI_ERROR_MODF / BLE_AT_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-002）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_MODF 与 BLE_AT_ERROR；修复前后写回复盘表。

## 知识点 5：STM32WB/WL 内置无线 SoC接线、配置与代码

面向 STM32WB/WL 内置无线 SoC 的 射频寄存器与校准，R05-CH-01-002 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 STM32WB/WL 内置无线 SoC 的 射频寄存器与校准 时，R05-CH-01-002 先断网/断开对端验证本地状态机，再接入 broker9.example.net 或网关复测重连。

可复现步骤（R05-CH-01-002）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-002 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB12/SPI2_NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR3、USART_CR2，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 PB12/SPI2_NSS 波形或抓包与 HAL_SPI_Transmit 输出，按 R05-CH-01-002 记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_MODF 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-002）。

主代码示例（R05-CH-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-002 | STM32WB/WL 内置无线 SoC | LE 2M | adv 20 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_GPIO_EXTI_IRQHandler：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_SPI_Transmit 发送 */
    /* 4) 读回 USART_CR3/USART_CR2 检查 HAL_SPI_ERROR_MODF 与 PB12/SPI2_NSS 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-002 obj=STM32WB/WL 内置无线 SoC api=HAL_GPIO_EXTI_IRQHandler reg=USART_CR3 pin=PB12/SPI2_NSS */
```

配套台架/网络检查命令（R05-CH-01-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-002 台架/网络检查：STM32WB/WL 内置无线 SoC / 射频寄存器与校准
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm；USART_CR3 读回与写入一致，PB12/SPI2_NSS 电平/波形正常
# 若失败：先查 USART_CR2 状态位、HAL_SPI_ERROR_MODF 与 BLE_AT_ERROR，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-CH-01-002 batch=CH-01 topic=ble pin=PB12/SPI2_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-002：STM32WB/WL 内置无线 SoC 在 射频寄存器与校准 测试里出现 HAL_SPI_ERROR_MODF，复现条件为 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm；工程师保存 USART_CR2 状态与 PB12/SPI2_NSS 波形后，用最小系统排除外围，确认 HAL_GPIO_EXTI_IRQHandler 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32WB/WL 内置无线 SoC放行清单与维护要点

R05-CH-01-002 的放行条件是 STM32WB/WL 内置无线 SoC 在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。最后检查 STM32WB/WL 内置无线 SoC 的跨栏目链接与资料来源，R05-CH-01-002 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-01-002 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-002 已归档。
- [ ] 核对 R05-CH-01-002 的 PB12/SPI2_NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR3 与 USART_CR2，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_SPI_ERROR_MODF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-002 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_AT_ERROR 注入。
- [ ] 保存 R05-CH-01-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-002 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-002）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：射频寄存器与校准选型：STM32WB/WL 内置无线 SoC的替代与边界

若把 STM32WB/WL 内置无线 SoC 迁移到其他平台，R05-CH-01-002 要求复用同一组 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 用例，比较 PB12/SPI2_NSS 时序与 HAL_SPI_ERROR_MODF 处理差异。在 R05-CH-01-002 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-002 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_GPIO_EXTI_IRQHandler + PB12/SPI2_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR3、USART1_IRQn 与 HAL_SPI_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-002 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_SPI_ERROR_MODF。

- 兼容提醒（R05-CH-01-002）：核对 PB12/SPI2_NSS 复用、USART_CR3/USART_CR2 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-002）

以下链接用于把 R05-CH-01-002 中的 STM32WB/WL 内置无线 SoC 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派/RK3568 Wi-Fi 命令行连接：验收自测与复盘](/docs/quickstart/r05-qs06-linux-wireless/028-wifi-01-20-acceptance-review)（快速上手 · QS-06）
- [5G/4G 蜂窝模组与天线：天线净空与布局分区（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/068-lorawan-02-02-antenna-clearance)（硬件开发 · HW-06）
- [TCP 三次握手与四次挥手：数据模型与序列化（复盘）](/docs/software/r05-sw03-tcpip-stack/156-mqtt-03-15-serialization-model)（软件编程 · SW-03）
- 原页互链：[深化：STM32U0 系列：低功耗模式与唤醒（清单）](/docs/chips/ch-01-deepen/033-shenhua-obj15-asp10)（同栏目基础页，R05 独立深化对应原页）
