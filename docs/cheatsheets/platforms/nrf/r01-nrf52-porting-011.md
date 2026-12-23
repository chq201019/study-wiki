---
title: "nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：回归验证清单（nRF52-DK (PCA10040)）"
description: "nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：回归验证清单；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52-DK (PCA10040) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：回归验证清单（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（nRF52）nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；目标（nRF5340）nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **DMA、缓存与内存** — nRF52 侧：nRF52 内存/存储：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF5340 侧：nRF5340 内存/存储：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；从 nRF52 迁到 nRF5340 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
3. **中断优先级与实时性**：源（nRF52）nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；目标（nRF5340）nRF5340 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
4. **存储与配置迁移** — nRF52 侧：nRF52：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF5340 侧：nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；从 nRF52 迁到 nRF5340 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
5. **安全/量产配置与回归归档**：源（nRF52）nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；目标（nRF5340）nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
6. **中断与定时器** — nRF52 侧：nRF52：Cortex-M4F 64 MHz 的中断/定时器体系；nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系；从 nRF52 迁到 nRF5340 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
7. **引脚复用表与原理图核对**：源（nRF52）nRF52 引脚示例：P0.00、P0.01、P0.02；目标（nRF5340）nRF5340 引脚示例：P0.00–P0.07、P0.06、P0.08；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
8. **烧录与调试** — nRF52 侧：nRF52：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；nRF5340 侧：nRF5340：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；从 nRF52 迁到 nRF5340 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
9. **外设寄存器模型**：源（nRF52）源外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；目标（nRF5340）目标外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **RTC/低功耗时钟** — nRF52 侧：nRF52：Cortex-M4F 64 MHz；nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz；从 nRF52 迁到 nRF5340 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
11. **回归验证与验收**：源（nRF52）源平台基线：nRF52；目标（nRF5340）目标平台：nRF5340；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
12. **启动配置与下载** — nRF52 侧：nRF52 启动/调试：RESET/P0.18、SWDIO/SWCLK；nRF5340 侧：nRF5340 启动/调试：RESET、SWDIO/SWCLK；从 nRF52 迁到 nRF5340 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。

## 对照表

| 迁移项 | 源平台：nRF52 | 目标平台：nRF5340 | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| DMA、缓存与内存 | nRF52 内存/存储：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB | nRF5340 内存/存储：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 中断优先级与实时性 | nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x | nRF5340 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 存储与配置迁移 | nRF52：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB | nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 安全/量产配置与回归归档 | nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x | nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 中断与定时器 | nRF52：Cortex-M4F 64 MHz 的中断/定时器体系 | nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF5340
# 主题：从 nRF52 迁到 nRF5340：回归验证清单
# 环境检查（nRF Connect SDK v3.0.x / nRF Util 8.x）
west --version && nrfutil version && arm-none-eabi-gcc --version
# 初始化 NCS 工作区（nRF Connect SDK v3.0.x）
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 构建（board target）（nRF Connect SDK v3.0.x / Zephyr 4.x）
west build -b nrf5340dk/nrf5340/cpuapp --pristine app
# 网络核构建（nRF5340）（nRF Connect SDK v3.0.x）
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

本页聚焦 nRF52 的「从 nRF52 迁到 nRF5340：回归验证清单」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52-DK (PCA10040) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（nRF52）nRF52 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF52 迁到 nRF5340）

- 从 nRF52 迁到 nRF5340 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF52 迁到 nRF5340 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF52 迁到 nRF5340 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF52 迁到 nRF5340 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF52 迁到 nRF5340 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-nrf52-porting-003](./r01-nrf52-porting-003.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：调试/日志与错误码（nRF5](./r01-nrf52-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：量产与恢复路径（nRF52832](./r01-nrf52-porting-012.md)
