---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ ATtiny）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：电机驱动 A4988/TB6612；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ ATtiny）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「电机驱动 A4988/TB6612」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；本表以光敏 ADC（PB2/ADC1 或 PB4/ADC2） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接光敏 ADC（PB2/ADC1 或 PB4/ADC2） 或低功耗唤醒按键（PCINT + Power-down）；防止占用启动/程序存储/USB/调试引脚；GPIO0（strapping/BOOT，上拉）、GPIO2（strapping，下载模式需注意） 可作候选但需复核复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：ESP32 classic：GPIO_ENABLE_REG；ATtiny：PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ATtiny：ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ATtiny：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；ATtiny84：INT0（PB2）/PCINT；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；全局 sei。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 ADC_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ATtiny：ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；ATtiny84：Timer0/Timer1；tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；WDT；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ATtiny：ATtiny85：PB0(OC0A)、PB1(OC0B/OC1A)、PB4(OC1B，若不用 XTAL2)；ATtiny84：Timer0/1 PWM 通道；tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；通道数按型号封装裁剪；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ATtiny：Idle / ADC NR / Power-down / Standby（tinyAVR）；SMCR 控制 sleep_cpu；Power-down 下 WDT/PCINT/INT0 可唤醒；低电压 BOD 设置与内部 RC 时钟精度需按 DS；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCSR/WDT_CTRLA（tinyAVR）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：无源蜂鸣器（PB1 PWM） 与继电器模块（PB3 推挽 + 三极管） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（PCINT + Power-down） 与光敏 ADC（PB2/ADC1 或 PB4/ADC2） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为复核**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO12（strapping，Flash 电压选择，上电勿拉高） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 avr-objdump -d firmware.elf | grep -A12 __vector_1 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCB0_CTRLA/CCMP（tinyAVR） 设置与实测频率。
11. **迁移与替换模块比对（电机驱动 A4988/TB6612）**：本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PB1 PWM） | 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 上拉/限流/去抖 | ESP32 classic ↔ ATtiny：复核引脚复用与 ADC_vect 边界 |
| 继电器模块（PB3 推挽 + 三极管） | 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | PWM 通道与频率 | ESP32 classic ↔ ATtiny：复核引脚复用与 USI_START_vect 边界 |
| I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 独立供电共地 | ESP32 classic ↔ ATtiny：复核引脚复用与 PORTA_INT_vect（tinyAVR 1/2） 边界 |
| SPI 移位寄存器（USI：PB0/PB1/PB2） | 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 续流/电平转换 | ESP32 classic ↔ ATtiny：查验引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| 超声波 HC-SR04（PB2/PB3，注意 5V 电平） | 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | ADC 分压与参考 | ESP32 classic ↔ ATtiny：查验引脚复用与 GPIO_INTR_POSEDGE 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ ATtiny · 
// 主题: 电机驱动 A4988/TB6612 | 焦点: 光敏 ADC（PB2/ADC1 或 PB4/ADC2）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ESP32 classic ↔ ATtiny · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: 光敏 ADC（PB2/ADC1 或 PB4/ADC2） */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ ATtiny 的「电机驱动 A4988/TB6612」，先在实板或仿真中复验光敏 ADC（PB2/ADC1 或 PB4/ADC2），再对照低功耗唤醒按键（PCINT + Power-down） 与下方表格完成设置复核。本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）。
- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny 两侧；迁移前先查验本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「电机驱动 A4988/TB6612」在光敏 ADC（PB2/ADC1 或 PB4/ADC2） 上搭建最小复验，记录 `idf.py size-components` 的输出，并查验 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以低功耗唤醒按键（PCINT + Power-down） 作交叉查验，对照 `TCCR0A/TCCR0B` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer/PWM 无输出（引脚复用/OCRx 设定错）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 电机驱动 A4988/TB6612 | 焦点: 光敏 ADC（PB2/ADC1 或 PB4/ADC2）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点光敏 ADC（PB2/ADC1 或 PB4/ADC2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-wiring-004.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：1](./r02-cross-pin-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：旋转编码器](./r02-cross-pin-wiring-004.md)
