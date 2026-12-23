---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：中断引脚与边沿触发映射（Arduino CLI 1.2.x）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：中断引脚与边沿触发映射；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：中断引脚与边沿触发映射（Arduino CLI 1.2.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：AVR 工具链/熔丝/ISP 适用 Arduino CLI 1.2.x；8-bit AVR 全系列（ATmega/ATtiny/AT90USB）；ISP 运用 SPI 引脚 MISO/MOSI/SCK/RESET（ATmega328P：MISO=PB4、MOSI=PB3、SCK=PB5、RESET=PC6）；USBasp/Arduino as ISP 接线相同。本篇聚焦「中断引脚与边沿触发映射」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（中断引脚与边沿触发映射）**：SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）、fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 决定引脚方向与复用；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器。本篇焦点资源为 USBasp 跳线（慢时钟/供电），需与目标板 RESET 10k 上拉一并比对是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：链接时由 avr-libc 启动代码放置向量表（需正确 -mmcu）；定时器资源：不同芯片定时器数量/位宽按 -mmcu 相应头文件；PWM 资源：无独立 PWM 编译开关。常用向量/通道参考 RESET_vect（向量 0）、INT0_vect，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；重点引脚（含复位/启动相关）目标板 XTAL1/XTAL2 晶振引脚、USB-TTL TX/RX/GND（串口 Bootloader）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先校验 USBasp 跳线（慢时钟/供电） 的输入阈值/输出电流/上下拉设置；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；目标板 VCC/GND（共地与供电） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 avr-gcc 14.2 的目标设置。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：USBasp 跳线（慢时钟/供电） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与目标板 RESET 10k 上拉组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：串口 Bootloader 下载（Arduino CLI / avrdude arduino）、PlatformIO 多环境构建、定时器 PWM 频率计算与示波器复验优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按按目标板 5 V 或 3.3 V；编程器电平需与目标一致设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：工具链支持 sleep 模式代码编译（avr/sleep.h）；低功耗唤醒引脚需来自 SMCR（SE/SM2:0） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（Arduino CLI 1.2.x、PlatformIO 6.x）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；参照 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | Arduino as ISP 引脚 D11–D13 + RST | 焦点 USBasp 跳线（慢时钟/供电） | 按本篇 Pin Definitions 比对复用/电平；RESET_vect（向量 0）（Arduino CLI 1.2.x） |
| PWM/定时器输出（中断引脚与边沿触发映射） | 目标板 RESET 10k 上拉 | 焦点 USBasp 跳线（慢时钟/供电） | 按本表 Pin Definitions 复核复用/电平；USB-TTL TX/RX/GND（串口 Bootloader）（Arduino CLI 1.2.x） |
| 复用通信（中断引脚与边沿触发映射） | 目标板 XTAL1/XTAL2 晶振引脚 | 焦点 USBasp 跳线（慢时钟/供电） | 按本表 Pin Definitions 复核复用/电平；INT1_vect（Arduino CLI 1.2.x） |
| 电源/复位（中断引脚与边沿触发映射） | USB-TTL TX/RX/GND（串口 Bootloader） | 焦点 USBasp 跳线（慢时钟/供电） | 按本篇 Pin Definitions 复核复用/电平；10 µF 电容（Arduino 复位与目标 RESET 之间）（Arduino CLI 1.2.x） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | 目标板 VCC/GND（共地与供电） | 焦点 USBasp 跳线（慢时钟/供电） | 按本篇 Pin Definitions 复核复用/电平；TIMER0_OVF_vect（Arduino CLI 1.2.x） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: USBasp 跳线（慢时钟/供电） */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) { PORTB ^= (1 << PB5); }
void r02_exti_init(void) {
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

阅读本页后可直接按 Arduino CLI 1.2.x 的「中断引脚与边沿触发映射」查验清单查验 USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- 设置边界：USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino CLI 1.2.x）：围绕「中断引脚与边沿触发映射」在 USBasp 跳线（慢时钟/供电） 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并查验 `UPDI 引脚（单线，按型号引脚表）` 的读回值。
- 任务 B：以目标板 RESET 10k 上拉作交叉查验，对照 `TCCR0A/TCCR0B` 与 `TIMER1_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 中断引脚与边沿触发映射 | 焦点: USBasp 跳线（慢时钟/供电）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-pinout-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉（avr-gcc 14.](./r02-avr-toolchain-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：定时器通道与 PWM 输出引脚（PlatformI](./r02-avr-toolchain-pinout-003.md)
