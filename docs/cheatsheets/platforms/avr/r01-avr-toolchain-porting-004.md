---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录与调试**：源（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；目标（其他 AVR）其他 AVR：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
2. **引脚复用表与原理图核对** — ATmega328P 侧：ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；其他 AVR 侧：其他 AVR 引脚示例：PA0–PA7、PB0–PB7、PC0–PC7；从 ATmega328P 迁到其他 AVR 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **量产与恢复路径**：源（ATmega328P）源平台：ATmega328P；目标（其他 AVR）目标平台：其他 AVR；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
4. **DMA、缓存与内存** — ATmega328P 侧：ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM；其他 AVR 侧：其他 AVR 内存/存储：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；从 ATmega328P 迁到其他 AVR 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
5. **中断与定时器**：源（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；目标（其他 AVR）其他 AVR：AVR 8-bit RISC 8–24 MHz 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
6. **回归验证与验收** — ATmega328P 侧：源平台基线：ATmega328P；其他 AVR 侧：目标平台：其他 AVR；从 ATmega328P 迁到其他 AVR 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
7. **串口与总线引脚**：源（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD)；目标（其他 AVR）其他 AVR：I2C PA2 (TWI0_SDA)/PA3 (TWI0_SCL)，SPI PE0 (SPI0_MOSI)/PE3 (SPI0_SCK)，UART PB0 (USART0_TX)/PB1 (USART0_RX)；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
8. **存储与配置迁移** — ATmega328P 侧：ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；其他 AVR 侧：其他 AVR：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；从 ATmega328P 迁到其他 AVR 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
9. **GPIO 与外设 API**：源（ATmega328P）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；目标（其他 AVR）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
10. **UART/I2C/SPI 外设参数** — ATmega328P 侧：ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；其他 AVR 侧：其他 AVR 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；从 ATmega328P 迁到其他 AVR 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
11. **工具链构建**：源（ATmega328P）ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；目标（其他 AVR）其他 AVR：`arduino-cli compile --fqbn arduino:avr:uno .`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
12. **GPIO 上电默认态与输出驱动** — ATmega328P 侧：ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；其他 AVR 侧：其他 AVR 上电默认：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；输出能力见数据手册；从 ATmega328P 迁到其他 AVR 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。

## 对照表

| 迁移项 | 源平台：ATmega328P | 目标平台：其他 AVR | 迁移动作/验收 |
| --- | --- | --- | --- |
| 烧录与调试 | ATmega328P：'arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .' | 其他 AVR：'arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 引脚复用表与原理图核对 | ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2) | 其他 AVR 引脚示例：PA0–PA7、PB0–PB7、PC0–PC7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 量产与恢复路径 | 源平台：ATmega328P | 目标平台：其他 AVR | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| DMA、缓存与内存 | ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM | 其他 AVR 内存/存储：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 中断与定时器 | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系 | 其他 AVR：AVR 8-bit RISC 8–24 MHz 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 回归验证与验收 | 源平台基线：ATmega328P | 目标平台：其他 AVR | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：其他 AVR
# 主题：从 ATmega328P 迁到 其他 AVR：中断与定时器
# Arduino CLI 编译（Arduino CLI 1.x / AVR Core 1.8.6）
arduino-cli compile --fqbn arduino:avr:uno .
# Arduino CLI 上传（Arduino CLI 1.x）
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# 查看开发板/端口（Arduino CLI 1.x）
arduino-cli board list && arduino-cli board listall | grep -i avr
# PlatformIO 编译烧录（PlatformIO Core 6.x）
pio run -e uno -t upload && pio device monitor -b 115200
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 AVR 工具链/熔丝/ISP「从 ATmega328P 迁到其他 AVR：中断与定时器」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Arduino UNO / Nano / Mega / Pro Micro 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**烧录与调试**：源（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；目标（其他 AVR）其他 AVR：`arduino-cli upload -p /dev/ttyUSB0 --fqbn ardu。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega328P 迁到其他 AVR）

- 从 ATmega328P 迁到其他 AVR 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega328P 迁到其他 AVR 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega328P 迁到其他 AVR 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega328P 迁到其他 AVR 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega328P 迁到其他 AVR 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-avr-toolchain-porting-002](./r01-avr-toolchain-porting-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 ATmega328P：U](./r01-avr-toolchain-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位（ATmega328P / A](./r01-avr-toolchain-toolchain-001.md)
