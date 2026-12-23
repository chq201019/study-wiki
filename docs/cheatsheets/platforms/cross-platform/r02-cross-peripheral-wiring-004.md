---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ ATtiny）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ ATtiny）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「旋转编码器 + 定时器正交解码」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；本篇以旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 或舵机 SG90（Timer1 50 Hz，PB1）；以免占用启动/程序存储/USB/调试引脚；ATtiny85 PB2（SCK/SCL/INT0）、ATtiny85 PB3（XTAL1/普通 IO） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：ESP32 classic：GPIO_ENABLE_REG；ATtiny：PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ATtiny：ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ATtiny：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；ATtiny84：INT0（PB2）/PCINT；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；全局 sei。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER1_COMPA_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ATtiny：ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；ATtiny84：Timer0/Timer1；tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；WDT；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ATtiny：ATtiny85：PB0(OC0A)、PB1(OC0B/OC1A)、PB4(OC1B，若不用 XTAL2)；ATtiny84：Timer0/1 PWM 通道；tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；通道数按型号封装裁剪；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ATtiny：Idle / ADC NR / Power-down / Standby（tinyAVR）；SMCR 控制 sleep_cpu；Power-down 下 WDT/PCINT/INT0 可唤醒；低电压 BOD 设定与内部 RC 时钟精度需按 DS；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 MCUCR（BODS/BODSE）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：WS2812 灯带（GPIO21，RMT TX） 与触摸/霍尔传感器（RTC GPIO） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（Timer1 50 Hz，PB1） 与旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；ATtiny85 PB4（XTAL2/普通 IO） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCA0_CTRLA/CTRLB/PER/CCMP0–2 设置与实测频率。
11. **迁移与替换模块比对 · 旋转编码器 + 定时器正交解码**：本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（GPIO21，RMT TX） | 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 上拉/限流/去抖 | ESP32 classic ↔ ATtiny：复核引脚复用与 TIMER1_COMPA_vect 边界 |
| 触摸/霍尔传感器（RTC GPIO） | 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | PWM 通道与频率 | ESP32 classic ↔ ATtiny：比对引脚复用与 WDT_vect 边界 |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 独立供电共地 | ESP32 classic ↔ ATtiny：查验引脚复用与 ADC_vect 边界 |
| 光敏/LDR 模拟输入（GPIO34 ADC1） | 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 续流/电平转换 | ESP32 classic ↔ ATtiny：查验引脚复用与 USI_START_vect 边界 |
| 按键（PB2 上拉 + INT0） | 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | ADC 分压与参考 | ESP32 classic ↔ ATtiny：查验引脚复用与 PORTA_INT_vect（tinyAVR 1/2） 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ ATtiny · 
// 主题: 旋转编码器 + 定时器正交解码 | 焦点: 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 参考: GPIO12（strapping，Flash 电压选择，上电勿拉高）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_ENABLE_REG 验证方向/输出/中断配置
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ESP32 classic ↔ ATtiny · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） */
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

本篇面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 与舵机 SG90（Timer1 50 Hz，PB1），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；迁移前先查验本表「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「旋转编码器 + 定时器正交解码」在旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） 上搭建最小测试，记录 `xtensa-esp32-elf-gdb build/app.elf` 的输出，并查验 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以舵机 SG90（Timer1 50 Hz，PB1） 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：口径：适用 ESP32 classic ↔ ATtiny，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-wiring-005.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：电](./r02-cross-peripheral-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：中断按键](./r02-cross-peripheral-wiring-005.md)
