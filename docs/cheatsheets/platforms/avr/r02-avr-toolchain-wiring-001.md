---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：光敏/LDR 与 ADC 分压（avr-gcc 14.2 + avrdude 8.1）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：光敏/LDR 与 ADC 分压；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：光敏/LDR 与 ADC 分压（avr-gcc 14.2 + avrdude 8.1）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）接「光敏/LDR 与 ADC 分压」模块前，先核实模块供电/逻辑电平与按目标板 5 V 或 3.3 V；编程器电平需与目标一致一致；本表以 Arduino as ISP 烧录目标板（10 µF 电容防复位） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 Arduino as ISP 烧录目标板（10 µF 电容防复位） 或 UPDI 烧录 tinyAVR/megaAVR 0；以免占用启动/程序存储/USB/调试引脚；USB-TTL TX/RX/GND（串口 Bootloader）、目标板 VCC/GND（共地与供电） 可作候选但需比对复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：UPDI 引脚（单线，按型号引脚表） 设定方向/上下拉/开漏/推挽；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：avr-gcc 中断经由 ISR(vector) 宏与向量表用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 PCINT0_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：时钟频率由 F_CPU 宏与 fuse 决定；工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：需保证 fuse 中 BOD/时钟设置与低功耗目标一致；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 fuse 低位（CKSEL/SUT）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：低功耗睡眠电流测量（断开调试器） 与看门狗熔丝与复位行为查验并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；UPDI 烧录 tinyAVR/megaAVR 0 与 Arduino as ISP 烧录目标板（10 µF 电容防复位） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；10 µF 电容（Arduino 复位与目标 RESET 之间） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 ICR1 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；参照 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 低功耗睡眠电流测量（断开调试器） | Arduino as ISP 烧录目标板（10 µF 电容防复位） | 上拉/限流/去抖 | avr-gcc 14.2 + avrdude 8.1：复核引脚复用与 PCINT0_vect 边界 |
| 看门狗熔丝与复位行为核对 | Arduino as ISP 烧录目标板（10 µF 电容防复位） | PWM 通道与频率 | avr-gcc 14.2 + avrdude 8.1：查验引脚复用与 TIMER0_OVF_vect 边界 |
| 芯片签名/锁定位获取 | Arduino as ISP 烧录目标板（10 µF 电容防复位） | 独立供电共地 | avr-gcc 14.2 + avrdude 8.1：比对引脚复用与 TIMER1_COMPA_vect 边界 |
| Bootloader 烧录（optiboot/ArduinoISP） | Arduino as ISP 烧录目标板（10 µF 电容防复位） | 续流/电平转换 | avr-gcc 14.2 + avrdude 8.1：复核引脚复用与 WDT_vect 边界 |
| 多板并行编译与产物归档 | Arduino as ISP 烧录目标板（10 µF 电容防复位） | ADC 分压与参考 | avr-gcc 14.2 + avrdude 8.1：比对引脚复用与 USART_RX_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: Arduino as ISP 烧录目标板（10 µF 电容防复位） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「光敏/LDR 与 ADC 分压」时，把 Arduino as ISP 烧录目标板（10 µF 电容防复位） 作为入口、UPDI 烧录 tinyAVR/megaAVR 0 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 Arduino as ISP 烧录目标板（10 µF 电容防复位） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「光敏/LDR 与 ADC 分压」在 Arduino as ISP 烧录目标板（10 µF 电容防复位） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `lock bits` 的读回值。
- 任务 B：以 UPDI 烧录 tinyAVR/megaAVR 0 作交叉复核，对照 `ICR1` 与 `SPI_STC_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: Arduino as ISP 烧录目标板（10 µF 电容防复位）
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 avr-gcc 14.2 + avrdude 8.1，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-wiring-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：SDK 安装与版本检查（avr-gcc 14.2](./r02-avr-toolchain-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：1-Wire DS18B20 温度传感器（Ardu](./r02-avr-toolchain-wiring-002.md)
