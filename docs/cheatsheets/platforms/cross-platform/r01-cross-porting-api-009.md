---
title: "跨平台移植指南+验证清单 API 对照速查表：UART 收发（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单 API 对照速查表：UART 收发；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单 API 对照速查表：UART 收发（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
2. **USB 设备初始化/收发** — 平台 A/寄存器写法：ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb；平台 B/SDK 写法：统一抽象 cdc_write/cdc_read + 描述符；迁移边界：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控；注意初始化顺序/时钟与错误返回。
3. **传感器读取接口（I2C/SPI 通用）**：平台 A/寄存器 → 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev；平台 B/SDK → 统一抽象 sensor_read_reg/write_reg + 校准；关键差异：器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理；封装时保留统一错误码与超时。
4. **低功耗/睡眠**：平台 A/寄存器：`ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM`；平台 B/SDK：`统一抽象 enter_sleep(mode, wake_sources)`；差异/注意：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响。
5. **日志/调试输出** — 平台 A/寄存器写法：ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK 写法：统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；迁移边界：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；注意初始化顺序/时钟与错误返回。
6. **文件系统/存储卡**：平台 A/寄存器 → ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT；平台 B/SDK → 统一抽象 fs_mount/read/write；关键差异：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用；封装时保留统一错误码与超时。
7. **SPI 收发**：平台 A/寄存器：`ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl`；平台 B/SDK：`统一抽象 spi_transfer(tx, rx, len, cs)`；差异/注意：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
8. **CRC/校验计算** — 平台 A/寄存器写法：ESP32: esp_crc16_le/esp_crc32_le；STM32: 硬件 CRC 外设/HAL_CRC_Calculate；RP2040: 软件/ROM 函数；Zephyr: crc16/crc32；AVR/8051/MSP430: 软件查表/库；Linux: zlib/crc32；平台 B/SDK 写法：统一抽象 crc16(data)/crc32(data)；迁移边界：初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验；注意初始化顺序/时钟与错误返回。
9. **GPIO 输入/上下拉**：平台 A/寄存器 → ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias；平台 B/SDK → 统一抽象 pin_read/pin_set_pull；关键差异：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注；封装时保留统一错误码与超时。
10. **调试/断点/GDB**：平台 A/寄存器：`ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump`；平台 B/SDK：`统一抽象符号/断点/内存查看/回溯`；差异/注意：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助。
11. **OLED/TFT 显示驱动** — 平台 A/寄存器写法：ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI；平台 B/SDK 写法：统一抽象 display_init/draw_pixel/flush；迁移边界：SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平；注意初始化顺序/时钟与错误返回。
12. **时钟/系统频率查询**：平台 A/寄存器 → ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK → STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；关键差异：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| UART 收发 | ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial | 统一抽象 uart_init(baud)/write/read | 波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用 |
| USB 设备初始化/收发 | ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb | 统一抽象 cdc_write/cdc_read + 描述符 | USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控 |
| 传感器读取接口（I2C/SPI 通用） | 各平台均通过 I2C/SPI 读写寄存器：ESP-IDF i2c/spi；STM32 HAL_I2C/SPI；RP2040 i2c/spi；Zephyr i2c/spi API；AVR Wire/SPI；STC 软件/硬件；MSP430 UCB；Linux i2c-dev/spidev | 统一抽象 sensor_read_reg/write_reg + 校准 | 器件 ID 校验（WHO_AM_I）；上电时序/复位/模式；校准参数；数据换算；超时/错误处理 |
| 低功耗/睡眠 | ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM | 统一抽象 enter_sleep(mode, wake_sources) | 模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响 |
| 日志/调试输出 | ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg | 统一抽象 log_info/warn/error + 后端（UART/RTT/USB） | 日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别 |
| 文件系统/存储卡 | ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT | 统一抽象 fs_mount/read/write | FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：UART 收发
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台移植指南+验证清单的「UART 收发」问题时，先对照本表确认 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
- 边界条件：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「UART 收发」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 收发」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-porting-api-010](./r01-cross-porting-api-010.md)

---

**上一篇**：[跨平台移植指南+验证清单 API 对照速查表：随机数/加密哈希（ESP32 ↔ STM32 /](./r01-cross-porting-api-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单 API 对照速查表：中断安全队列/缓冲区（ESP32 ↔ STM32](./r01-cross-porting-api-010.md)
