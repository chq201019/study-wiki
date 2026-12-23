---
title: "ATmega328P 移植/验证速查表：从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设（Pro Mini 3.3V/5V）"
description: "ATmega328P 移植/验证速查表：从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断与定时器**：源（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；目标（STM32F1）STM32F1：Cortex-M3 72 MHz 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
2. **RTC/低功耗时钟** — ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；STM32F1 侧：STM32F1：Cortex-M3 72 MHz；从 ATmega328P 迁到 STM32F1 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
3. **DMA、缓存与内存**：源（ATmega328P）ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM；目标（STM32F1）STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号）；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
4. **电气与逻辑电平** — ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；从 ATmega328P 迁到 STM32F1 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
5. **错误码与诊断**：源（ATmega328P）ATmega328P 示例：avrdude: stk500_recv: programmer is not responding；目标（STM32F1）STM32F1 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
6. **外设寄存器模型** — ATmega328P 侧：源外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；STM32F1 侧：目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 ATmega328P 迁到 STM32F1 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
7. **串口日志与可观测性**：源（ATmega328P）ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；目标（STM32F1）STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
8. **低功耗与唤醒** — ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置；STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍，按 SDK 低功耗模式配置；从 ATmega328P 迁到 STM32F1 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **串口与总线引脚**：源（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD)；目标（STM32F1）STM32F1：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
10. **量产与恢复路径** — ATmega328P 侧：源平台：ATmega328P；STM32F1 侧：目标平台：STM32F1；从 ATmega328P 迁到 STM32F1 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
11. **工具链构建**：源（ATmega328P）ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；目标（STM32F1）STM32F1：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
12. **回归验证与验收** — ATmega328P 侧：源平台基线：ATmega328P；STM32F1 侧：目标平台：STM32F1；从 ATmega328P 迁到 STM32F1 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。

## 对照表

| 迁移项 | 源平台：ATmega328P | 目标平台：STM32F1 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断与定时器 | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系 | STM32F1：Cortex-M3 72 MHz 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| RTC/低功耗时钟 | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） | STM32F1：Cortex-M3 72 MHz | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| DMA、缓存与内存 | ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM | STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 电气与逻辑电平 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 错误码与诊断 | ATmega328P 示例：avrdude: stk500_recv: programmer is not responding | STM32F1 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 外设寄存器模型 | 源外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B） | 目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32F1
# 主题：从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设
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

在 Pro Mini 3.3V/5V 上落实「从 ATmega328P 迁到 STM32F1：UART/I2C/SPI 外设」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**中断与定时器**：源（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；目标（STM32F1）STM32F1：Cortex-M3 72 MHz 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Ti。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega328P 迁到 STM32F1）

- 从 ATmega328P 迁到 STM32F1 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega328P 迁到 STM32F1 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega328P 迁到 STM32F1 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega328P 迁到 STM32F1 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega328P 迁到 STM32F1 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-atmega328p-porting-007](./r01-atmega328p-porting-007.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时](./r01-atmega328p-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时](./r01-atmega328p-porting-004.md)
