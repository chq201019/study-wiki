---
title: "跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 电机/舵机控制**：平台 A/寄存器：`ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT`；平台 B/SDK：`统一抽象 motor_set(left, right)/servo_set(angle)`；差异/注意：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡。
2. **传感器读取接口（I2C/SPI 通用）** — 平台 A/寄存器写法：各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK 写法：统一抽象 sensor_read_reg/write_reg + 校准；迁移边界：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；注意初始化顺序/时钟与错误返回。
3. **多任务/并发（RTOS 或线程）**：平台 A/寄存器 → ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop；平台 B/SDK → 统一抽象 task_create(entry, stack, prio)/mutex/lock；关键差异：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS；封装时保留统一错误码与超时。
4. **时钟/系统频率查询**：平台 A/寄存器：`ESP32: esp_clk_cpu_freq()/rtc_clk_cpu_freq_get()`；平台 B/SDK：`STM32: HAL_RCC_GetSysClockFreq()/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate()/cpufreq`；差异/注意：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算。
5. **定时器/延时** — 平台 A/寄存器写法：ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep；平台 B/SDK 写法：统一抽象 delay_ms/timer_periodic_set；迁移边界：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源；注意初始化顺序/时钟与错误返回。
6. **日志/调试输出**：平台 A/寄存器 → ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK → 统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；关键差异：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；封装时保留统一错误码与超时。
7. **Flash/NVS 存储**：平台 A/寄存器：`ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统`；平台 B/SDK：`统一抽象 kv_set/kv_get 或块存储接口`；差异/注意：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU。
8. **定时/日历 RTC** — 平台 A/寄存器写法：ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP；平台 B/SDK 写法：统一抽象 rtc_set/get + 定时唤醒；迁移边界：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步；注意初始化顺序/时钟与错误返回。
9. **RTC 时间设置/读取**：平台 A/寄存器 → ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock；平台 B/SDK → 统一抽象 rtc_set_epoch/rtc_get_epoch；关键差异：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步；封装时保留统一错误码与超时。
10. **USB 设备初始化/收发**：平台 A/寄存器：`ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb`；平台 B/SDK：`统一抽象 cdc_write/cdc_read + 描述符`；差异/注意：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控。
11. **SPI 收发** — 平台 A/寄存器写法：ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK 写法：统一抽象 spi_transfer(tx, rx, len, cs)；迁移边界：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；注意初始化顺序/时钟与错误返回。
12. **调试/断点/GDB**：平台 A/寄存器 → ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump；平台 B/SDK → 统一抽象符号/断点/内存查看/回溯；关键差异：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| PWM 电机/舵机控制 | ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT | 统一抽象 motor_set(left, right)/servo_set(angle) | PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡 |
| 传感器读取接口（I2C/SPI 通用） | 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev | 统一抽象 sensor_read_reg/write_reg + 校准 | 器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理 |
| 多任务/并发（RTOS 或线程） | ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop | 统一抽象 task_create(entry, stack, prio)/mutex/lock | 栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS |
| 时钟/系统频率查询 | ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get | STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq | 时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算 |
| 定时器/延时 | ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep | 统一抽象 delay_ms/timer_periodic_set | 阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源 |
| 日志/调试输出 | ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg | 统一抽象 log_info/warn/error + 后端（UART/RTT/USB） | 日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：PWM 电机/舵机控制
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台错误码对照的「PWM 电机/舵机控制」核对：先确认供电/共地与 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡。
- 边界条件：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PWM 电机/舵机控制」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 电机/舵机控制」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-error-api-009](./r01-cross-error-api-009.md)

---

**上一篇**：[跨平台错误码对照 API 对照速查表：定时/日历 RTC（ESP32 / STM32 / RP2](./r01-cross-error-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照 API 对照速查表：ADC 采样（ESP32 / STM32 / RP2040](./r01-cross-error-api-006.md)
