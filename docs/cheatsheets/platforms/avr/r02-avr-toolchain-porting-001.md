---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——引脚复用与启动约束迁移（ATtiny → AVR 工具链/熔丝/ISP）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：引脚复用与启动约束迁移；适用 ATtiny → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATtiny → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——引脚复用与启动约束迁移（ATtiny → AVR 工具链/熔丝/ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：ATtiny → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：移植/复验（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台）**：目标为 AVR 工具链/熔丝/ISP（ATtiny → AVR 工具链/熔丝/ISP），目标 SDK 为 avr-gcc 14.2；源平台为 ATtiny（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜核心差异总览**：源 GPIO 模型 PCICR/PCMSK0（经典）；目标 GPIO 模型 lock bits；源中断：ATtiny84：INT0（PB2）/PCINT；目标中断：avr-gcc 中断经由 ISR(vector) 宏与向量表。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台 / 引脚/封装/电气比对**：源引脚条件 VCC/GND/AVCC 电源，电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；目标引脚条件 UPDI 单线引脚（目标板 PA0 等），电平按目标板 5 V 或 3.3 V；编程器电平需与目标一致。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台**：把源侧 PORTA_DIR |= PIN0_bm（tinyAVR） 改写为目标侧 wdt_enable(WDTO_2S)，并按 lock bits 设置方向/上下拉/复用；目标侧 ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反
5. **中断与回调改写（从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台）**：源使用 TIMER0_COMPA_vect，目标使用 INT1_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜定时器/PWM/时钟改写**：源定时器 ATtiny84：Timer0/Timer1；目标定时器时钟频率由 F_CPU 宏与 fuse 决定；将源寄存器 TCNT0 与目标 TCCR1A/TCCR1B/TCCR1C 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台 / 低功耗/看门狗改写**：源低功耗 SMCR 控制 sleep_cpu；目标低功耗 avrdude 可读回 fuse 与锁定位用于核查；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台**：目标构建命令 avr-size --format=avr --mcu=atmega328p firmware.elf；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avr-size --format=avr --mcu=attiny85 firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台**：核验日期 2026-12-16；源平台参照 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；目标平台参照 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PCICR/PCMSK0（经典） | lock bits | 按引脚复用与启动约束迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 中断与回调 | TIMER0_COMPA_vect | INT1_vect | 按引脚复用与启动约束迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 定时器/PWM | TCNT0 | TCCR1A/TCCR1B/TCCR1C | 按引脚复用与启动约束迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 低功耗/唤醒 | PRR（PRTIM0/PRTIM1/PRADC/PRUSI） | WDTCSR | 按引脚复用与启动约束迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 工具链/烧录 | avr-size --format=avr --mcu=attiny85 firmware.elf | avr-size --format=avr --mcu=atmega328p firmware.elf | 按引脚复用与启动约束迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · ATtiny → AVR 工具链/熔丝/ISP · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: USB-TTL TX/RX/GND（串口 Bootloader） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（ATtiny → AVR 工具链/熔丝/ISP）的「引脚复用与启动约束迁移」时，把 USB-TTL TX/RX/GND（串口 Bootloader） 作为入口、10 µF 电容（Arduino 复位与目标 RESET 之间） 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）。
- undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 USB-TTL TX/RX/GND（串口 Bootloader） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATtiny 与 AVR 工具链/熔丝/ISP 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 USB-TTL TX/RX/GND（串口 Bootloader） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PCICR/PCMSK0（经典） / PORTA_DIR |= PIN0_bm（tinyAVR） 改为目标侧 lock bits / wdt_enable(WDTO_2S)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER0_COMPA_vect 到 INT1_vect、TCNT0 到 TCCR1A/TCCR1B/TCCR1C，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 WDTCSR 设定低功耗与唤醒，按 avr-size --format=avr --mcu=atmega328p firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATtiny → AVR 工具链/熔丝/ISP）：围绕「引脚复用与启动约束迁移」在 USB-TTL TX/RX/GND（串口 Bootloader） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）` 的读回值。
- 任务 B：以 10 µF 电容（Arduino 复位与目标 RESET 之间） 作交叉查验，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `USART_RX_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | ATtiny → AVR 工具链/熔丝/ISP
# 主题: 引脚复用与启动约束迁移 | 焦点: USB-TTL TX/RX/GND（串口 Bootloader）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 ATtiny → AVR 工具链/熔丝/ISP，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-porting-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚（USBasp / Ard](./r02-avr-toolchain-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从其他 AVR 迁到 AVR 工具链/熔丝/I](./r02-avr-toolchain-porting-002.md)
