---
title: "跨平台工具链命令 API 对照速查表：RTC 时间设置/读取（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令 API 对照速查表：RTC 时间设置/读取；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令 API 对照速查表：RTC 时间设置/读取（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC 时间设置/读取**：平台 A/寄存器：`ESP32: settimeofday()/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock`；平台 B/SDK：`统一抽象 rtc_set_epoch/rtc_get_epoch`；差异/注意：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
2. **看门狗** — 平台 A/寄存器写法：ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog；平台 B/SDK 写法：统一抽象 wdt_init(timeout)/wdt_feed；迁移边界：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数；注意初始化顺序/时钟与错误返回。
3. **OLED/TFT 显示驱动**：平台 A/寄存器 → ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI；平台 B/SDK → 统一抽象 display_init/draw_pixel/flush；关键差异：SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平；封装时保留统一错误码与超时。
4. **SPI 收发**：平台 A/寄存器：`ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl`；平台 B/SDK：`统一抽象 spi_transfer(tx, rx, len, cs)`；差异/注意：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试。
5. **低功耗进入/唤醒配置** — 平台 A/寄存器写法：ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake；平台 B/SDK 写法：统一抽象 sleep_enter(mode, wakeup_ms/pin)；迁移边界：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流；注意初始化顺序/时钟与错误返回。
6. **DMA 传输**：平台 A/寄存器 → ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动；平台 B/SDK → 统一抽象 dma_start(periph, buf, len, cb)；关键差异：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量；封装时保留统一错误码与超时。
7. **看门狗配置/喂狗**：平台 A/寄存器：`ESP32: esp_task_wdt_init/add/reset；STM32: HAL_IWDG_Init/Refresh；RP2040: watchdog_enable/update；Zephyr: wdt_setup/wdt_feed；AVR: wdt_enable/wdt_reset；8051 STC: WDT_CONTR；MSP430: WDTCTL；Linux: /dev/watchdog ioctl`；平台 B/SDK：`统一抽象 wdt_start(timeout)/wdt_kick()`；差异/注意：启动后是否能关闭；超时计算（LSI/RC 偏差）；调试暂停；低功耗下行为；不要只在中断喂狗。
8. **CAN 帧发送/接收** — 平台 A/寄存器写法：ESP32: twai_transmit/twai_receive；STM32: HAL_CAN_AddTxMessage/HAL_CAN_GetRxMessage；RP2040: MCP2515 SPI 驱动或 PIO；Zephyr: can_send/can_receive（需 CAN 控制器）；Linux: SocketCAN socket/write/read；AVR/8051/MSP430 外接 SPI CAN；平台 B/SDK 写法：统一抽象 can_send(id, data, len)/can_recv；迁移边界：经典 CAN vs CAN-FD；11/29-bit ID；过滤器；120Ω 终端；收发器 3.3V/5V；注意初始化顺序/时钟与错误返回。
9. **GPIO 输入/上下拉**：平台 A/寄存器 → ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias；平台 B/SDK → 统一抽象 pin_read/pin_set_pull；关键差异：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注；封装时保留统一错误码与超时。
10. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
11. **GPIO 输出（跨平台 API 映射）** — 平台 A/寄存器写法：ESP-IDF: gpio_set_level；STM32 HAL: HAL_GPIO_WritePin；RP2040: gpio_put；nRF Zephyr: gpio_pin_set_dt；AVR: PORTx/Arduino digitalWrite；8051: Px 位；MSP430: PxOUT；Linux: libgpiod gpioset；平台 B/SDK 写法：另一平台对照实现见左；统一抽象建议 pin_write(pin, level)；迁移边界：注意上电默认电平/输出模式/驱动能力；5V 平台与 3.3V 平台电平转换；原子操作/中断安全；注意初始化顺序/时钟与错误返回。
12. **I2C 读写**：平台 A/寄存器 → ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2；平台 B/SDK → 统一抽象 i2c_write(addr, reg, data)/i2c_read；关键差异：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| RTC 时间设置/读取 | ESP32: settimeofday/RTC time + NTP；STM32: HAL_RTC_SetTime/GetTime；RP2040: rtc_set_datetime/rtc_get_datetime；Zephyr: rtc_set_time/rtc_get_time；AVR/8051: 外置 DS1302/DS3231 I2C；MSP430: RTC_C；Linux: clock_settime/hwclock | 统一抽象 rtc_set_epoch/rtc_get_epoch | 时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步 |
| 看门狗 | ESP32 esp_task_wdt/ TWDT；STM32 IWDG/WWDG；RP2040 watchdog_enable；Zephyr wdt_setup/wdt_feed；AVR WDTCSR；STC WDT_CONTR；MSP430 WDTCTL；Linux watchdog /dev/watchdog | 统一抽象 wdt_init(timeout)/wdt_feed | 上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数 |
| OLED/TFT 显示驱动 | ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI | 统一抽象 display_init/draw_pixel/flush | SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平 |
| SPI 收发 | ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl | 统一抽象 spi_transfer(tx, rx, len, cs) | CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试 |
| 低功耗进入/唤醒配置 | ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake | 统一抽象 sleep_enter(mode, wakeup_ms/pin) | 可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流 |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：RTC 时间设置/读取
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台工具链命令的「RTC 时间设置/读取」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：时区/UTC/BCD/闰年；掉电电池；RTC 晶振精度/校准；NTP 同步。
- 边界条件：上电默认开启（MSP430/AVR 等）；启动先停/配置；不要只在中断喂狗；调试暂停；低功耗下计数。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「RTC 时间设置/读取」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RTC 时间设置/读取」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-toolchain-api-005](./r01-cross-toolchain-api-005.md)

---

**上一篇**：[跨平台工具链命令 API 对照速查表：I2C 读写（ESP-IDF / STM32CubeIDE](./r01-cross-toolchain-api-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令错误码速查表：外设通信失败（I2C/SPI/UART/CAN）（ESP-IDF](./r01-cross-toolchain-error-001.md)
