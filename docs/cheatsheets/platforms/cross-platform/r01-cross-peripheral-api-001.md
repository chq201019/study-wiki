---
title: "跨平台外设/寄存器对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照 API 对照速查表：DMA 传输；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "跨平台外设/寄存器对照 官方 SDK API 参考与例程（2026-12 核验）"
---

# 跨平台外设/寄存器对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA 传输**：平台 A/寄存器：`ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动`；平台 B/SDK：`统一抽象 dma_start(periph, buf, len, cb)`；差异/注意：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量。
2. **Flash/NVS 存储** — 平台 A/寄存器写法：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统；平台 B/SDK 写法：统一抽象 kv_set/kv_get 或块存储接口；迁移边界：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU；注意初始化顺序/时钟与错误返回。
3. **GPIO 输入/上下拉**：平台 A/寄存器 → ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias；平台 B/SDK → 统一抽象 pin_read/pin_set_pull；关键差异：仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注；封装时保留统一错误码与超时。
4. **固件升级/回滚接口**：平台 A/寄存器：`ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate`；平台 B/SDK：`统一抽象 ota_begin/write/finish/confirm/rollback`；差异/注意：镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚。
5. **OLED/TFT 显示驱动** — 平台 A/寄存器写法：ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI；平台 B/SDK 写法：统一抽象 display_init/draw_pixel/flush；迁移边界：SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平；注意初始化顺序/时钟与错误返回。
6. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。
7. **文件系统/存储卡**：平台 A/寄存器：`ESP-IDF SPIFFS/LittleFS/FATFS；STM32 FatFs（SD/SPI/SDIO）；RP2040 FatFs/LittleFS；Zephyr FatFs/LittleFS；AVR 无标准 FS（简单 EEPROM/外部 Flash 库）；8051 外挂 SD/Flash；MSP430 FRAM/外部存储；Linux ext4/FAT/VFAT`；平台 B/SDK：`统一抽象 fs_mount/read/write`；差异/注意：FAT 长文件名/簇大小；掉电文件系统损坏；SD 卡热插拔/供电；Flash 磨损平衡；库内存占用。
8. **CRC/校验计算** — 平台 A/寄存器写法：ESP32: esp_crc16_le/esp_crc32_le；STM32: 硬件 CRC 外设/HAL_CRC_Calculate；RP2040: 软件/ROM 函数；Zephyr: crc16/crc32；AVR/8051/MSP430: 软件查表/库；Linux: zlib/crc32；平台 B/SDK 写法：统一抽象 crc16(data)/crc32(data)；迁移边界：初值/多项式/大小端/最终异或需一致；硬件 CRC 与软件结果对齐；用于固件/数据校验；注意初始化顺序/时钟与错误返回。
9. **SPI 收发**：平台 A/寄存器 → ESP-IDF spi_device_transmit；STM32 HAL_SPI_TransmitReceive；RP2040 spi_write_blocking；Zephyr spi_transceive_dt；AVR SPCR/SPDR；STC8 SPCTL/SPDAT；MSP430 UCB0SPI；Linux /dev/spidev + ioctl；平台 B/SDK → 统一抽象 spi_transfer(tx, rx, len, cs)；关键差异：CPOL/CPHA 模式匹配；CS 控制/上拉；时钟上限/长线降频；位宽 8/16；DMA；回环测试；封装时保留统一错误码与超时。
10. **UART 收发**：平台 A/寄存器：`ESP-IDF uart_write_bytes/read_bytes；STM32 HAL_UART_Transmit/Receive；RP2040 uart_puts/getc；Zephyr uart_poll_out/rx_enable；AVR UDR0/UCSR0；8051 SBUF/SCON；MSP430 UCA0TXBUF；Linux termios/pyserial`；平台 B/SDK：`统一抽象 uart_init(baud)/write/read`；差异/注意：波特率时钟误差；TX/RX 交叉+共地；3.3V/5V TTL；流控；中断/DMA/缓冲；console 占用。
11. **PWM 电机/舵机控制** — 平台 A/寄存器写法：ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT；平台 B/SDK 写法：统一抽象 motor_set(left, right)/servo_set(angle)；迁移边界：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡；注意初始化顺序/时钟与错误返回。
12. **看门狗/复位原因查询**：平台 A/寄存器 → ESP32: esp_reset_reason；STM32: __HAL_RCC_GET_FLAG(RCC_FLAG_...)/RCC_CSR；RP2040: watchdog_hw->scratch/rom reset reason；Zephyr: hwinfo_get_reset_cause；AVR: MCUSR；8051: 无/WDT 标志；MSP430: SYSRSTIV；Linux: dmesg/重启日志；平台 B/SDK → 统一抽象 reset_reason -> enum；关键差异：复位原因寄存器需读取并清除；不同平台原因集合不同；日志/持久化复位计数；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |
| Flash/NVS 存储 | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统 | 统一抽象 kv_set/kv_get 或块存储接口 | 擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU |
| GPIO 输入/上下拉 | ESP-IDF gpio_get_level + gpio_config；STM32 HAL_GPIO_ReadPin + HAL_GPIO_Init；RP2040 gpio_get + gpio_pull_up；Zephyr gpio_pin_get_dt；AVR PINx + PORTx 上拉；8051 Px 先写 1；MSP430 PxIN + PxREN/PxOUT；Linux gpioget/bias | 统一抽象 pin_read/pin_set_pull | 仅输入/开漏/无内部上下拉引脚需查 datasheet；机械按键需消抖；5V 容忍按引脚 FT 标注 |
| 固件升级/回滚接口 | ESP32: esp_ota_begin/write/end/set_boot_partition + rollback；STM32: bootloader/IAP + 跳转；RP2040: UF2/BOOTSEL；Zephyr: MCUboot/DFU；AVR: bootloader；8051: STC ISP；MSP430: BSL；Linux: A/B 分区/rauc/swupdate | 统一抽象 ota_begin/write/finish/confirm/rollback | 镜像签名/校验；双分区/恢复模式；断电保护；版本/兼容；防回滚 |
| OLED/TFT 显示驱动 | ESP32: esp_lcd/Adafruit；STM32: HAL SPI + 驱动 IC；RP2040: Pico SDK/Adafruit；Zephyr: display API；AVR: U8g2/Adafruit_GFX；8051: 软件 I2C/SPI 驱动；MSP430: U8g2/驱动；Linux: fbtft/DRM 或用户态 SPI | 统一抽象 display_init/draw_pixel/flush | SPI/I2C/并口接口；初始化序列；显存/刷新率；字库/UTF-8；引脚/电平 |
| GPIO 中断 | ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events | 统一抽象 pin_enable_irq(edge, cb) | 中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：DMA 传输
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台外设/寄存器对照「DMA 传输」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量。
- 边界条件：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「DMA 传输」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA 传输」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 跨平台外设/寄存器对照官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-cross-peripheral-api-003](./r01-cross-peripheral-api-003.md)

---

**上一篇**：[跨平台错误码对照模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32 / STM32](./r01-cross-error-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM3](./r01-cross-peripheral-api-002.md)
