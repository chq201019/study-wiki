---
title: "跨平台工具链命令 API 对照速查表：文件系统/存储卡（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令 API 对照速查表：文件系统/存储卡；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令 API 对照速查表：文件系统/存储卡（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **文件系统/存储卡**：平台 A/寄存器：`ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT`；平台 B/SDK：`统一抽象 fs_mount/read/write`；差异/注意：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
2. **CAN 帧发送/接收** — 平台 A/寄存器写法：ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN；平台 B/SDK 写法：统一抽象 can_send(id, data, len)/can_recv；迁移边界：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V；注意初始化顺序/时钟与错误返回。
3. **SPI 收发**：平台 A/寄存器 → ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK → 统一抽象 spi_transfer(tx, rx, len, cs)；关键差异：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；封装时保留统一错误码与超时。
4. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
5. **随机数/加密哈希** — 平台 A/寄存器写法：ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL；平台 B/SDK 写法：统一抽象 rand_bytes/sha256；迁移边界：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选；注意初始化顺序/时钟与错误返回。
6. **NVS/键值存储**：平台 A/寄存器 → ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK → 统一抽象 kv_init/kv_set/kv_get/kv_delete；关键差异：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；封装时保留统一错误码与超时。
7. **调试/回溯信息**：平台 A/寄存器：`ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace`；平台 B/SDK：`统一抽象 fault_dump() 输出 PC/LR/栈回溯到日志`；差异/注意：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash。
8. **日志/调试输出** — 平台 A/寄存器写法：ESP32 ESP_LOG + idf.py monitor；STM32 printf/UART + SWO/RTT；RP2040 printf/stdio USB + RTT；Zephyr LOG_* + RTT/UART；AVR Serial/串口；8051 UART/printf；MSP430 UART/RTT；Linux journalctl/dmesg/rsyslog；平台 B/SDK 写法：统一抽象 log(level, fmt, ...) + 后端可切换；迁移边界：日志级别/缓冲/性能；中断上下文安全；生产日志裁剪/脱敏；串口波特率与接线；RTT 需调试器；注意初始化顺序/时钟与错误返回。
9. **多任务/并发（RTOS 或线程）**：平台 A/寄存器 → ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop；平台 B/SDK → 统一抽象 task_create(entry, stack, prio)/mutex/lock；关键差异：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS；封装时保留统一错误码与超时。
10. **GPIO 中断**：平台 A/寄存器：`ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events`；平台 B/SDK：`统一抽象 pin_enable_irq(edge, cb)`；差异/注意：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖。
11. **看门狗配置/喂狗** — 平台 A/寄存器写法：ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK 写法：统一抽象 wdt_start(timeout)/wdt_kick；迁移边界：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；注意初始化顺序/时钟与错误返回。
12. **GPIO 延时/微秒级时序**：平台 A/寄存器 → ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时）；平台 B/SDK → 统一抽象 delay_us(us)（注意编译期/运行时差异）；关键差异：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| 文件系统/存储卡 | ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT | 统一抽象 fs_mount/read/write | FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用 |
| CAN 帧发送/接收 | ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN | 统一抽象 can_send(id, data, len)/can_recv | 经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V |
| SPI 收发 | ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl | 统一抽象 spi_transfer(tx, rx, len, cs) | CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试 |
| UART 收发 | ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial | 统一抽象 uart_init(baud)/write/read | 波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用 |
| 随机数/加密哈希 | ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL | 统一抽象 rand_bytes/sha256 | 安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选 |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：文件系统/存储卡
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台工具链命令的「文件系统/存储卡」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
- 边界条件：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「文件系统/存储卡」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「文件系统/存储卡」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-toolchain-api-006](./r01-cross-toolchain-api-006.md)

---

**上一篇**：[跨平台移植指南+验证清单模块接线速查表：USB-TTL 模块（CP2102/CH340/FT2](./r01-cross-porting-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令 API 对照速查表：定时器/延时（ESP-IDF / STM32CubeIDE](./r01-cross-toolchain-api-002.md)
