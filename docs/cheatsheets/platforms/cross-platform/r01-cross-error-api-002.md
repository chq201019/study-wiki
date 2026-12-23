---
title: "跨平台错误码对照 API 对照速查表：中断安全队列/缓冲区（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照 API 对照速查表：中断安全队列/缓冲区；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照 API 对照速查表：中断安全队列/缓冲区（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断安全队列/缓冲区**：平台 A/寄存器：`ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd`；平台 B/SDK：`统一抽象 ringbuf_push/pop（ISR 安全）`；差异/注意：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步。
2. **看门狗/复位原因查询** — 平台 A/寄存器写法：ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK 写法：统一抽象 reset_reason -> enum；迁移边界：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；注意初始化顺序/时钟与错误返回。
3. **固件升级/回滚接口**：平台 A/寄存器 → ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate；平台 B/SDK → 统一抽象 ota_begin/write/finish/confirm/rollback；关键差异：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚；封装时保留统一错误码与超时。
4. **BLE/Wi-Fi 协议栈**：平台 A/寄存器：`ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）`；平台 B/SDK：`统一抽象应用层协议/GATT/网络接口`；差异/注意：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
5. **固件升级 OTA/DFU** — 平台 A/寄存器写法：ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt；平台 B/SDK 写法：统一抽象 upgrade_begin/write/commit + 版本/签名/回滚；迁移边界：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移；注意初始化顺序/时钟与错误返回。
6. **CAN 帧发送/接收**：平台 A/寄存器 → ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN；平台 B/SDK → 统一抽象 can_send(id, data, len)/can_recv；关键差异：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V；封装时保留统一错误码与超时。
7. **日志/调试输出**：平台 A/寄存器：`ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog`；平台 B/SDK：`统一抽象 log(level, fmt, ...) + 后端可切换`；差异/注意：日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器。
8. **UART 收发** — 平台 A/寄存器写法：ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial；平台 B/SDK 写法：统一抽象 uart_init(baud)/write/read；迁移边界：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用；注意初始化顺序/时钟与错误返回。
9. **GPIO 输入/上下拉**：平台 A/寄存器 → ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias；平台 B/SDK → 统一抽象 pin_read/pin_set_pull；关键差异：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注；封装时保留统一错误码与超时。
10. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器：`各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev`；平台 B/SDK：`统一抽象 sensor_read_reg/write_reg + 校准`；差异/注意：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理。
11. **看门狗** — 平台 A/寄存器写法：ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog；平台 B/SDK 写法：统一抽象 wdt_init(timeout)/wdt_feed；迁移边界：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数；注意初始化顺序/时钟与错误返回。
12. **文件系统/配置存储**：平台 A/寄存器 → 各平台 FatFs/LittleFS/SPIFFS/Linux 文件系统；ESP32 partition；STM32 SD/Flash；RP2040 Flash/SD；Zephyr LittleFS；AVR/8051/MSP430 简单 EEPROM/FRAM 或外挂；Linux ext4/vfat；平台 B/SDK → 统一抽象 fs_mount/fs_read/fs_write/fs_sync；关键差异：FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 中断安全队列/缓冲区 | ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd | 统一抽象 ringbuf_push/pop（ISR 安全） | 单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步 |
| 看门狗/复位原因查询 | ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志 | 统一抽象 reset_reason -> enum | 复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数 |
| 固件升级/回滚接口 | ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate | 统一抽象 ota_begin/write/finish/confirm/rollback | 镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚 |
| BLE/Wi-Fi 协议栈 | ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05） | 统一抽象应用层协议/GATT/网络接口 | 射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制 |
| 固件升级 OTA/DFU | ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt | 统一抽象 upgrade_begin/write/commit + 版本/签名/回滚 | 双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移 |
| CAN 帧发送/接收 | ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN | 统一抽象 can_send(id, data, len)/can_recv | 经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：中断安全队列/缓冲区
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台错误码对照的「中断安全队列/缓冲区」问题时，先对照本表确认 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步。
- 边界条件：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「中断安全队列/缓冲区」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「中断安全队列/缓冲区」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-error-api-003](./r01-cross-error-api-003.md)

---

**上一篇**：[跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / R](./r01-cross-error-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序（ESP32 / STM32 /](./r01-cross-error-api-003.md)
