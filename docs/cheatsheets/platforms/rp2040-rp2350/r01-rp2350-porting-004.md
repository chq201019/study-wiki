---
title: "RP2350 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器（RP2350-Zero）"
description: "RP2350 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器；适用 RP2350-Zero 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2350-Zero / pico-sdk v2.1.x+ / MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security"
  - "Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）"
  - "Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RP2350 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器（RP2350-Zero）

> **适用型号/版本**：RP2350（代表型号：RP2350-Zero）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350-Zero（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：移植/验证（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗时钟**：源（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；目标（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
2. **回归验证与验收** — RP2040 侧：源平台基线：RP2040；STM32F4 侧：目标平台：STM32F4；从 RP2040 迁到 STM32F4 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
3. **DMA 通道与缓存一致性**：源（RP2040）RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；目标（STM32F4）STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
4. **存储与配置迁移** — RP2040 侧：RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；STM32F4 侧：STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；从 RP2040 迁到 STM32F4 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
5. **串口与总线引脚**：源（RP2040）RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX）；目标（STM32F4）STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
6. **串口日志与可观测性** — RP2040 侧：RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；STM32F4 侧：STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；从 RP2040 迁到 STM32F4 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
7. **中断与定时器**：源（RP2040）RP2040：双核 Cortex-M0+ 133 MHz 的中断/定时器体系；目标（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
8. **电气与逻辑电平** — RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；STM32F4 侧：STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；从 RP2040 迁到 STM32F4 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
9. **安全/量产配置与回归归档**：源（RP2040）RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；目标（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
10. **GPIO 上电默认态与输出驱动** — RP2040 侧：RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；STM32F4 侧：STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册；从 RP2040 迁到 STM32F4 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **UART/I2C/SPI 外设参数**：源（RP2040）RP2040 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；目标（STM32F4）STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
12. **DMA、缓存与内存** — RP2040 侧：RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；STM32F4 侧：STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；从 RP2040 迁到 STM32F4 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：RP2040 | 目标平台：STM32F4 | 迁移动作/验收 |
| --- | --- | --- | --- |
| RTC/低功耗时钟 | RP2040：双核 Cortex-M0+ 133 MHz | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 回归验证与验收 | 源平台基线：RP2040 | 目标平台：STM32F4 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| DMA 通道与缓存一致性 | RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 存储与配置迁移 | RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 串口与总线引脚 | RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX） | STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 串口日志与可观测性 | RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x | STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32F4
# 主题：从 RP2040 迁到 STM32F4：中断与定时器
# 工具链版本（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeMX 生成（STM32CubeMX v6.14.x）
STM32CubeMX -q project.ioc
# CubeIDE 无头构建（STM32CubeIDE v1.19.x）
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# CMake 配置构建（CMake 3.25+ / Ninja 1.11+）
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
```

## 使用与核验建议

本页聚焦 RP2350 的「从 RP2040 迁到 STM32F4：中断与定时器」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 RP2350-Zero 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**RTC/低功耗时钟**：源（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；目标（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RP2040 迁到 STM32F4）

- 从 RP2040 迁到 STM32F4 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RP2040 迁到 STM32F4 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RP2040 迁到 STM32F4 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RP2040 迁到 STM32F4 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RP2040 迁到 STM32F4 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）
- Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rp2350-porting-005](./r01-rp2350-porting-005.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI](./r01-rp2350-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：ADC/PWM 模拟外设（](./r01-rp2350-porting-005.md)
