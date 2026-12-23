---
title: "跨平台 API 对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照 API 对照速查表：固件升级/回滚接口；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件升级/回滚接口**：平台 A/寄存器：`ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate`；平台 B/SDK：`统一抽象 ota_begin/write/finish/confirm/rollback`；差异/注意：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚。
2. **日志/调试输出** — 平台 A/寄存器写法：ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK 写法：统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；迁移边界：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；注意初始化顺序/时钟与错误返回。
3. **Flash/NVS 存储**：平台 A/寄存器 → ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统；平台 B/SDK → 统一抽象 kv_set/kv_get 或块存储接口；关键差异：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU；封装时保留统一错误码与超时。
4. **GPIO 输入/上下拉**：平台 A/寄存器：`ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias`；平台 B/SDK：`统一抽象 pin_read/pin_set_pull`；差异/注意：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注。
5. **I2C 读写** — 平台 A/寄存器写法：ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2；平台 B/SDK 写法：统一抽象 i2c_write(addr, reg, data)/i2c_read；迁移边界：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK；注意初始化顺序/时钟与错误返回。
6. **DMA 传输**：平台 A/寄存器 → ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动；平台 B/SDK → 统一抽象 dma_start(periph, buf, len, cb)；关键差异：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量；封装时保留统一错误码与超时。
7. **GPIO 中断**：平台 A/寄存器：`ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events`；平台 B/SDK：`统一抽象 pin_enable_irq(edge, cb)`；差异/注意：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖。
8. **时钟/系统频率查询** — 平台 A/寄存器写法：ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK 写法：STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；迁移边界：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；注意初始化顺序/时钟与错误返回。
9. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
10. **低功耗进入/唤醒配置**：平台 A/寄存器：`ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake`；平台 B/SDK：`统一抽象 sleep_enter(mode, wakeup_ms/pin)`；差异/注意：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流。
11. **调试/断点/GDB** — 平台 A/寄存器写法：ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump；平台 B/SDK 写法：统一抽象符号/断点/内存查看/回溯；迁移边界：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助；注意初始化顺序/时钟与错误返回。
12. **RTC 时间设置/读取**：平台 A/寄存器 → ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock；平台 B/SDK → 统一抽象 rtc_set_epoch/rtc_get_epoch；关键差异：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 固件升级/回滚接口 | ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate | 统一抽象 ota_begin/write/finish/confirm/rollback | 镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚 |
| 日志/调试输出 | ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg | 统一抽象 log_info/warn/error + 后端（UART/RTT/USB） | 日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别 |
| Flash/NVS 存储 | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统 | 统一抽象 kv_set/kv_get 或块存储接口 | 擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU |
| GPIO 输入/上下拉 | ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias | 统一抽象 pin_read/pin_set_pull | 仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注 |
| I2C 读写 | ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2 | 统一抽象 i2c_write(addr, reg, data)/i2c_read | 上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：固件升级/回滚接口
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台 API 对照项目评审时，可按「固件升级/回滚接口」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚。
- 边界条件：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「固件升级/回滚接口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件升级/回滚接口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-api-api-003](./r01-cross-api-api-003.md)

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 /](./r01-cross-api-api-002.md)
