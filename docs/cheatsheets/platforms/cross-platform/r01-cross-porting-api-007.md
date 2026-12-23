---
title: "跨平台移植指南+验证清单 API 对照速查表：固件升级 OTA/DFU（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单 API 对照速查表：固件升级 OTA/DFU；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台移植指南+验证清单 API 对照速查表：固件升级 OTA/DFU（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件升级 OTA/DFU**：平台 A/寄存器：`ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt`；平台 B/SDK：`统一抽象 upgrade_begin/write/commit + 版本/签名/回滚`；差异/注意：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移。
2. **SPI 收发** — 平台 A/寄存器写法：ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK 写法：统一抽象 spi_transfer(tx, rx, len, cs)；迁移边界：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；注意初始化顺序/时钟与错误返回。
3. **PWM 输出**：平台 A/寄存器 → ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs；平台 B/SDK → 统一抽象 pwm_set(pin, freq, duty)；关键差异：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突；封装时保留统一错误码与超时。
4. **定时/日历 RTC**：平台 A/寄存器：`ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP`；平台 B/SDK：`统一抽象 rtc_set/get + 定时唤醒`；差异/注意：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
5. **低功耗/睡眠** — 平台 A/寄存器写法：ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM；平台 B/SDK 写法：统一抽象 enter_sleep(mode, wake_sources)；迁移边界：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响；注意初始化顺序/时钟与错误返回。
6. **看门狗配置/喂狗**：平台 A/寄存器 → ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK → 统一抽象 wdt_start(timeout)/wdt_kick；关键差异：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；封装时保留统一错误码与超时。
7. **多任务/并发（RTOS 或线程）**：平台 A/寄存器：`ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop`；平台 B/SDK：`统一抽象 task_create(entry, stack, prio)/mutex/lock`；差异/注意：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS。
8. **时钟/系统频率查询** — 平台 A/寄存器写法：ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK 写法：STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；迁移边界：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；注意初始化顺序/时钟与错误返回。
9. **中断控制器配置/优先级**：平台 A/寄存器 → ESP32: esp_intr_alloc（按版本）；STM32: HAL_NVIC_SetPriority/EnableIRQ；RP2040: NVIC_IPR/ISER + gpio irq；Zephyr: IRQ_CONNECT/irq_enable；AVR: sei/中断向量；8051: EA/IP；MSP430: GIE/中断向量；Linux: request_irq/irq_set_priority；平台 B/SDK → 统一抽象 irq_register(irq, priority, handler)；关键差异：共享中断；清标志；优先级分组/嵌套；ISR 中不可阻塞；RTOS 临界区/FromISR；封装时保留统一错误码与超时。
10. **BLE/Wi-Fi 协议栈**：平台 A/寄存器：`ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）`；平台 B/SDK：`统一抽象应用层协议/GATT/网络接口`；差异/注意：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
11. **USB 设备初始化/收发** — 平台 A/寄存器写法：ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb；平台 B/SDK 写法：统一抽象 cdc_write/cdc_read + 描述符；迁移边界：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控；注意初始化顺序/时钟与错误返回。
12. **定时器/延时**：平台 A/寄存器 → ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep；平台 B/SDK → 统一抽象 delay_ms/timer_periodic_set；关键差异：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 固件升级 OTA/DFU | ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt | 统一抽象 upgrade_begin/write/commit + 版本/签名/回滚 | 双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移 |
| SPI 收发 | ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl | 统一抽象 spi_transfer(tx, rx, len, cs) | CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试 |
| PWM 输出 | ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs | 统一抽象 pwm_set(pin, freq, duty) | 频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突 |
| 定时/日历 RTC | ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP | 统一抽象 rtc_set/get + 定时唤醒 | RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步 |
| 低功耗/睡眠 | ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM | 统一抽象 enter_sleep(mode, wake_sources) | 模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响 |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：固件升级 OTA/DFU
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台移植指南+验证清单的「固件升级 OTA/DFU」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移。
- 边界条件：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L0 迁到 MSP430G2 LaunchPad 时：先核对目标平台 Pin Definitions/设备树中与「固件升级 OTA/DFU」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件升级 OTA/DFU」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-porting-api-005](./r01-cross-porting-api-005.md)

---

**上一篇**：[跨平台移植指南+验证清单 API 对照速查表：PWM 电机/舵机控制（ESP32 ↔ STM32](./r01-cross-porting-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单 API 对照速查表：随机数/加密哈希（ESP32 ↔ STM32 /](./r01-cross-porting-api-008.md)
