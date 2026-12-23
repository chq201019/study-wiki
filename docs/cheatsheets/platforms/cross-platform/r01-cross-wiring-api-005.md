---
title: "跨平台模块接线 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线 API 对照速查表：随机数/加密哈希；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台模块接线 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 / 各平台 SDK I2C/SPI/UART/ADC API"
sources:
  - "模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）"
  - "各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）"
  - "SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图"
  - "跨平台模块接线 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台模块接线 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **随机数/加密哈希**：平台 A/寄存器：`ESP32: esp_random()/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom()/OpenSSL`；平台 B/SDK：`统一抽象 rand_bytes()/sha256()`；差异/注意：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选。
2. **看门狗** — 平台 A/寄存器写法：ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog；平台 B/SDK 写法：统一抽象 wdt_init(timeout)/wdt_feed；迁移边界：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数；注意初始化顺序/时钟与错误返回。
3. **看门狗/复位原因查询**：平台 A/寄存器 → ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK → 统一抽象 reset_reason -> enum；关键差异：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；封装时保留统一错误码与超时。
4. **PWM 电机/舵机控制**：平台 A/寄存器：`ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT`；平台 B/SDK：`统一抽象 motor_set(left, right)/servo_set(angle)`；差异/注意：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡。
5. **Flash/NVS 存储** — 平台 A/寄存器写法：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统；平台 B/SDK 写法：统一抽象 kv_set/kv_get 或块存储接口；迁移边界：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU；注意初始化顺序/时钟与错误返回。
6. **日志/调试输出**：平台 A/寄存器 → ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK → 统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；关键差异：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；封装时保留统一错误码与超时。
7. **看门狗配置/喂狗**：平台 A/寄存器：`ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl`；平台 B/SDK：`统一抽象 wdt_start(timeout)/wdt_kick()`；差异/注意：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
8. **UART 收发** — 平台 A/寄存器写法：ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial；平台 B/SDK 写法：统一抽象 uart_init(baud)/write/read；迁移边界：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用；注意初始化顺序/时钟与错误返回。
9. **GPIO 延时/微秒级时序**：平台 A/寄存器 → ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时）；平台 B/SDK → 统一抽象 delay_us(us)（注意编译期/运行时差异）；关键差异：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时；封装时保留统一错误码与超时。
10. **BLE/Wi-Fi 协议栈**：平台 A/寄存器：`ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）`；平台 B/SDK：`统一抽象应用层协议/GATT/网络接口`；差异/注意：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
11. **低功耗进入/唤醒配置** — 平台 A/寄存器写法：ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake；平台 B/SDK 写法：统一抽象 sleep_enter(mode, wakeup_ms/pin)；迁移边界：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流；注意初始化顺序/时钟与错误返回。
12. **中断安全队列/缓冲区**：平台 A/寄存器 → ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK → 统一抽象 ringbuf_push/pop（ISR 安全）；关键差异：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 随机数/加密哈希 | ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL | 统一抽象 rand_bytes/sha256 | 安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选 |
| 看门狗 | ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog | 统一抽象 wdt_init(timeout)/wdt_feed | 上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数 |
| 看门狗/复位原因查询 | ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志 | 统一抽象 reset_reason -> enum | 复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数 |
| PWM 电机/舵机控制 | ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT | 统一抽象 motor_set(left, right)/servo_set(angle) | PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡 |
| Flash/NVS 存储 | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统 | 统一抽象 kv_set/kv_get 或块存储接口 | 擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU |
| 日志/调试输出 | ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg | 统一抽象 log_info/warn/error + 后端（UART/RTT/USB） | 日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：随机数/加密哈希
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台模块接线「随机数/加密哈希」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选。
- 边界条件：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「随机数/加密哈希」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「随机数/加密哈希」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）
- SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图
- 跨平台模块接线官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-wiring-api-006](./r01-cross-wiring-api-006.md)

---

**上一篇**：[跨平台模块接线 API 对照速查表：UART 收发（ESP32-S3 / STM32F4 / R](./r01-cross-wiring-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4](./r01-cross-wiring-api-006.md)
