---
title: "跨平台移植指南+验证清单 API 对照速查表：调试/回溯信息（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单 API 对照速查表：调试/回溯信息；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单 API 对照速查表：调试/回溯信息（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试/回溯信息**：平台 A/寄存器：`ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace`；平台 B/SDK：`统一抽象 fault_dump() 输出 PC/LR/栈回溯到日志`；差异/注意：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash。
2. **PWM 输出** — 平台 A/寄存器写法：ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs；平台 B/SDK 写法：统一抽象 pwm_set(pin, freq, duty)；迁移边界：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突；注意初始化顺序/时钟与错误返回。
3. **看门狗配置/喂狗**：平台 A/寄存器 → ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK → 统一抽象 wdt_start(timeout)/wdt_kick；关键差异：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；封装时保留统一错误码与超时。
4. **文件系统/配置存储**：平台 A/寄存器：`各平台 FatFs/LittleFS/SPIFFS/Linux 文件系统；ESP32 partition；STM32 SD/Flash；RP2040 Flash/SD；Zephyr LittleFS；AVR/8051/MSP430 简单 EEPROM/FRAM 或外挂；Linux ext4/vfat`；平台 B/SDK：`统一抽象 fs_mount/fs_read/fs_write/fs_sync`；差异/注意：FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用。
5. **DMA 传输** — 平台 A/寄存器写法：ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动；平台 B/SDK 写法：统一抽象 dma_start(periph, buf, len, cb)；迁移边界：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量；注意初始化顺序/时钟与错误返回。
6. **I2C 读写**：平台 A/寄存器 → ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2；平台 B/SDK → 统一抽象 i2c_write(addr, reg, data)/i2c_read；关键差异：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK；封装时保留统一错误码与超时。
7. **文件系统/存储卡**：平台 A/寄存器：`ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT`；平台 B/SDK：`统一抽象 fs_mount/read/write`；差异/注意：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
8. **日志/调试输出** — 平台 A/寄存器写法：ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog；平台 B/SDK 写法：统一抽象 log(level, fmt, ...) + 后端可切换；迁移边界：日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器；注意初始化顺序/时钟与错误返回。
9. **定时器/延时**：平台 A/寄存器 → ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep；平台 B/SDK → 统一抽象 delay_ms/timer_periodic_set；关键差异：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源；封装时保留统一错误码与超时。
10. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器：`各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev`；平台 B/SDK：`统一抽象 sensor_read_reg/write_reg + 校准`；差异/注意：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理。
11. **PWM 电机/舵机控制** — 平台 A/寄存器写法：ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT；平台 B/SDK 写法：统一抽象 motor_set(left, right)/servo_set(angle)；迁移边界：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡；注意初始化顺序/时钟与错误返回。
12. **中断安全队列/缓冲区**：平台 A/寄存器 → ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK → 统一抽象 ringbuf_push/pop（ISR 安全）；关键差异：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 调试/回溯信息 | ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace | 统一抽象 fault_dump 输出 PC/LR/栈回溯到日志 | 保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash |
| PWM 输出 | ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs | 统一抽象 pwm_set(pin, freq, duty) | 频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突 |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| 文件系统/配置存储 | 各平台 FatFs/LittleFS/SPIFFS/Linux 文件系统；ESP32 partition；STM32 SD/Flash；RP2040 Flash/SD；Zephyr LittleFS；AVR/8051/MSP430 简单 EEPROM/FRAM 或外挂；Linux ext4/vfat | 统一抽象 fs_mount/fs_read/fs_write/fs_sync | FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用 |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |
| I2C 读写 | ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2 | 统一抽象 i2c_write(addr, reg, data)/i2c_read | 上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：调试/回溯信息
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台移植指南+验证清单「调试/回溯信息」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash。
- 边界条件：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「调试/回溯信息」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试/回溯信息」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-porting-api-006](./r01-cross-porting-api-006.md)

---

**上一篇**：[跨平台移植指南+验证清单 API 对照速查表：定时器/延时（ESP32 ↔ STM32 / RP](./r01-cross-porting-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单 API 对照速查表：CRC/校验计算（ESP32 ↔ STM32 /](./r01-cross-porting-api-003.md)
