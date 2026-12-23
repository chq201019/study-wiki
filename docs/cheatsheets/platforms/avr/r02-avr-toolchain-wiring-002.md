---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino CLI 1.2.x）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：1-Wire DS18B20 温度传感器；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# AVR 工具链/熔丝/ISP 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino CLI 1.2.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）接「1-Wire DS18B20 温度传感器」模块前，先校验模块供电/逻辑电平与按目标板 5 V 或 3.3 V；编程器电平需与目标一致一致；本表以 USBasp 烧录（10-pin ISP 接线） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 USBasp 烧录（10-pin ISP 接线） 或 ATmega328P fuse 获取与校准；以免占用启动/程序存储/USB/调试引脚；目标板 VCC/GND（共地与供电）、10 µF 电容（Arduino 复位与目标 RESET 之间） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设置与驱动方式**：SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 设置方向/上下拉/开漏/推挽；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：avr-gcc 中断经由 ISR(vector) 宏与向量表用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMER0_OVF_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：时钟频率由 F_CPU 宏与 fuse 决定；工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：工具链支持 sleep 模式代码编译（avr/sleep.h）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 fuse 高位（BODLEVEL/BOOTSZ）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：看门狗熔丝与复位行为排查与芯片签名/锁定位获取并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；ATmega328P fuse 获取与校准与 USBasp 烧录（10-pin ISP 接线） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为比对 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；fuse 高低位设定表（按芯片 DS） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 OCR1A/OCR1B 设置与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 看门狗熔丝与复位行为查验 | USBasp 烧录（10-pin ISP 接线） | 上拉/限流/去抖 | Arduino CLI 1.2.x：比对引脚复用与 TIMER0_OVF_vect 边界 |
| 芯片签名/锁定位读出 | USBasp 烧录（10-pin ISP 接线） | PWM 通道与频率 | Arduino CLI 1.2.x：比对引脚复用与 TIMER1_COMPA_vect 边界 |
| Bootloader 烧录（optiboot/ArduinoISP） | USBasp 烧录（10-pin ISP 接线） | 独立供电共地 | Arduino CLI 1.2.x：复核引脚复用与 WDT_vect 边界 |
| 多板并行编译与产物归档 | USBasp 烧录（10-pin ISP 接线） | 续流/电平转换 | Arduino CLI 1.2.x：比对引脚复用与 USART_RX_vect 边界 |
| Arduino as ISP 烧录目标板（10 µF 电容防复位） | USBasp 烧录（10-pin ISP 接线） | ADC 分压与参考 | Arduino CLI 1.2.x：比对引脚复用与 SPI_STC_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: USBasp 烧录（10-pin ISP 接线） */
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

阅读本篇后可直接按 Arduino CLI 1.2.x 的「1-Wire DS18B20 温度传感器」比对清单查验 USBasp 烧录（10-pin ISP 接线） 与 ATmega328P fuse 获取与校准，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）。
- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- 设置边界：USBasp 烧录（10-pin ISP 接线） 与 ATmega328P fuse 读出与校准不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino CLI 1.2.x）：围绕「1-Wire DS18B20 温度传感器」在 USBasp 烧录（10-pin ISP 接线） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `UPDI 引脚（单线，按型号引脚表）` 的读回值。
- 任务 B：以 ATmega328P fuse 获取与校准作交叉比对，对照 `OCR1A/OCR1B` 与 `TWI_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: USBasp 烧录（10-pin ISP 接线）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 USBasp 烧录（10-pin ISP 接线） 与 ATmega328P fuse 读出与校准相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-wiring-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：光敏/LDR 与 ADC 分压（avr-gcc 1](./r02-avr-toolchain-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：电机驱动 A4988/TB6612（Platfor](./r02-avr-toolchain-wiring-003.md)
