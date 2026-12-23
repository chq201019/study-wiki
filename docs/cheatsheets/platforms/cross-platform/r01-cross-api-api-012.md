---
title: "跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照 API 对照速查表：看门狗配置/喂狗；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗配置/喂狗**：平台 A/寄存器：`ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl`；平台 B/SDK：`统一抽象 wdt_start(timeout)/wdt_kick()`；差异/注意：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
2. **BLE/Wi-Fi 协议栈** — 平台 A/寄存器写法：ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）；平台 B/SDK 写法：统一抽象应用层协议/GATT/网络接口；迁移边界：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制；注意初始化顺序/时钟与错误返回。
3. **USB 设备初始化/收发**：平台 A/寄存器 → ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb；平台 B/SDK → 统一抽象 cdc_write/cdc_read + 描述符；关键差异：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控；封装时保留统一错误码与超时。
4. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器：`各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev`；平台 B/SDK：`统一抽象 sensor_read_reg/write_reg + 校准`；差异/注意：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理。
5. **中断安全队列/缓冲区** — 平台 A/寄存器写法：ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK 写法：统一抽象 ringbuf_push/pop（ISR 安全）；迁移边界：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；注意初始化顺序/时钟与错误返回。
6. **低功耗/睡眠**：平台 A/寄存器 → ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM；平台 B/SDK → 统一抽象 enter_sleep(mode, wake_sources)；关键差异：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响；封装时保留统一错误码与超时。
7. **低功耗进入/唤醒配置**：平台 A/寄存器：`ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake`；平台 B/SDK：`统一抽象 sleep_enter(mode, wakeup_ms/pin)`；差异/注意：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流。
8. **定时器周期配置** — 平台 A/寄存器写法：ESP32: gptimer_new_timer/gptimer_set_alarm_action；STM32: HAL_TIM_Base_Init/PSC/ARR；RP2040: add_repeating_timer_ms；Zephyr: k_timer_start；AVR: TCCR/OCR；8051: TMOD/TH/TL；MSP430: TAxCTL/CCR0；Linux: timerfd_settime；平台 B/SDK 写法：统一抽象 timer_start(period_ms, cb)；迁移边界：定时精度/抖动/分辨率；中断上下文；低功耗定时器；RTOS tick 冲突；注意初始化顺序/时钟与错误返回。
9. **I2C 读写**：平台 A/寄存器 → ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2；平台 B/SDK → 统一抽象 i2c_write(addr, reg, data)/i2c_read；关键差异：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK；封装时保留统一错误码与超时。
10. **看门狗/复位原因查询**：平台 A/寄存器：`ESP32: esp_reset_reason()；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志`；平台 B/SDK：`统一抽象 reset_reason() -> enum`；差异/注意：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数。
11. **ADC 采样** — 平台 A/寄存器写法：ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio；平台 B/SDK 写法：统一抽象 adc_read(channel) 返回电压/原始值；迁移边界：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲；注意初始化顺序/时钟与错误返回。
12. **RTC 时间设置/读取**：平台 A/寄存器 → ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock；平台 B/SDK → 统一抽象 rtc_set_epoch/rtc_get_epoch；关键差异：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| BLE/Wi-Fi 协议栈 | ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05） | 统一抽象应用层协议/GATT/网络接口 | 射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制 |
| USB 设备初始化/收发 | ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb | 统一抽象 cdc_write/cdc_read + 描述符 | USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控 |
| 传感器读取接口（I2C/SPI 通用） | 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev | 统一抽象 sensor_read_reg/write_reg + 校准 | 器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理 |
| 中断安全队列/缓冲区 | ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd | 统一抽象 ringbuf_push/pop（ISR 安全） | 单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步 |
| 低功耗/睡眠 | ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM | 统一抽象 enter_sleep(mode, wake_sources) | 模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：看门狗配置/喂狗
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台 API 对照的「看门狗配置/喂狗」往往牵涉时钟、复用与电平三处约束，ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
- 边界条件：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega2560 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「看门狗配置/喂狗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「看门狗配置/喂狗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-api-api-013](./r01-cross-api-api-013.md)

---

**上一篇**：[跨平台 API 对照 API 对照速查表：USB 设备初始化/收发（ESP32-S3 / STM](./r01-cross-api-api-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照 API 对照速查表：RTC 时间设置/读取（ESP32-S3 / STM3](./r01-cross-api-api-013.md)
