---
title: "跨平台错误码对照 API 对照速查表：固件升级 OTA/DFU（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照 API 对照速查表：固件升级 OTA/DFU；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照 API 对照速查表：固件升级 OTA/DFU（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件升级 OTA/DFU**：平台 A/寄存器：`ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt`；平台 B/SDK：`统一抽象 upgrade_begin/write/commit + 版本/签名/回滚`；差异/注意：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移。
2. **看门狗** — 平台 A/寄存器写法：ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog；平台 B/SDK 写法：统一抽象 wdt_init(timeout)/wdt_feed；迁移边界：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数；注意初始化顺序/时钟与错误返回。
3. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
4. **RTC 时间设置/读取**：平台 A/寄存器：`ESP32: settimeofday()/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock`；平台 B/SDK：`统一抽象 rtc_set_epoch/rtc_get_epoch`；差异/注意：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
5. **低功耗/睡眠** — 平台 A/寄存器写法：ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM；平台 B/SDK 写法：统一抽象 enter_sleep(mode, wake_sources)；迁移边界：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响；注意初始化顺序/时钟与错误返回。
6. **时钟/系统频率查询**：平台 A/寄存器 → ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK → STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；关键差异：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；封装时保留统一错误码与超时。
7. **低功耗进入/唤醒配置**：平台 A/寄存器：`ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake`；平台 B/SDK：`统一抽象 sleep_enter(mode, wakeup_ms/pin)`；差异/注意：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流。
8. **日志/调试输出** — 平台 A/寄存器写法：ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK 写法：统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；迁移边界：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；注意初始化顺序/时钟与错误返回。
9. **看门狗配置/喂狗**：平台 A/寄存器 → ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK → 统一抽象 wdt_start(timeout)/wdt_kick；关键差异：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；封装时保留统一错误码与超时。
10. **ADC 采样**：平台 A/寄存器：`ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio`；平台 B/SDK：`统一抽象 adc_read(channel) 返回电压/原始值`；差异/注意：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲。
11. **GPIO 中断** — 平台 A/寄存器写法：ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK 写法：统一抽象 pin_enable_irq(edge, cb)；迁移边界：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；注意初始化顺序/时钟与错误返回。
12. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器 → 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK → 统一抽象 sensor_read_reg/write_reg + 校准；关键差异：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 固件升级 OTA/DFU | ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt | 统一抽象 upgrade_begin/write/commit + 版本/签名/回滚 | 双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移 |
| 看门狗 | ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog | 统一抽象 wdt_init(timeout)/wdt_feed | 上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数 |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |
| RTC 时间设置/读取 | ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock | 统一抽象 rtc_set_epoch/rtc_get_epoch | 时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步 |
| 低功耗/睡眠 | ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM | 统一抽象 enter_sleep(mode, wake_sources) | 模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响 |
| 时钟/系统频率查询 | ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get | STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq | 时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：固件升级 OTA/DFU
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台错误码对照的「固件升级 OTA/DFU」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移。
- 边界条件：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「固件升级 OTA/DFU」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件升级 OTA/DFU」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-error-api-005](./r01-cross-error-api-005.md)

---

**上一篇**：[跨平台错误码对照 API 对照速查表：RTC 时间设置/读取（ESP32 / STM32 / R](./r01-cross-error-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照 API 对照速查表：CAN 帧发送/接收（ESP32 / STM32 / RP](./r01-cross-error-api-009.md)
