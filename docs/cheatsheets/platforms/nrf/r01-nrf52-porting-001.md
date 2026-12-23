---
title: "nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52840-DK (PCA10056)）"
description: "nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（nRF52）nRF52 引脚示例：P0.00、P0.01、P0.02；目标（nRF54）nRF54 引脚示例：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **外设寄存器模型** — nRF52 侧：源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；nRF54 侧：目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；从 nRF52 迁到 nRF54 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
3. **烧录与调试**：源（nRF52）nRF52：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；目标（nRF54）nRF54：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
4. **安全/量产配置与回归归档** — nRF52 侧：nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；nRF54 侧：nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；从 nRF52 迁到 nRF54 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **GPIO 上电默认态与输出驱动**：源（nRF52）nRF52 上电默认：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；目标（nRF54）nRF54 上电默认：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **DMA 通道与缓存一致性** — nRF52 侧：nRF52 存储/DMA：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF54 侧：nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；从 nRF52 迁到 nRF54 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
7. **RTC/低功耗时钟**：源（nRF52）nRF52：Cortex-M4F 64 MHz；目标（nRF54）nRF54：Cortex-M33 128 MHz（nRF54H20 多核）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **时钟与主频** — nRF52 侧：nRF52：Cortex-M4F 64 MHz；nRF54 侧：nRF54：Cortex-M33 128 MHz（nRF54H20 多核）；从 nRF52 迁到 nRF54 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
9. **低功耗与唤醒**：源（nRF52）nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
10. **串口与总线引脚** — nRF52 侧：nRF52：I2C P0.26/P0.27，SPI P0.23/P0.19，UART P0.06/P0.08；nRF54 侧：nRF54：I2C P1.06/P1.07，SPI P1.08/P1.10，UART P1.04/P1.05；从 nRF52 迁到 nRF54 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
11. **DMA、缓存与内存**：源（nRF52）nRF52 内存/存储：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；目标（nRF54）nRF54 内存/存储：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **串口日志与可观测性** — nRF52 侧：nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；nRF54 侧：nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；从 nRF52 迁到 nRF54 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。

## 对照表

| 迁移项 | 源平台：nRF52 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | nRF52 引脚示例：P0.00、P0.01、P0.02 | nRF54 引脚示例：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 外设寄存器模型 | 源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 烧录与调试 | nRF52：'west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update' | nRF54：'west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 安全/量产配置与回归归档 | nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x | nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| GPIO 上电默认态与输出驱动 | nRF52 上电默认：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册 | nRF54 上电默认：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| DMA 通道与缓存一致性 | nRF52 存储/DMA：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB | nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF54
# 主题：从 nRF52 迁到 nRF54：GPIO 与引脚映射
# 环境检查（nRF Connect SDK v3.0.x / nRF Util 8.x）
west --version && nrfutil version && arm-none-eabi-gcc --version
# 初始化 NCS 工作区（nRF Connect SDK v3.0.x）
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 构建（board target）（nRF Connect SDK v3.0.x / Zephyr 4.x）
west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app
# 网络核构建（nRF5340）（nRF Connect SDK v3.0.x）
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

把本表当作 nRF52 的「从 nRF52 迁到 nRF54：GPIO 与引脚映射」检查单：硬件上先查 nRF52840-DK (PCA10056) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（nRF52）nRF52 引脚示例：P0.00、P0.01、P0.02；目标（nRF54）nRF54 引脚示例：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF52 迁到 nRF54）

- 从 nRF52 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF52 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF52 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF52 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF52 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf52-porting-008](./r01-nrf52-porting-008.md)

---

**上一篇**：[nRF52 引脚映射速查表：ADC/模拟输入（nRF52）（nRF52-DK (PCA10040](./r01-nrf52-pinout-027.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52840](./r01-nrf52-porting-002.md)
