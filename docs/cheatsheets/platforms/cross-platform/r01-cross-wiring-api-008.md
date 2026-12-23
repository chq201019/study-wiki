---
title: "跨平台模块接线 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线 API 对照速查表：DMA 传输；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA 传输**：平台 A/寄存器：`ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动`；平台 B/SDK：`统一抽象 dma_start(periph, buf, len, cb)`；差异/注意：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量。
2. **NVS/键值存储** — 平台 A/寄存器写法：ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK 写法：统一抽象 kv_init/kv_set/kv_get/kv_delete；迁移边界：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；注意初始化顺序/时钟与错误返回。
3. **GPIO 延时/微秒级时序**：平台 A/寄存器 → ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时）；平台 B/SDK → 统一抽象 delay_us(us)（注意编译期/运行时差异）；关键差异：编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时；封装时保留统一错误码与超时。
4. **调试/断点/GDB**：平台 A/寄存器：`ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump`；平台 B/SDK：`统一抽象符号/断点/内存查看/回溯`；差异/注意：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助。
5. **GPIO 输出（跨平台 API 映射）** — 平台 A/寄存器写法：ESP-IDF: gpio_set_level；STM32 HAL: HAL_GPIO_WritePin；RP2040: gpio_put；nRF Zephyr: gpio_pin_set_dt；AVR: PORTx/Arduino digitalWrite；8051: Px 位；MSP430: PxOUT；Linux: libgpiod gpioset；平台 B/SDK 写法：另一平台对照实现见左；统一抽象建议 pin_write(pin, level)；迁移边界：注意上电默认电平/输出模式/驱动能力；5V 平台与 3.3V 平台电平转换；原子操作/中断安全；注意初始化顺序/时钟与错误返回。
6. **中断控制器配置/优先级**：平台 A/寄存器 → ESP32: esp_intr_alloc（按版本）；STM32: HAL_NVIC_SetPriority/EnableIRQ；RP2040: NVIC_IPR/ISER + gpio irq；Zephyr: IRQ_CONNECT/irq_enable；AVR: sei/中断向量；8051: EA/IP；MSP430: GIE/中断向量；Linux: request_irq/irq_set_priority；平台 B/SDK → 统一抽象 irq_register(irq, priority, handler)；关键差异：共享中断；清标志；优先级分组/嵌套；ISR 中不可阻塞；RTOS 临界区/FromISR；封装时保留统一错误码与超时。
7. **BLE/Wi-Fi 协议栈**：平台 A/寄存器：`ESP32 ESP-IDF Wi-Fi/BLE/NimBLE；nRF Zephyr Bluetooth/802.15.4；STM32 WB/WL STM32Cube 无线栈；RP2040 Pico W cyw43（CYW43439）；Linux BlueZ/wpa_supplicant/NetworkManager；AVR/8051 外挂模块（ESP-01/ESP8266 AT、HC-05）`；平台 B/SDK：`统一抽象应用层协议/GATT/网络接口`；差异/注意：射频认证/天线净空/共存；内存/Flash 占用；协议栈 API/事件模型；低功耗连接参数；模块 AT 固件限制。
8. **定时器/延时** — 平台 A/寄存器写法：ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep；平台 B/SDK 写法：统一抽象 delay_ms/timer_periodic_set；迁移边界：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源；注意初始化顺序/时钟与错误返回。
9. **UART 收发**：平台 A/寄存器 → ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial；平台 B/SDK → 统一抽象 uart_init(baud)/write/read；关键差异：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用；封装时保留统一错误码与超时。
10. **多任务/并发（RTOS 或线程）**：平台 A/寄存器：`ESP32: FreeRTOS xTaskCreate/队列/信号量；STM32: FreeRTOS/CMSIS-RTOS；RP2040: 双核 + Pico SDK/TinyUSB（或 FreeRTOS）；Zephyr: k_thread/k_sem/k_mutex；AVR/8051/MSP430: 裸机状态机/中断（资源有限）；Linux: pthread/进程/event loop`；平台 B/SDK：`统一抽象 task_create(entry, stack, prio)/mutex/lock`；差异/注意：栈大小/优先级/抢占；中断与任务共享变量（volatile/临界区）；死锁/优先级反转；资源很少的平台避免重 RTOS。
11. **固件升级 OTA/DFU** — 平台 A/寄存器写法：ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt；平台 B/SDK 写法：统一抽象 upgrade_begin/write/commit + 版本/签名/回滚；迁移边界：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移；注意初始化顺序/时钟与错误返回。
12. **看门狗/复位原因查询**：平台 A/寄存器 → ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK → 统一抽象 reset_reason -> enum；关键差异：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |
| NVS/键值存储 | ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件 | 统一抽象 kv_init/kv_set/kv_get/kv_delete | 掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码 |
| GPIO 延时/微秒级时序 | ESP32: esp_rom_delay_us/esp_timer；STM32: DWT->CYCCNT 或 TIM；RP2040: busy_wait_us_32；Zephyr: k_busy_wait；AVR: _delay_us；8051: 软件循环；MSP430: __delay_cycles；Linux: clock_gettime/rdtsc（非实时） | 统一抽象 delay_us(us)（注意编译期/运行时差异） | 编译器优化/内联；中断对精确时序影响；ws2812/DHT/1-Wire 需精确微秒时序；Linux 非硬实时 |
| 调试/断点/GDB | ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump | 统一抽象符号/断点/内存查看/回溯 | 优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助 |
| GPIO 输出（跨平台 API 映射） | ESP-IDF: gpio_set_level；STM32 HAL: HAL_GPIO_WritePin；RP2040: gpio_put；nRF Zephyr: gpio_pin_set_dt；AVR: PORTx/Arduino digitalWrite；8051: Px 位；MSP430: PxOUT；Linux: libgpiod gpioset | 另一平台对照实现见左；统一抽象建议 pin_write(pin, level) | 注意上电默认电平/输出模式/驱动能力；5V 平台与 3.3V 平台电平转换；原子操作/中断安全 |
| 中断控制器配置/优先级 | ESP32: esp_intr_alloc（按版本）；STM32: HAL_NVIC_SetPriority/EnableIRQ；RP2040: NVIC_IPR/ISER + gpio irq；Zephyr: IRQ_CONNECT/irq_enable；AVR: sei/中断向量；8051: EA/IP；MSP430: GIE/中断向量；Linux: request_irq/irq_set_priority | 统一抽象 irq_register(irq, priority, handler) | 共享中断；清标志；优先级分组/嵌套；ISR 中不可阻塞；RTOS 临界区/FromISR |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：DMA 传输
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台模块接线的「DMA 传输」检查单：硬件上先查 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量。
- 边界条件：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「DMA 传输」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA 传输」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-wiring-api-004](./r01-cross-wiring-api-004.md)

---

**上一篇**：[跨平台模块接线 API 对照速查表：CAN 帧发送/接收（ESP32-S3 / STM32F4](./r01-cross-wiring-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线错误码速查表：文件系统/存储卡损坏（ESP32-S3 / STM32F4 / R](./r01-cross-wiring-error-001.md)
