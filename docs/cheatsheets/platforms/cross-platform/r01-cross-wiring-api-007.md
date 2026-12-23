---
title: "跨平台模块接线 API 对照速查表：CAN 帧发送/接收（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线 API 对照速查表：CAN 帧发送/接收；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线 API 对照速查表：CAN 帧发送/接收（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN 帧发送/接收**：平台 A/寄存器：`ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN`；平台 B/SDK：`统一抽象 can_send(id, data, len)/can_recv`；差异/注意：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V。
2. **NVS/键值存储** — 平台 A/寄存器写法：ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK 写法：统一抽象 kv_init/kv_set/kv_get/kv_delete；迁移边界：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；注意初始化顺序/时钟与错误返回。
3. **多任务/并发（RTOS 或线程）**：平台 A/寄存器 → ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop；平台 B/SDK → 统一抽象 task_create(entry, stack, prio)/mutex/lock；关键差异：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS；封装时保留统一错误码与超时。
4. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
5. **随机数/加密哈希** — 平台 A/寄存器写法：ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL；平台 B/SDK 写法：统一抽象 rand_bytes/sha256；迁移边界：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选；注意初始化顺序/时钟与错误返回。
6. **ADC 采样**：平台 A/寄存器 → ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio；平台 B/SDK → 统一抽象 adc_read(channel) 返回电压/原始值；关键差异：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲；封装时保留统一错误码与超时。
7. **RTC 时间设置/读取**：平台 A/寄存器：`ESP32: settimeofday()/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock`；平台 B/SDK：`统一抽象 rtc_set_epoch/rtc_get_epoch`；差异/注意：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
8. **固件升级 OTA/DFU** — 平台 A/寄存器写法：ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt；平台 B/SDK 写法：统一抽象 upgrade_begin/write/commit + 版本/签名/回滚；迁移边界：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移；注意初始化顺序/时钟与错误返回。
9. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。
10. **SPI 收发**：平台 A/寄存器：`ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl`；平台 B/SDK：`统一抽象 spi_transfer(tx, rx, len, cs)`；差异/注意：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
11. **BLE/Wi-Fi 协议栈** — 平台 A/寄存器写法：ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）；平台 B/SDK 写法：统一抽象应用层协议/GATT/网络接口；迁移边界：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制；注意初始化顺序/时钟与错误返回。
12. **看门狗/复位原因查询**：平台 A/寄存器 → ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK → 统一抽象 reset_reason -> enum；关键差异：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| CAN 帧发送/接收 | ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN | 统一抽象 can_send(id, data, len)/can_recv | 经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |
| 多任务/并发（RTOS 或线程） | ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop | 统一抽象 task_create(entry, stack, prio)/mutex/lock | 栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS |
| UART 收发 | ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial | 统一抽象 uart_init(baud)/write/read | 波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用 |
| 随机数/加密哈希 | ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL | 统一抽象 rand_bytes/sha256 | 安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选 |
| ADC 采样 | ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio | 统一抽象 adc_read(channel) 返回电压/原始值 | 分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：CAN 帧发送/接收
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台模块接线的「CAN 帧发送/接收」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V。
- 边界条件：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L0 迁到 MSP430G2 LaunchPad 时：先核对目标平台 Pin Definitions/设备树中与「CAN 帧发送/接收」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN 帧发送/接收」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-wiring-api-002](./r01-cross-wiring-api-002.md)

---

**上一篇**：[跨平台模块接线 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4](./r01-cross-wiring-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP](./r01-cross-wiring-api-008.md)
