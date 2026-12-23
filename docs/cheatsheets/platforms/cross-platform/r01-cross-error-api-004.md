---
title: "跨平台错误码对照 API 对照速查表：定时/日历 RTC（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照 API 对照速查表：定时/日历 RTC；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台错误码对照 API 对照速查表：定时/日历 RTC（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时/日历 RTC**：平台 A/寄存器：`ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP`；平台 B/SDK：`统一抽象 rtc_set/get + 定时唤醒`；差异/注意：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
2. **OLED/TFT 显示驱动** — 平台 A/寄存器写法：ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI；平台 B/SDK 写法：统一抽象 display_init/draw_pixel/flush；迁移边界：SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平；注意初始化顺序/时钟与错误返回。
3. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。
4. **日志/调试输出**：平台 A/寄存器：`ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog`；平台 B/SDK：`统一抽象 log(level, fmt, ...) + 后端可切换`；差异/注意：日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器。
5. **RTC 时间设置/读取** — 平台 A/寄存器写法：ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock；平台 B/SDK 写法：统一抽象 rtc_set_epoch/rtc_get_epoch；迁移边界：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步；注意初始化顺序/时钟与错误返回。
6. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器 → 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK → 统一抽象 sensor_read_reg/write_reg + 校准；关键差异：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；封装时保留统一错误码与超时。
7. **随机数/加密哈希**：平台 A/寄存器：`ESP32: esp_random()/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom()/OpenSSL`；平台 B/SDK：`统一抽象 rand_bytes()/sha256()`；差异/注意：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选。
8. **调试/断点/GDB** — 平台 A/寄存器写法：ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump；平台 B/SDK 写法：统一抽象符号/断点/内存查看/回溯；迁移边界：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助；注意初始化顺序/时钟与错误返回。
9. **日志/调试输出**：平台 A/寄存器 → ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK → 统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；关键差异：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；封装时保留统一错误码与超时。
10. **中断控制器配置/优先级**：平台 A/寄存器：`ESP32: esp_intr_alloc（按版本）；STM32: HAL_NVIC_SetPriority/EnableIRQ；RP2040: NVIC_IPR/ISER + gpio irq；Zephyr: IRQ_CONNECT/irq_enable；AVR: sei/中断向量；8051: EA/IP；MSP430: GIE/中断向量；Linux: request_irq/irq_set_priority`；平台 B/SDK：`统一抽象 irq_register(irq, priority, handler)`；差异/注意：共享中断；清标志；优先级分组/嵌套；ISR 中不可阻塞；RTOS 临界区/FromISR。
11. **中断安全队列/缓冲区** — 平台 A/寄存器写法：ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK 写法：统一抽象 ringbuf_push/pop（ISR 安全）；迁移边界：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；注意初始化顺序/时钟与错误返回。
12. **调试/回溯信息**：平台 A/寄存器 → ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace；平台 B/SDK → 统一抽象 fault_dump 输出 PC/LR/栈回溯到日志；关键差异：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 定时/日历 RTC | ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP | 统一抽象 rtc_set/get + 定时唤醒 | RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步 |
| OLED/TFT 显示驱动 | ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI | 统一抽象 display_init/draw_pixel/flush | SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平 |
| GPIO 中断 | ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events | 统一抽象 pin_enable_irq(edge, cb) | 中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖 |
| 日志/调试输出 | ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog | 统一抽象 log(level, fmt, ...) + 后端可切换 | 日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器 |
| RTC 时间设置/读取 | ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock | 统一抽象 rtc_set_epoch/rtc_get_epoch | 时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步 |
| 传感器读取接口（I2C/SPI 通用） | 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev | 统一抽象 sensor_read_reg/write_reg + 校准 | 器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：定时/日历 RTC
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台错误码对照的「定时/日历 RTC」往往牵涉时钟、复用与电平三处约束，ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
- 边界条件：SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「定时/日历 RTC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时/日历 RTC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-error-api-007](./r01-cross-error-api-007.md)

---

**上一篇**：[跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序（ESP32 / STM32 /](./r01-cross-error-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / R](./r01-cross-error-api-005.md)
