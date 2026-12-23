---
title: "跨平台引脚复用与电气 API 对照速查表：看门狗（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气 API 对照速查表：看门狗；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台引脚复用与电气 API 对照速查表：看门狗（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗**：平台 A/寄存器：`ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog`；平台 B/SDK：`统一抽象 wdt_init(timeout)/wdt_feed()`；差异/注意：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数。
2. **SPI 收发** — 平台 A/寄存器写法：ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK 写法：统一抽象 spi_transfer(tx, rx, len, cs)；迁移边界：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；注意初始化顺序/时钟与错误返回。
3. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。
4. **看门狗配置/喂狗**：平台 A/寄存器：`ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl`；平台 B/SDK：`统一抽象 wdt_start(timeout)/wdt_kick()`；差异/注意：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
5. **固件升级/回滚接口** — 平台 A/寄存器写法：ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate；平台 B/SDK 写法：统一抽象 ota_begin/write/finish/confirm/rollback；迁移边界：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚；注意初始化顺序/时钟与错误返回。
6. **看门狗/复位原因查询**：平台 A/寄存器 → ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK → 统一抽象 reset_reason -> enum；关键差异：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；封装时保留统一错误码与超时。
7. **CRC/校验计算**：平台 A/寄存器：`ESP32: esp_crc16_le/esp_crc32_le；STM32: 硬件 CRC 外设/HAL_CRC_Calculate；RP2040: 软件/ROM 函数；Zephyr: crc16/crc32；AVR/8051/MSP430: 软件查表/库；Linux: zlib/crc32`；平台 B/SDK：`统一抽象 crc16(data)/crc32(data)`；差异/注意：初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验。
8. **调试/断点/GDB** — 平台 A/寄存器写法：ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump；平台 B/SDK 写法：统一抽象符号/断点/内存查看/回溯；迁移边界：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助；注意初始化顺序/时钟与错误返回。
9. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
10. **多任务/并发（RTOS 或线程）**：平台 A/寄存器：`ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop`；平台 B/SDK：`统一抽象 task_create(entry, stack, prio)/mutex/lock`；差异/注意：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS。
11. **低功耗进入/唤醒配置** — 平台 A/寄存器写法：ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake；平台 B/SDK 写法：统一抽象 sleep_enter(mode, wakeup_ms/pin)；迁移边界：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流；注意初始化顺序/时钟与错误返回。
12. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器 → 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK → 统一抽象 sensor_read_reg/write_reg + 校准；关键差异：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 看门狗 | ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog | 统一抽象 wdt_init(timeout)/wdt_feed | 上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数 |
| SPI 收发 | ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl | 统一抽象 spi_transfer(tx, rx, len, cs) | CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试 |
| GPIO 中断 | ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events | 统一抽象 pin_enable_irq(edge, cb) | 中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖 |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| 固件升级/回滚接口 | ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate | 统一抽象 ota_begin/write/finish/confirm/rollback | 镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚 |
| 看门狗/复位原因查询 | ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志 | 统一抽象 reset_reason -> enum | 复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：看门狗
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台引脚复用与电气的「看门狗」核对：先确认供电/共地与 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数。
- 边界条件：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「看门狗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「看门狗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-pin-api-005](./r01-cross-pin-api-005.md)

---

**上一篇**：[跨平台引脚复用与电气 API 对照速查表：GPIO 延时/微秒级时序（ESP32-S3 / ST](./r01-cross-pin-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气 API 对照速查表：Flash/NVS 存储（ESP32-S3 / STM](./r01-cross-pin-api-009.md)
