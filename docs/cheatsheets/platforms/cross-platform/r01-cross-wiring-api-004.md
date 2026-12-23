---
title: "跨平台模块接线 API 对照速查表：UART 收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线 API 对照速查表：UART 收发；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线 API 对照速查表：UART 收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
2. **定时/日历 RTC** — 平台 A/寄存器写法：ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP；平台 B/SDK 写法：统一抽象 rtc_set/get + 定时唤醒；迁移边界：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步；注意初始化顺序/时钟与错误返回。
3. **RTC 时间设置/读取**：平台 A/寄存器 → ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock；平台 B/SDK → 统一抽象 rtc_set_epoch/rtc_get_epoch；关键差异：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步；封装时保留统一错误码与超时。
4. **GPIO 输入/上下拉**：平台 A/寄存器：`ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias`；平台 B/SDK：`统一抽象 pin_read/pin_set_pull`；差异/注意：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注。
5. **时钟/系统频率查询** — 平台 A/寄存器写法：ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get；平台 B/SDK 写法：STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq；迁移边界：时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算；注意初始化顺序/时钟与错误返回。
6. **CAN 帧发送/接收**：平台 A/寄存器 → ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN；平台 B/SDK → 统一抽象 can_send(id, data, len)/can_recv；关键差异：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V；封装时保留统一错误码与超时。
7. **中断安全队列/缓冲区**：平台 A/寄存器：`ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd`；平台 B/SDK：`统一抽象 ringbuf_push/pop（ISR 安全）`；差异/注意：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步。
8. **USB 设备初始化/收发** — 平台 A/寄存器写法：ESP32: TinyUSB/usb_serial_jtag；STM32: USB_DEVICE/CDC_Transmit_FS；RP2040: tud_cdc_write/stdio_usb_init；nRF Zephyr: usb_enable/cdc_acm；AVR ATmega32U4: LUFA CDC；MSP430F5529: USB CDC；Linux: gadgetfs/configfs 或 libusb；平台 B/SDK 写法：统一抽象 cdc_write/cdc_read + 描述符；迁移边界：USB 时钟精度/端点/描述符；D+/D- 走线与供电；主机驱动；CDC 缓冲/流控；注意初始化顺序/时钟与错误返回。
9. **I2C 读写**：平台 A/寄存器 → ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2；平台 B/SDK → 统一抽象 i2c_write(addr, reg, data)/i2c_read；关键差异：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK；封装时保留统一错误码与超时。
10. **文件系统/存储卡**：平台 A/寄存器：`ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT`；平台 B/SDK：`统一抽象 fs_mount/read/write`；差异/注意：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
11. **ADC 采样** — 平台 A/寄存器写法：ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio；平台 B/SDK 写法：统一抽象 adc_read(channel) 返回电压/原始值；迁移边界：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲；注意初始化顺序/时钟与错误返回。
12. **日志/调试输出**：平台 A/寄存器 → ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog；平台 B/SDK → 统一抽象 log(level, fmt, ...) + 后端可切换；关键差异：日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| UART 收发 | ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial | 统一抽象 uart_init(baud)/write/read | 波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用 |
| 定时/日历 RTC | ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP | 统一抽象 rtc_set/get + 定时唤醒 | RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步 |
| RTC 时间设置/读取 | ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock | 统一抽象 rtc_set_epoch/rtc_get_epoch | 时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步 |
| GPIO 输入/上下拉 | ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias | 统一抽象 pin_read/pin_set_pull | 仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注 |
| 时钟/系统频率查询 | ESP32: esp_clk_cpu_freq/rtc_clk_cpu_freq_get | STM32: HAL_RCC_GetSysClockFreq/SystemCoreClock；RP2040: clock_get_hz(clk_sys)；Linux: clk_get_rate/cpufreq | 时钟来源/单位/精度；迁移后 UART/PWM 分频需按实际时钟重算 |
| CAN 帧发送/接收 | ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN | 统一抽象 can_send(id, data, len)/can_recv | 经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：UART 收发
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台模块接线的「UART 收发」问题时，先对照本表确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
- 边界条件：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「UART 收发」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 收发」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-wiring-api-003](./r01-cross-wiring-api-003.md)

---

**上一篇**：[跨平台模块接线 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4](./r01-cross-wiring-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 /](./r01-cross-wiring-api-005.md)
