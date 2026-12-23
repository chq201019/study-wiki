---
title: "跨平台工具链命令 API 对照速查表：I2C 读写（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令 API 对照速查表：I2C 读写；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台工具链命令 API 对照速查表：I2C 读写（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 读写**：平台 A/寄存器：`ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2`；平台 B/SDK：`统一抽象 i2c_write(addr, reg, data)/i2c_read`；差异/注意：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK。
2. **看门狗配置/喂狗** — 平台 A/寄存器写法：ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK 写法：统一抽象 wdt_start(timeout)/wdt_kick；迁移边界：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；注意初始化顺序/时钟与错误返回。
3. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
4. **BLE/Wi-Fi 协议栈**：平台 A/寄存器：`ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）`；平台 B/SDK：`统一抽象应用层协议/GATT/网络接口`；差异/注意：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
5. **调试/回溯信息** — 平台 A/寄存器写法：ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace；平台 B/SDK 写法：统一抽象 fault_dump 输出 PC/LR/栈回溯到日志；迁移边界：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash；注意初始化顺序/时钟与错误返回。
6. **固件升级/回滚接口**：平台 A/寄存器 → ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate；平台 B/SDK → 统一抽象 ota_begin/write/finish/confirm/rollback；关键差异：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚；封装时保留统一错误码与超时。
7. **定时器/延时**：平台 A/寄存器：`ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep`；平台 B/SDK：`统一抽象 delay_ms/timer_periodic_set`；差异/注意：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源。
8. **中断安全队列/缓冲区** — 平台 A/寄存器写法：ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK 写法：统一抽象 ringbuf_push/pop（ISR 安全）；迁移边界：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；注意初始化顺序/时钟与错误返回。
9. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。
10. **RTC 时间设置/读取**：平台 A/寄存器：`ESP32: settimeofday()/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock`；平台 B/SDK：`统一抽象 rtc_set_epoch/rtc_get_epoch`；差异/注意：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
11. **GPIO 输入/上下拉** — 平台 A/寄存器写法：ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias；平台 B/SDK 写法：统一抽象 pin_read/pin_set_pull；迁移边界：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注；注意初始化顺序/时钟与错误返回。
12. **ADC 采样**：平台 A/寄存器 → ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio；平台 B/SDK → 统一抽象 adc_read(channel) 返回电压/原始值；关键差异：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| I2C 读写 | ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2 | 统一抽象 i2c_write(addr, reg, data)/i2c_read | 上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |
| BLE/Wi-Fi 协议栈 | ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05） | 统一抽象应用层协议/GATT/网络接口 | 射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制 |
| 调试/回溯信息 | ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace | 统一抽象 fault_dump 输出 PC/LR/栈回溯到日志 | 保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash |
| 固件升级/回滚接口 | ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate | 统一抽象 ota_begin/write/finish/confirm/rollback | 镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：I2C 读写
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 上落实「I2C 读写」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK。
- 边界条件：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「I2C 读写」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 读写」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-toolchain-api-003](./r01-cross-toolchain-api-003.md)

---

**上一篇**：[跨平台工具链命令 API 对照速查表：定时/日历 RTC（ESP-IDF / STM32Cube](./r01-cross-toolchain-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令 API 对照速查表：RTC 时间设置/读取（ESP-IDF / STM32Cu](./r01-cross-toolchain-api-009.md)
