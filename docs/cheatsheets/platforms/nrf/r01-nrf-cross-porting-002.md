---
title: "nRF52/53/54 跨系列移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52-DK vs nRF5340-DK vs nRF54L15-DK / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52/53/54 跨系列移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **回归验证与验收**：源（nRF5340）源平台基线：nRF5340；目标（nRF54）目标平台：nRF54；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
2. **引脚复用表与原理图核对** — nRF5340 侧：nRF5340 引脚示例：P0.00–P0.07、P0.06、P0.08；nRF54 侧：nRF54 引脚示例：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；从 nRF5340 迁到 nRF54 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **安全/量产配置与回归归档**：源（nRF5340）nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；目标（nRF54）nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
4. **DMA、缓存与内存** — nRF5340 侧：nRF5340 内存/存储：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF54 侧：nRF54 内存/存储：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；从 nRF5340 迁到 nRF54 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
5. **串口日志与可观测性**：源（nRF5340）nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；目标（nRF54）nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
6. **DMA 通道与缓存一致性** — nRF5340 侧：nRF5340 存储/DMA：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF54 侧：nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；从 nRF5340 迁到 nRF54 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
7. **低功耗与唤醒**：源（nRF5340）nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
8. **ADC/PWM/定时器精度** — nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；从 nRF5340 迁到 nRF54 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
9. **GPIO 与外设 API**：源（nRF5340）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；目标（nRF54）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码。
10. **UART/I2C/SPI 外设参数** — nRF5340 侧：nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；nRF54 侧：nRF54 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；从 nRF5340 迁到 nRF54 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
11. **GPIO 上电默认态与输出驱动**：源（nRF5340）nRF5340 上电默认：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；目标（nRF54）nRF54 上电默认：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
12. **引脚/排针映射** — nRF5340 侧：源 nRF5340 代表引脚：P0.00–P0.07、P0.06、P0.08；nRF54 侧：目标 nRF54 代表引脚：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；从 nRF5340 迁到 nRF54 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 复核。

## 对照表

| 迁移项 | 源平台：nRF5340 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 回归验证与验收 | 源平台基线：nRF5340 | 目标平台：nRF54 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 引脚复用表与原理图核对 | nRF5340 引脚示例：P0.00–P0.07、P0.06、P0.08 | nRF54 引脚示例：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 安全/量产配置与回归归档 | nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x | nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| DMA、缓存与内存 | nRF5340 内存/存储：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | nRF54 内存/存储：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 串口日志与可观测性 | nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x | nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| DMA 通道与缓存一致性 | nRF5340 存储/DMA：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF54
# 主题：从 nRF5340 迁到 nRF54：时钟与延时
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

在 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 上落实「从 nRF5340 迁到 nRF54：时钟与延时」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**回归验证与验收**：源（nRF5340）源平台基线：nRF5340；目标（nRF54）目标平台：nRF54；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF5340 迁到 nRF54）

- 从 nRF5340 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF5340 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF5340 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF5340 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF5340 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf-cross-porting-001](./r01-nrf-cross-porting-001.md)

---

**上一篇**：[nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 STM32F4：GPIO](./r01-nrf-cross-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 nRF5340：UART](./r01-nrf-cross-porting-003.md)
