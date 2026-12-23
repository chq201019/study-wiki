---
title: "跨平台引脚复用与电气 API 对照速查表：I2C 读写（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气 API 对照速查表：I2C 读写；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气 API 对照速查表：I2C 读写（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：API 对照（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 读写**：平台 A/寄存器：`ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2`；平台 B/SDK：`统一抽象 i2c_write(addr, reg, data)/i2c_read`；差异/注意：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK。
2. **文件系统/配置存储** — 平台 A/寄存器写法：各平台 FatFs/LittleFS/SPIFFS/Linux 文件系统；ESP32 partition；STM32 SD/Flash；RP2040 Flash/SD；Zephyr LittleFS；AVR/8051/MSP430 简单 EEPROM/FRAM 或外挂；Linux ext4/vfat；平台 B/SDK 写法：统一抽象 fs_mount/fs_read/fs_write/fs_sync；迁移边界：FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用；注意初始化顺序/时钟与错误返回。
3. **ADC 采样**：平台 A/寄存器 → ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio；平台 B/SDK → 统一抽象 adc_read(channel) 返回电压/原始值；关键差异：分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲；封装时保留统一错误码与超时。
4. **DMA 传输**：平台 A/寄存器：`ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动`；平台 B/SDK：`统一抽象 dma_start(periph, buf, len, cb)`；差异/注意：通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量。
5. **定时/日历 RTC** — 平台 A/寄存器写法：ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP；平台 B/SDK 写法：统一抽象 rtc_set/get + 定时唤醒；迁移边界：RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步；注意初始化顺序/时钟与错误返回。
6. **调试/回溯信息**：平台 A/寄存器 → ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace；平台 B/SDK → 统一抽象 fault_dump 输出 PC/LR/栈回溯到日志；关键差异：保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash；封装时保留统一错误码与超时。
7. **Flash/NVS 存储**：平台 A/寄存器：`ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；Zephyr NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 Flash/FRAM；Linux 文件系统`；平台 B/SDK：`统一抽象 kv_set/kv_get 或块存储接口`；差异/注意：擦除粒度/寿命/掉电保护；Flash 写阻塞/看门狗；版本化/CRC/双备份；FRAM 等待周期/MPU。
8. **NVS/键值存储** — 平台 A/寄存器写法：ESP32: nvs_open/nvs_set_str/nvs_commit；STM32: 自行 Flash/EEPROM 模拟；RP2040: LittleFS/Flash 读写；Zephyr: nvs_write/nvs_read；AVR: EEPROM.read/write；8051: IAP/EEPROM；MSP430: FRAM/FlashCtl；Linux: 文件/sqlite/环境文件；平台 B/SDK 写法：统一抽象 kv_init/kv_set/kv_get/kv_delete；迁移边界：掉电保护/CRC/版本；擦除粒度；key 长度；寿命/磨损均衡；默认值/错误码；注意初始化顺序/时钟与错误返回。
9. **固件升级 OTA/DFU**：平台 A/寄存器 → ESP32 OTA（esp_ota）+ 分区回滚；STM32 IAP/USB DFU/UART bootloader；RP2040 UF2/BOOTSEL；nRF MCUboot/DFU；AVR bootloader（Optiboot/Caterina）；8051 STC ISP；MSP430 BSL；Linux A/B rootfs/apt；平台 B/SDK → 统一抽象 upgrade_begin/write/commit + 版本/签名/回滚；关键差异：双分区/回滚/断电恢复；签名校验/安全启动；传输完整性；升级期间不掉电；版本兼容/配置迁移；封装时保留统一错误码与超时。
10. **PWM 电机/舵机控制**：平台 A/寄存器：`ESP32: LEDC/MCPWM；STM32: TIM PWM/互补；RP2040: PWM/PIO；Zephyr: pwm_set_dt；AVR: Timer1 PWM；8051: PCA/PWM；MSP430: Timer_A PWM；Linux: sysfs PWM/舵机 HAT`；平台 B/SDK：`统一抽象 motor_set(left, right)/servo_set(angle)`；差异/注意：PWM 频率/死区/极性；电机驱动/续流；舵机 50Hz 脉宽；电源独立/共地；限位/斜坡。
11. **低功耗进入/唤醒配置** — 平台 A/寄存器写法：ESP32: esp_sleep_enable_* + esp_deep_sleep_start；STM32: HAL_PWR_EnterSTOPMode/STANDBY + RTC wakeup；RP2040: sleep_goto_dormant；Zephyr: pm_state_force；AVR: sleep_cpu + SMCR；8051: PCON IDL/PD；MSP430: LPM3/4 + interrupts；Linux: suspend/rtcwake；平台 B/SDK 写法：统一抽象 sleep_enter(mode, wakeup_ms/pin)；迁移边界：可关闭时钟域/唤醒源；唤醒后恢复时钟/外设；外设漏电；测量电流；注意初始化顺序/时钟与错误返回。
12. **GPIO 中断**：平台 A/寄存器 → ESP-IDF gpio_isr_handler_add；STM32 HAL_GPIO_EXTI_Callback；RP2040 gpio_set_irq_enabled_with_callback；Zephyr gpio_pin_interrupt_configure_dt + callback；AVR EICRA/EIMSK 或 PCINT；8051 IE/TCON/ITx；MSP430 PxIES/PxIE/PxIV；Linux gpiolib cdev edge events；平台 B/SDK → 统一抽象 pin_enable_irq(edge, cb)；关键差异：中断向量/共享/清除方式不同；ISR 简短；共享引脚中断需判源；Linux 延迟非实时；消抖；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（平台 A/寄存器） | API B（平台 B/SDK） | 差异/注意 |
| --- | --- | --- | --- |
| I2C 读写 | ESP-IDF i2c_master_transmit/receive；STM32 HAL_I2C_Mem_Write/Read；RP2040 i2c_write_blocking；Zephyr i2c_write_dt/read_dt；AVR TWI 状态机/Wire；STC 硬件 I2C/软件；MSP430 UCB0；Linux /dev/i2c + ioctl/smbus2 | 统一抽象 i2c_write(addr, reg, data)/i2c_read | 上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK |
| 文件系统/配置存储 | 各平台 FatFs/LittleFS/SPIFFS/Linux 文件系统；ESP32 partition；STM32 SD/Flash；RP2040 Flash/SD；Zephyr LittleFS；AVR/8051/MSP430 简单 EEPROM/FRAM 或外挂；Linux ext4/vfat | 统一抽象 fs_mount/fs_read/fs_write/fs_sync | FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用 |
| ADC 采样 | ESP-IDF adc_oneshot_read + adc_cali；STM32 HAL_ADC_Start/Poll/GetValue；RP2040 adc_read；Zephyr adc_read_async；AVR ADCSRA/ADC；STC ADC_CONTR/ADC_RES；MSP430 ADC10/ADC12；Linux IIO sysfs/libiio | 统一抽象 adc_read(channel) 返回电压/原始值 | 分辨率/参考电压/输入范围（3.3V/5V/1.8V）/衰减/PGA/采样时间/校准；不要超量程；输入滤波/缓冲 |
| DMA 传输 | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA（中断/轮询）；MSP430 DMA；Linux dmaengine/spidev 内核驱动 | 统一抽象 dma_start(periph, buf, len, cb) | 通道/请求映射复杂；缓冲生命周期/对齐；Cache 一致性（F7/H7）；无 DMA 平台用环形缓冲/中断；吞吐测量 |
| 定时/日历 RTC | ESP32 RTC + NTP/system time；STM32 RTC 外设 + HAL_RTC；RP2040 RTC/alarm；Zephyr RTC/counter；AVR 外接 DS1302/DS3231；8051 DS1302；MSP430 RTC_C；Linux /dev/rtc + NTP/PTP | 统一抽象 rtc_set/get + 定时唤醒 | RTC 供电/晶振 32.768kHz/负载电容；BCD/时间zone；校准；掉电保持；NTP/sntp 同步 |
| 调试/回溯信息 | ESP32: esp_backtrace_print/addr2line；STM32: HardFault handler + GDB/OpenOCD；RP2040: panic/backtrace + GDB；Zephyr: CONFIG_EXCEPTION_STACK_TRACE + GDB；AVR: 串口/调试器；8051: Keil 模拟器；MSP430: GDB/CCS；Linux: gdb/core/backtrace | 统一抽象 fault_dump 输出 PC/LR/栈回溯到日志 | 保留符号表（.elf）；HardFault 汇编/栈帧；看门狗/复位保存日志到保留 RAM/Flash |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：I2C 读写
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台引脚复用与电气项目评审时，可按「I2C 读写」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：上拉 4.7kΩ 到逻辑电压；地址 7-bit 左移差异；SMBus 限制；时钟拉伸；总线挂死恢复；超时/NACK。
- 边界条件：FAT 兼容性/长文件名；掉电损坏/日志式；Flash 寿命/磨损均衡；库内存占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「I2C 读写」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 读写」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-cross-pin-api-006](./r01-cross-pin-api-006.md)

---

**上一篇**：[跨平台引脚复用与电气 API 对照速查表：USB 设备初始化/收发（ESP32-S3 / STM](./r01-cross-pin-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气 API 对照速查表：GPIO 中断（ESP32-S3 / STM32 /](./r01-cross-pin-api-005.md)
