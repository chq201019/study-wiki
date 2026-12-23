---
title: "nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF5340 Audio DK）"
description: "nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **存储与配置迁移**：源（nRF5340）nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；目标（nRF54）nRF54：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
2. **低功耗与唤醒** — nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；从 nRF5340 迁到 nRF54 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
3. **启动配置与下载**：源（nRF5340）nRF5340 启动/调试：RESET、SWDIO/SWCLK；目标（nRF54）nRF54 启动/调试：RESET、SWDIO/SWCLK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
4. **GPIO 上电默认态与输出驱动** — nRF5340 侧：nRF5340 上电默认：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；nRF54 侧：nRF54 上电默认：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册；从 nRF5340 迁到 nRF54 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
5. **外设寄存器模型**：源（nRF5340）源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；目标（nRF54）目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **回归验证与验收** — nRF5340 侧：源平台基线：nRF5340；nRF54 侧：目标平台：nRF54；从 nRF5340 迁到 nRF54 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
7. **电气与逻辑电平**：源（nRF5340）nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
8. **错误码与诊断** — nRF5340 侧：nRF5340 示例：west: error: board 'nrf52840dk' not found / board target 错误；nRF54 侧：nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误；从 nRF5340 迁到 nRF54 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
9. **烧录与调试**：源（nRF5340）nRF5340：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；目标（nRF54）nRF54：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
10. **安全/量产配置与回归归档** — nRF5340 侧：nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；nRF54 侧：nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；从 nRF5340 迁到 nRF54 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
11. **工具链构建**：源（nRF5340）nRF5340：`west --version && nrfutil version && arm-none-eabi-gcc --version`；目标（nRF54）nRF54：`west --version && nrfutil version && arm-none-eabi-gcc --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
12. **DMA、缓存与内存** — nRF5340 侧：nRF5340 内存/存储：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF54 侧：nRF54 内存/存储：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；从 nRF5340 迁到 nRF54 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：nRF5340 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 存储与配置迁移 | nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | nRF54：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 低功耗与唤醒 | nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置 | nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 启动配置与下载 | nRF5340 启动/调试：RESET、SWDIO/SWCLK | nRF54 启动/调试：RESET、SWDIO/SWCLK | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| GPIO 上电默认态与输出驱动 | nRF5340 上电默认：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册 | nRF54 上电默认：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 外设寄存器模型 | 源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 回归验证与验收 | 源平台基线：nRF5340 | 目标平台：nRF54 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |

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

本页聚焦 nRF5340 的「从 nRF5340 迁到 nRF54：时钟与延时」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF5340 Audio DK 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**存储与配置迁移**：源（nRF5340）nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；目标（nRF54）nRF54：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 M。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF5340 迁到 nRF54）

- 从 nRF5340 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF5340 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF5340 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF5340 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF5340 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf53-porting-005](./r01-nrf53-porting-005.md)

---

**上一篇**：[nRF5340 移植/验证速查表：从 nRF5340 迁到 nRF54：GPIO 与引脚映射（n](./r01-nrf53-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340：UART/I2C/SPI](./r01-nrf53-porting-003.md)
