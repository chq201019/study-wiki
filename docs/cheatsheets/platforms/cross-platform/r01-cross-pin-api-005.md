---
title: "跨平台引脚复用与电气 API 对照速查表：GPIO 中断（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气 API 对照速查表：GPIO 中断；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气 API 对照速查表：GPIO 中断（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 中断**：平台 A/寄存器：`ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events`；平台 B/SDK：`统一抽象 pin_enable_irq(edge, cb)`；差异/注意：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖。
2. **UART 收发** — 平台 A/寄存器写法：ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial；平台 B/SDK 写法：统一抽象 uart_init(baud)/write/read；迁移边界：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用；注意初始化顺序/时钟与错误返回。
3. **随机数/加密哈希**：平台 A/寄存器 → ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL；平台 B/SDK → 统一抽象 rand_bytes/sha256；关键差异：安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选；封装时保留统一错误码与超时。
4. **CAN 帧发送/接收**：平台 A/寄存器：`ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN`；平台 B/SDK：`统一抽象 can_send(id, data, len)/can_recv`；差异/注意：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V。
5. **看门狗配置/喂狗** — 平台 A/寄存器写法：ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl；平台 B/SDK 写法：统一抽象 wdt_start(timeout)/wdt_kick；迁移边界：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗；注意初始化顺序/时钟与错误返回。
6. **中断安全队列/缓冲区**：平台 A/寄存器 → ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd；平台 B/SDK → 统一抽象 ringbuf_push/pop（ISR 安全）；关键差异：单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步；封装时保留统一错误码与超时。
7. **PWM 输出**：平台 A/寄存器：`ESP-IDF LEDC ledc_set_duty/update；STM32 HAL_TIM_PWM_Start/__HAL_TIM_SET_COMPARE；RP2040 pwm_set_gpio_level；Zephyr pwm_set_dt；AVR TCCR/OCR 或 analogWrite；STC PCA/增强 PWM；MSP430 Timer_A CCR；Linux pwm sysfs`；平台 B/SDK：`统一抽象 pwm_set(pin, freq, duty)`；差异/注意：频率与分辨率制约；引脚复用/定时器资源；高级定时器 MOE；舵机 50Hz/电机 1–20kHz；LEDC/定时器冲突。
8. **低功耗/睡眠** — 平台 A/寄存器写法：ESP32 esp_deep_sleep_start；STM32 HAL_PWR_EnterSTOPMode/STANDBY；RP2040 dormant/sleep；Zephyr pm_state_force；AVR power-down/PRR；8051 PCON IDL/PD；MSP430 LPM0–4.5；Linux suspend/runtime PM；平台 B/SDK 写法：统一抽象 enter_sleep(mode, wake_sources)；迁移边界：模式关闭时钟域/内存保持/唤醒时间/唤醒源不同；外设/引脚漏电；实测 µA 电流；调试器连接影响；注意初始化顺序/时钟与错误返回。
9. **日志/调试输出**：平台 A/寄存器 → ESP32: ESP_LOGI + monitor；STM32: printf/UART + SWD/SWO；RP2040: printf/stdio_usb + RTT；Zephyr: LOG_* + UART/RTT；AVR: Serial；8051: UART 发送；MSP430: UART/RTT；Linux: journald/syslog/dmesg；平台 B/SDK → 统一抽象 log_info/warn/error + 后端（UART/RTT/USB）；关键差异：日志缓冲/阻塞/中断安全；生产日志裁剪；串口波特率/接线；时间戳/级别；封装时保留统一错误码与超时。
10. **调试/断点/GDB**：平台 A/寄存器：`ESP32 OpenOCD + GDB；STM32 OpenOCD/ST-LINK + GDB；RP2040 OpenOCD + GDB；nRF J-Link + west debug；AVR debugWIRE/avr-gdb/simavr；8051 Keil 模拟器/s51；MSP430 mspdebug/CCS；Linux gdb/gdbserver/core dump`；平台 B/SDK：`统一抽象符号/断点/内存查看/回溯`；差异/注意：优化/调试信息；看门狗/低功耗/APPROTECT/RDP 影响调试；ISR/RTOS 调试；串口/RTT 日志辅助。
11. **固件升级 OTA/DFU** — 平台 A/寄存器写法：ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt；平台 B/SDK 写法：统一抽象 upgrade_begin/write/commit + 版本/签名/回滚；迁移边界：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移；注意初始化顺序/时钟与错误返回。
12. **定时器/延时**：平台 A/寄存器 → ESP-IDF esp_timer + vTaskDelay；STM32 HAL_Delay/TIM；RP2040 sleep_ms/add_repeating_timer_ms；Zephyr k_timer/k_sleep；AVR Timer + millis；8051 Timer + 中断；MSP430 Timer_A；Linux timerfd/sleep/nanosleep；平台 B/SDK → 统一抽象 delay_ms/timer_periodic_set；关键差异：阻塞延时 vs 非阻塞；RTOS/Linux 调度延迟；低功耗定时器；中断中不可阻塞；时基精度/时钟源；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 中断 | ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events | 统一抽象 pin_enable_irq(edge, cb) | 中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖 |
| UART 收发 | ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial | 统一抽象 uart_init(baud)/write/read | 波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用 |
| 随机数/加密哈希 | ESP32: esp_random/mbedtls_sha256；STM32: HAL_RNG_GenerateRandomNumber + CRYP/HASH（按系列）；RP2040: 软件/ RP2350 SHA256；Zephyr: sys_rand32_get/psa_crypto；AVR/8051/MSP430: 软件（资源有限）；Linux: getrandom/OpenSSL | 统一抽象 rand_bytes/sha256 | 安全随机需 TRNG/熵源；加密库内存/性能；密钥存储；不要用 rand 做安全用途；硬件加速可选 |
| CAN 帧发送/接收 | ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN | 统一抽象 can_send(id, data, len)/can_recv | 经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V |
| 看门狗配置/喂狗 | ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl | 统一抽象 wdt_start(timeout)/wdt_kick | 启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗 |
| 中断安全队列/缓冲区 | ESP32: FreeRTOS StreamBuffer/Queue；STM32: 环形缓冲 + DMA/中断（注意内存屏障）；RP2040: 无锁 SPSC 队列或临界区；Zephyr: k_msgq/k_fifo/k_ringbuf；AVR/8051/MSP430: 环形缓冲 + 临界区；Linux: ring buffer/pipe/eventfd | 统一抽象 ringbuf_push/pop（ISR 安全） | 单生产者单消费者无锁；多生产者需临界区/原子；溢出处理；内存屏障/volatile；DMA 与 CPU 同步 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：GPIO 中断
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台引脚复用与电气的「GPIO 中断」问题时，先对照本表确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖。
- 边界条件：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-pin-api-008](./r01-cross-pin-api-008.md)

---

**上一篇**：[跨平台引脚复用与电气 API 对照速查表：I2C 读写（ESP32-S3 / STM32 / R](./r01-cross-pin-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气 API 对照速查表：ADC 采样（ESP32-S3 / STM32 / R](./r01-cross-pin-api-006.md)
