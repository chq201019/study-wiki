---
title: "跨平台引脚复用与电气外设/寄存器速查表：跨平台 DMA（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气外设/寄存器速查表：跨平台 DMA；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台引脚复用与电气外设/寄存器速查表：跨平台 DMA（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台 DMA**：关键寄存器/接口 ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine；配置与用法：无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射；易错/边界：迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐。
2. **电源域 / 上电时序** 寄存器组：ESP32 3.3V/1.8V 多电源域；STM32 VDD/VDDA/VBAT/VCAP；RP2040 3.3V/1.1V core（内部稳压）；nRF VDD/DC-DC；AVR VCC/AVCC；8051 VCC；MSP430 1.8–3.6V；Linux 多路 PMIC/DDR；使用要点：按电源域设计去耦/上电时序/复位；模拟与数字电源隔离；限制条件：VCAP/内核电压引脚电容缺失会异常；VDDA/VREF 噪声影响 ADC；上电浪涌/掉电顺序/复位保持时间；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台 SPI 配置** — 配置入口 ESP32 spi_bus_initialize/spi_device_transmit；STM32 HAL_SPI_Transmit；RP2040 spi_write_blocking；nRF SPIM；AVR SPCR/SPDR；8051 软件/STC8 SPCTL；MSP430 UCB SPI；Linux /dev/spidev；CPOL/CPHA 模式、位宽 8/16-bit、片选软件/硬件、最高频率；边界条件：模式不匹配导致数据错位；CS 上拉防误选；长线降频；回环 MOSI-MISO 测试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **内存架构 / DMA 可达性**：关键寄存器/接口 ESP32 SRAM/PSRAM（DMA 能力受限）；STM32 SRAM/CCM/TCM（DMA 可达性不同）；RP2040 SRAM（统一）；nRF RAM（EasyDMA 区域）；AVR SRAM 小；8051 DATA/XDATA/CODE 分离；MSP430 RAM 小；Linux 系统内存/CMA；配置与用法：明确 DMA 可访问的内存区域、对齐、缓存一致性与生命周期；易错/边界：把 PSRAM/CCM 缓冲交给 DMA 会失败或变慢；Cache 一致性需 clean/invalidate；栈/堆大小与溢出。
5. **USB 控制器** 寄存器组：ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器；使用要点：统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举；限制条件：D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用；初始化前先确认外设时钟/引脚复用与复位值。
6. **触摸 / 电容传感** — 配置入口 ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C；电容触摸受湿度/地平面/覆盖层/走线影响；边界条件：需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台低功耗**：关键寄存器/接口 ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend；配置与用法：各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化；易错/边界：实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设。
8. **启动 ROM / Bootloader / 安全启动** 寄存器组：ESP32 ROM boot + 二级 bootloader + 分区表 + 安全启动/Flash 加密；STM32 ROM bootloader（USART/USB/DFU）+ BOOT0/BOOT1；RP2040 Bootrom + BOOTSEL + UF2；nRF MCUboot/DFU；AVR bootloader/fuse；8051 ISP/冷启动；MSP430 BSL/SBW；Linux U-Boot/UEFI/SPL；使用要点：保留恢复/救砖入口；升级流程需要回滚/签名；限制条件：误烧 eFuse/OTP/RDP/APPROTECT/熔丝/选项字节可能导致不可恢复；启动配置/镜像地址/校验；初始化前先确认外设时钟/引脚复用与复位值。
9. **比较器 / 运放 / 模拟前端** — 配置入口 ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；用于阈值检测/过零检测/传感器放大/低功耗唤醒；边界条件：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **低功耗定时 / RTC 唤醒**：关键寄存器/接口 ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；配置与用法：低功耗定时器需独立时钟域（32.768kHz）与唤醒源；易错/边界：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流。
11. **中断控制器 / 优先级** 寄存器组：ESP32 Xtensa/PLIC + GPIO 中断分配；STM32 NVIC（分组/优先级）；RP2040 NVIC（M0+ 简化/ M33）；nRF NVIC + EGU；AVR 固定向量/PCINT；8051 固定向量/2级（STC 4级）；MSP430 向量/可屏蔽优先级；Linux IRQ/中断线程化；使用要点：统一抽象中断入口；区分硬件优先级与 RTOS 临界区；限制条件：向量表地址/中断号；共享中断源清标志；ISR 中不能阻塞；RTOS 优先级限制/FromISR；初始化前先确认外设时钟/引脚复用与复位值。
12. **硬件加密 / 随机数** — 配置入口 ESP32 AES/SHA/RSA/HMAC/RNG + eFuse；STM32 RNG/CRYP/HASH/PKA（按系列）；RP2040 无硬件加密（RP2350 有 SHA256/OTP/安全启动）；nRF Cryptocell/AAR/CCM/RNG（按型号）；AVR/8051/MSP430 无/软件；Linux 内核 crypto/TPM/ATECC 外置；安全启动/固件签名/密钥存储方案需整体设计；边界条件：不要自创加密算法；密钥不能硬编码明文；TRNG 需健康测试/熵源；安全启动会改变烧录/调试流程；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台 DMA | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine | 无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射 | 迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐 |
| 电源域 / 上电时序 | ESP32 3.3V/1.8V 多电源域；STM32 VDD/VDDA/VBAT/VCAP；RP2040 3.3V/1.1V core（内部稳压）；nRF VDD/DC-DC；AVR VCC/AVCC；8051 VCC；MSP430 1.8–3.6V；Linux 多路 PMIC/DDR | 按电源域设计去耦/上电时序/复位；模拟与数字电源隔离 | VCAP/内核电压引脚电容缺失会异常；VDDA/VREF 噪声影响 ADC；上电浪涌/掉电顺序/复位保持时间 |
| 跨平台 SPI 配置 | ESP32 spi_bus_initialize/spi_device_transmit；STM32 HAL_SPI_Transmit；RP2040 spi_write_blocking；nRF SPIM；AVR SPCR/SPDR；8051 软件/STC8 SPCTL；MSP430 UCB SPI；Linux /dev/spidev | CPOL/CPHA 模式、位宽 8/16-bit、片选软件/硬件、最高频率 | 模式不匹配导致数据错位；CS 上拉防误选；长线降频；回环 MOSI-MISO 测试 |
| 内存架构 / DMA 可达性 | ESP32 SRAM/PSRAM（DMA 能力受限）；STM32 SRAM/CCM/TCM（DMA 可达性不同）；RP2040 SRAM（统一）；nRF RAM（EasyDMA 区域）；AVR SRAM 小；8051 DATA/XDATA/CODE 分离；MSP430 RAM 小；Linux 系统内存/CMA | 明确 DMA 可访问的内存区域、对齐、缓存一致性与生命周期 | 把 PSRAM/CCM 缓冲交给 DMA 会失败或变慢；Cache 一致性需 clean/invalidate；栈/堆大小与溢出 |
| USB 控制器 | ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器 | 统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举 | D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用 |
| 触摸 / 电容传感 | ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C | 电容触摸受湿度/地平面/覆盖层/走线影响 | 需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：跨平台 DMA
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台引脚复用与电气的「跨平台 DMA」检查单：硬件上先查 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐。
- 边界条件：VCAP/内核电压引脚电容缺失会异常；VDDA/VREF 噪声影响 ADC；上电浪涌/掉电顺序/复位保持时间。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「跨平台 DMA」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台 DMA」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-pin-periph-001](./r01-cross-pin-periph-001.md)

---

**上一篇**：[跨平台引脚复用与电气外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / S](./r01-cross-pin-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气引脚映射速查表：串口/总线默认引脚（跨平台引脚复用与电气）（ESP32-S](./r01-cross-pin-pinout-001.md)
