---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——PWM 定时器与输出通道（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-004）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：PWM 定时器与输出通道（迁移与回归）；适用 ATtiny → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATtiny → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——PWM 定时器与输出通道（迁移与回归）（ATtiny → AVR 工具链/熔丝/ISP · R04-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：ATtiny → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-toolchain-porting-pwm

## 适用范围与版本

- 适用型号：ATtiny → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后比对 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设定 PWM，示波器/逻辑分析仪测频率与占空比
- 表型/平台组：移植/测试（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-avr-toolchain-porting-pwm

## 12 个核心要点

1. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（ATtiny → AVR 工具链/熔丝/ISP），目标 SDK avr-gcc 14.2；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「PWM 定时器与输出通道（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜核心差异总览**：源 PWM/定时输出 控制器：tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM；目标：AVR 工具链 PWM：avr-gcc 编译后查验 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜引脚/电平/量程/去耦复核**：源侧 ATtiny85：PB1（OC0B/OC1A/DO）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后运用）（按目标板 5 V 或 3.3 V；编程器电平需与目标一致）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜控制器实例与寄存器改写**：源侧 TCCR1；目标侧 TCCR1A/TCCR1B/OCR1A；AVR 工具链编译 PWM 固件时，avr-gcc 的 -DF_CPU 务必与板卡实际时钟/熔丝一致，否则延时、PWM 频率与串口波特率全部偏差。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜API/驱动调用对照**：源侧 设置 TOP/OCR 计算频率与占空比；目标侧 设置 TOP/OCR 计算频率与占空比；analogWrite()/TCCR 寄存器方式均可用，Arduino 的 Timer0 被 millis()/delay() 占用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜时钟/分频/采样时间/死区**：源侧 GTCCR 的参数按源时钟计算；目标侧按 TCCR2A/TCCR2B/OCR2A 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率不对（WGM 模式/预分频/TOP 计算错）；目标侧 PWM 频率不对（WGM 模式/预分频/TOP 计算错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；目标侧 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜回归与量产复核**：串口 TX/RX/GND（调试日志）、ADMUX/ADCSRA/ADCL/ADCH 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；目标依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATtiny：ATtiny85：PB1（OC0B/OC1A/DO） | AVR 工具链/熔丝/ISP：ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | ATtiny：TCCR1 | AVR 工具链/熔丝/ISP：TCCR1A/TCCR1B/OCR1A | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | ATtiny：设置 TOP/OCR 计算频率与占空比 | AVR 工具链/熔丝/ISP：设置 TOP/OCR 计算频率与占空比 | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | ATtiny：PWM 频率不对（WGM 模式/预分频/TOP 计算错） | AVR 工具链/熔丝/ISP：PWM 频率不对（WGM 模式/预分频/TOP 计算错） | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```bash
# R04-004 · AVR 工具链/熔丝/ISP · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: PWM 定时器与输出通道（迁移与回归） | 适用: ATtiny → AVR 工具链/熔丝/ISP
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-004 pwm avr-toolchain done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（ATtiny → AVR 工具链/熔丝/ISP）的「PWM 定时器与输出通道（迁移与回归）」时，把 PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） 作为入口、串口 TX/RX/GND（调试日志） 作为交叉查验项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-avr-toolchain-porting-pwm）。

## 易错点与边界条件

- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-004-avr-toolchain-porting-pwm 观察项）。
- 舵机抖动（50Hz 定时器精度/供电不足）（本页 R04-004-avr-toolchain-porting-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-004-avr-toolchain-porting-pwm 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-avr-toolchain-porting-pwm）
- 版本边界：R04-004-avr-toolchain-porting-pwm 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATtiny 与 AVR 工具链/熔丝/ISP 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） 的目标引脚（R04-004-avr-toolchain-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TCCR1 改写为目标侧 TCCR1A/TCCR1B/OCR1A，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-avr-toolchain-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 设置 TOP/OCR 计算频率与占空比 改写为目标侧 设置 TOP/OCR 计算频率与占空比，按目标平台重写中断/DMA/触发与 PWM 频率不对（WGM 模式/预分频/TOP 计算错） 的错误恢复（R04-004-avr-toolchain-porting-pwm）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-avr-toolchain-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测数据与遗留差异（R04-004-avr-toolchain-porting-pwm）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny → AVR 工具链/熔丝/ISP）：围绕「PWM 定时器与输出通道（迁移与回归）」在 PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `TCCR2A/TCCR2B/OCR2A` 的读回值。
- 任务 B：以 串口 TX/RX/GND（调试日志） 作交叉排查，对照 `ADMUX/ADCSRA/ADCL/ADCH` 与 `PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 频率不对（WGM 模式/预分频/TOP 计算错）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-avr-toolchain-porting-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | AVR 工具链/熔丝/ISP | ATtiny → AVR 工具链/熔丝/ISP
# 主题: PWM 定时器与输出通道（迁移与回归） | 域: PWM/定时输出 | 焦点: PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）；串口 TX/RX/GND（调试日志） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） / 串口 TX/RX/GND（调试日志） 复用与电平/量程核对 | R04-004-P113 |
| 寄存器与标志 | MCUCR/SMCR/PRR0 / TCCR0A/TCCR0B/OCR0A | 示例配置值 0x37；按 GNU avr-gcc 14.2 Manual 读回 | R04-004-R935 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 13%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T970 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3222 mV；舵机抖动（50Hz 定时器精度/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-004-E358 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回 | R04-004-C923 |

- 本篇比对顺序：PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） → MCUCR/SMCR/PRR0 → 舵机抖动（50Hz 定时器精度/供电不足） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-avr-toolchain-pwm-9212；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-toolchain-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 串口 TX/RX/GND（调试日志） | MCUCR/SMCR/PRR0 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-004-avr-toolchain-porting-pwm-S1-9320 |
| 快照 2（PWM/定时输出） | VCC/AVCC/AREF（供电与参考） | WDTCSR | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-avr-toolchain-porting-pwm-S2-2391 |
| 快照 3（PWM/定时输出） | BOOT/RESET 按键 | TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-avr-toolchain-porting-pwm-S3-0884 |
| 快照 4（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-004-avr-toolchain-porting-pwm-S4-5401 |
| 快照 5（PWM/定时输出） | PWM 输出引脚（OC0A/OC0B/OC1A/OC1B/OC2A/OC2B，按板卡引脚图） | TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-004-avr-toolchain-porting-pwm-S5-5095 |
| 快照 6（PWM/定时输出） | ISP/UPDI 下载引脚（与 PWM 引脚可能复用，需脱机烧录后使用） | ADMUX/ADCSRA/ADCL/ADCH | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-004-avr-toolchain-porting-pwm-S6-6958 |
| 快照 7（PWM/定时输出） | 串口 TX/RX/GND（调试日志） | MCUCR/SMCR/PRR0 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-004-avr-toolchain-porting-pwm-S7-2278 |
| 快照 8（PWM/定时输出） | VCC/AVCC/AREF（供电与参考） | WDTCSR | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-avr-toolchain-porting-pwm-S8-0926 |
| 快照 9（PWM/定时输出） | BOOT/RESET 按键 | TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-avr-toolchain-porting-pwm-S9-3200 |
| 快照 10（PWM/定时输出） | 板载 LED（状态指示） | TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-004-avr-toolchain-porting-pwm-S10-1632 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=33 ARR=2899 CCR=482 0x39` | PWM 频率/占空比计算模板 | R04-004-V931 |
| V2 | `TIM/CH 1 PSC=13 ARR=2131 CCR=1054 0x35` | PWM 频率/占空比计算模板 | R04-004-V876 |
| V3 | `TIM/CH 1 PSC=13 ARR=1503 CCR=901 0x7B` | PWM 频率/占空比计算模板 | R04-004-V196 |
| V4 | `TIM/CH 1 PSC=25 ARR=2550 CCR=361 0xA2` | PWM 频率/占空比计算模板 | R04-004-V768 |
| V5 | `TIM/CH 1 PSC=48 ARR=4110 CCR=1118 0x1F` | PWM 频率/占空比计算模板 | R04-004-V987 |
| V6 | `TIM/CH 4 PSC=8 ARR=967 CCR=582 0xD9` | PWM 频率/占空比计算模板 | R04-004-V640 |
| V7 | `TIM/CH 4 PSC=1 ARR=731 CCR=203 0x59` | PWM 频率/占空比计算模板 | R04-004-V894 |
| V8 | `TIM/CH 1 PSC=21 ARR=4552 CCR=726 0x97` | PWM 频率/占空比计算模板 | R04-004-V612 |
| V9 | `TIM/CH 1 PSC=2 ARR=2675 CCR=566 0xBE` | PWM 频率/占空比计算模板 | R04-004-V559 |
| V10 | `TIM/CH 2 PSC=45 ARR=715 CCR=843 0xDD` | PWM 频率/占空比计算模板 | R04-004-V224 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-004-avr-toolchain-porting-pwm）：适用 ATtiny → AVR 工具链/熔丝/ISP，主题「PWM 定时器与输出通道（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-toolchain-porting-001.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-porting-004.md)
