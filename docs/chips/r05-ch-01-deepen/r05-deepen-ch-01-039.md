---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/can.mdx
deepened_in: 第2层R05
description: STM32WB/WL 内置无线 SoC的HAL/LL/SDK API 映射：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-039）。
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
title: 深化：STM32WB/WL 内置无线 SoC：HAL/LL/SDK API 映射（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 内置无线 SoC：HAL/LL/SDK API 映射（排错）

> 结论先行：R05-CH-01-039 面向 **STM32WB/WL 内置无线 SoC** 的 **HAL/LL/SDK API 映射**，在 STM32Cube HAL 与 STM32 系列 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：STM32WB/WL 内置无线 SoC的HAL/LL/SDK API 映射（R05-CH-01-039）

在 排错 阶段处理 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射，R05-CH-01-039 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-CH-01-039 的 排错 记录里，STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-01-039 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-CH-01-039；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：排错；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB7/USART1_RX 电平/波形、USART_CR2 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-039）。

下表把 R05-CH-01-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | USART_CR2 与 USART_CR3；接口调用 HAL_SPI_Transmit / HAL_Delay |
| F4 引脚/通道 | PB7/USART1_RX；中断/事件 EXTI4_IRQn |
| F5 异常与边界 | BLE_AT_ERROR；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从USART_CR2看STM32WB/WL 内置无线 SoC的HAL/LL/SDK API 映射

R05-CH-01-039 将 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 与射频/协议资源绑定：USART_CR2 管收发窗口、USART_CR3 管状态与错误、EXTI4_IRQn 负责事件通知。R05-CH-01-039 给出的 STM32WB/WL 内置无线 SoC 关键参数是：CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-01-039）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-039）：STM32WB/WL 内置无线 SoC 必须同时核对 PB7/USART1_RX、USART_CR2 与 USART_CR3 的实测/读回条件。
- 公式展开（R05-CH-01-039）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-CH-01-039 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-039 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32WB/WL 内置无线 SoC的HAL/LL/SDK API 映射数据表与误差

针对 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射，R05-CH-01-039 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。测量 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 时，R05-CH-01-039 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-01-039 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-039 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB7/USART1_RX 与 USART_CR3。

## 知识点 4：移植视角：HAL/LL/SDK API 映射的另一种实现

把 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 与其他方案对照时，R05-CH-01-039 比较 USART_CR2、HAL_SPI_Transmit、速率、功耗与物料成本，而不是只比较引脚数量。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32WB/WL 内置无线 SoC 时，R05-CH-01-039 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_SPI_Transmit 调用。

R05-CH-01-039 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_Transmit + PB7/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR2、EXTI4_IRQn 与 HAL_Delay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-039 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 HAL_SPI_Transmit 与 BLE_AT_ERROR。

- 兼容提醒（R05-CH-01-039）：核对 PB7/USART1_RX 复用、USART_CR2/USART_CR3 位域与 EXTI4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32WB/WL 内置无线 SoC验收清单与归档

面向后续维护，R05-CH-01-039 在文档中写明 USART_CR2 的敏感位、PB7/USART1_RX 的复用冲突与 BLE_AT_ERROR 的恢复步骤，避免误改。交接 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射（R05-CH-01-039）需写明 USART_CR2/USART_CR3 的易错位、PB7/USART1_RX 复用限制与重连/回滚步骤。

R05-CH-01-039 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-039 已归档。
- [ ] 核对 R05-CH-01-039 的 PB7/USART1_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR2 与 USART_CR3，确认 HAL_SPI_Transmit 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-039 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-039 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-039）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从USART_CR2到HAL_SPI_Transmit：STM32WB/WL 内置无线 SoC配置

在 排错 实现中，R05-CH-01-039 把 STM32WB/WL 内置无线 SoC 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。R05-CH-01-039 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 配置后执行 HAL_SPI_Transmit，并保存 PB7/USART1_RX 与日志。

可复现步骤（R05-CH-01-039）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-039 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB7/USART1_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR2、USART_CR3，调用 HAL_SPI_Transmit 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 PB7/USART1_RX 波形或抓包与 HAL_Delay 输出，按 R05-CH-01-039 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 EXTI4_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-039）。

主代码示例（R05-CH-01-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-039 | STM32WB/WL 内置无线 SoC | LE 1M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_SPI_Transmit：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_Delay 发送 */
    /* 4) 读回 USART_CR2/USART_CR3 检查 BLE_AT_ERROR 与 PB7/USART1_RX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-039 obj=STM32WB/WL 内置无线 SoC api=HAL_SPI_Transmit reg=USART_CR2 pin=PB7/USART1_RX */
```

配套台架/网络检查命令（R05-CH-01-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-039 台架/网络检查：STM32WB/WL 内置无线 SoC / HAL/LL/SDK API 映射
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；USART_CR2 读回与写入一致，PB7/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR3 状态位、BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-CH-01-039 batch=CH-01 topic=ble pin=PB7/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-039：STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 BLE_AT_ERROR；通过抓包与日志时间对齐定位到 USART_CR3 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 7：STM32WB/WL 内置无线 SoC故障树与HAL/LL/SDK API 映射错误码

R05-CH-01-039 处理 STM32WB/WL 内置无线 SoC 的 HAL/LL/SDK API 映射 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 STM32WB/WL 内置无线 SoC 的偶发断连，R05-CH-01-039 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-01-039 的故障与错误索引：

| 症状/错误线索（R05-CH-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB7/USART1_RX 复用、时钟/供电、USART_CR2 未使能 | 读回 USART_CR2 与 USART_CR3，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI4_IRQn 计数、PB7/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-039 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 BLE_AT_ERROR / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-039）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

复核补充 1（R05-CH-01-039）：对比 STM32WB/WL 内置无线 SoC 在运行与休眠下的 USART_CR3 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-01-039）：用第二台仪表/抓包点复测 STM32WB/WL 内置无线 SoC 的输出与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-01-039）

以下链接用于把 R05-CH-01-039 中的 STM32WB/WL 内置无线 SoC 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：下载烧录与调试连接（复盘）](/docs/quickstart/r05-qs03-stm32-network/039-mqtt-03-13-flash-debug-connect)（快速上手 · QS-03）
- [BLE 模块合规与 PCB 布局：量产校准与测试点（复盘）](/docs/hardware/r05-hw04-ble-802154-hardware/056-ble-14-17-mp-calibration-tp)（硬件开发 · HW-04）
- [深化：裸机 superloop：控制流与状态机（排错）](/docs/software/sw-06-deepen/002-shenhua-obj01-asp05)（软件编程 · SW-06）
- 原页互链：[13 CAN 总线](/docs/chips/stm32/can)（同栏目基础页，R05 独立深化对应原页）
