---
title: "跨平台 API 对照 API 对照速查表：定时/日历 RTC（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照 API 对照速查表：定时/日历 RTC；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照 API 对照速查表：定时/日历 RTC（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时/日历 RTC**：平台 A/寄存器：`ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP`；平台 B/SDK：`统一抽象 rtc_set/get + 定时唤醒`；差异/注意：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
2. **CRC/校验计算** — 平台 A/寄存器写法：ESP32: esp_crc16_le/esp_crc32_le；STM32: 硬件 CRC 外设/HAL_CRC_Calculate；RP2040: 软件/ROM 函数；Zephyr: crc16/crc32；AVR/8051/MSP430: 软件查表/库；Linux: zlib/crc32；平台 B/SDK 写法：统一抽象 crc16(data)/crc32(data)；迁移边界：初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验；注意初始化顺序/时钟与错误返回。
3. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
4. **随机数/加密哈希**：平台 A/寄存器：`ESP32: esp_random()/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom()/OpenSSL`；平台 B/SDK：`统一抽象 rand_bytes()/sha256()`；差异/注意：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选。
5. **日志/调试输出** — 平台 A/寄存器写法：ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK 写法：统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；迁移边界：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；注意初始化顺序/时钟与错误返回。
6. **PWM 输出**：平台 A/寄存器 → ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs；平台 B/SDK → 统一抽象 pwm_set(pin, freq, duty)；关键差异：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突；封装时保留统一错误码与超时。
7. **RTC 时间设置/读取**：平台 A/寄存器：`ESP32: settimeofday()/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock`；平台 B/SDK：`统一抽象 rtc_set_epoch/rtc_get_epoch`；差异/注意：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
8. **USB 设备初始化/收发** — 平台 A/寄存器写法：ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb；平台 B/SDK 写法：统一抽象 cdc_write/cdc_read + 描述符；迁移边界：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控；注意初始化顺序/时钟与错误返回。
9. **UART 收发**：平台 A/寄存器 → ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial；平台 B/SDK → 统一抽象 uart_init(baud)/write/read；关键差异：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用；封装时保留统一错误码与超时。
10. **GPIO 延时/微秒级时序**：平台 A/寄存器：`ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时）`；平台 B/SDK：`统一抽象 delay_us(us)（注意编译期/运行时差异）`；差异/注意：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时。
11. **GPIO 输出（跨平台 API 映射）** — 平台 A/寄存器写法：ESP-IDF: gpio_set_level；STM32 HAL: HAL_GPIO_WritePin；RP2040: gpio_put；nRF Zephyr: gpio_pin_set_dt；AVR: PORTx/Arduino digitalWrite；8051: Px 位；MSP430: PxOUT；Linux: libgpiod gpioset；平台 B/SDK 写法：另一平台对照实现见左；统一抽象建议 pin_write(pin, level)；迁移边界：注意上电默认电平/输出模式/驱动能力；5V 平台与 3.3V 平台电平转换；原子操作/中断安全；注意初始化顺序/时钟与错误返回。
12. **低功耗进入/唤醒配置**：平台 A/寄存器 → ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake；平台 B/SDK → 统一抽象 sleep_enter(mode, wakeup_ms/pin)；关键差异：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 定时/日历 RTC | ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP | 统一抽象 rtc_set/get + 定时唤醒 | RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步 |
| CRC/校验计算 | ESP32: esp_crc16_le/esp_crc32_le；STM32: 硬件 CRC 外设/HAL_CRC_Calculate；RP2040: 软件/ROM 函数；Zephyr: crc16/crc32；AVR/8051/MSP430: 软件查表/库；Linux: zlib/crc32 | 统一抽象 crc16(data)/crc32(data) | 初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验 |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |
| 随机数/加密哈希 | ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL | 统一抽象 rand_bytes/sha256 | 安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选 |
| 日志/调试输出 | ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg | 统一抽象 log_info/warn/error + 后端（UART/RTT/USB） | 日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别 |
| PWM 输出 | ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs | 统一抽象 pwm_set(pin, freq, duty) | 频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：定时/日历 RTC
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台 API 对照的「定时/日历 RTC」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
- 边界条件：初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「定时/日历 RTC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时/日历 RTC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-api-api-004](./r01-cross-api-api-004.md)

---

**上一篇**：[跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4](./r01-cross-api-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4](./r01-cross-api-api-009.md)
