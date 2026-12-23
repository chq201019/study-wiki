---
title: "跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 延时/微秒级时序**：平台 A/寄存器：`ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时）`；平台 B/SDK：`统一抽象 delay_us(us)（注意编译期/运行时差异）`；差异/注意：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时。
2. **SPI 收发** — 平台 A/寄存器写法：ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK 写法：统一抽象 spi_transfer(tx, rx, len, cs)；迁移边界：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；注意初始化顺序/时钟与错误返回。
3. **看门狗配置/喂狗**：平台 A/寄存器 → ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK → 统一抽象 wdt_start(timeout)/wdt_kick；关键差异：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；封装时保留统一错误码与超时。
4. **定时器/延时**：平台 A/寄存器：`ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep`；平台 B/SDK：`统一抽象 delay_ms/timer_periodic_set`；差异/注意：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源。
5. **PWM 输出** — 平台 A/寄存器写法：ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs；平台 B/SDK 写法：统一抽象 pwm_set(pin, freq, duty)；迁移边界：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突；注意初始化顺序/时钟与错误返回。
6. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器 → 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK → 统一抽象 sensor_read_reg/write_reg + 校准；关键差异：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；封装时保留统一错误码与超时。
7. **文件系统/存储卡**：平台 A/寄存器：`ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT`；平台 B/SDK：`统一抽象 fs_mount/read/write`；差异/注意：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
8. **时钟/系统频率查询** — 平台 A/寄存器写法：ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK 写法：STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；迁移边界：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；注意初始化顺序/时钟与错误返回。
9. **低功耗/睡眠**：平台 A/寄存器 → ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM；平台 B/SDK → 统一抽象 enter_sleep(mode, wake_sources)；关键差异：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响；封装时保留统一错误码与超时。
10. **中断安全队列/缓冲区**：平台 A/寄存器：`ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd`；平台 B/SDK：`统一抽象 ringbuf_push/pop（ISR 安全）`；差异/注意：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步。
11. **调试/断点/GDB** — 平台 A/寄存器写法：ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump；平台 B/SDK 写法：统一抽象符号/断点/内存查看/回溯；迁移边界：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助；注意初始化顺序/时钟与错误返回。
12. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 延时/微秒级时序 | ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时） | 统一抽象 delay_us(us)（注意编译期/运行时差异） | 编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时 |
| SPI 收发 | ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl | 统一抽象 spi_transfer(tx, rx, len, cs) | CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试 |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| 定时器/延时 | ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep | 统一抽象 delay_ms/timer_periodic_set | 阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源 |
| PWM 输出 | ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs | 统一抽象 pwm_set(pin, freq, duty) | 频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突 |
| 传感器读取接口（I2C/SPI 通用） | 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev | 统一抽象 sensor_read_reg/write_reg + 校准 | 器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：GPIO 延时/微秒级时序
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台错误码对照「GPIO 延时/微秒级时序」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时。
- 边界条件：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 延时/微秒级时序」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 延时/微秒级时序」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台错误码对照 API 对照速查表：中断安全队列/缓冲区（ESP32 / STM32 / RP](./r01-cross-error-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照 API 对照速查表：定时/日历 RTC（ESP32 / STM32 / RP2](./r01-cross-error-api-004.md)
