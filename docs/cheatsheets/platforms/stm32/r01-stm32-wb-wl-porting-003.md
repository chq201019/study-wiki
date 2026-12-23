---
title: "STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32WL55JCI6）"
description: "STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设；适用 STM32WL55JCI6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗时钟**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
2. **UART/I2C/SPI 外设参数** — STM32F4 侧：STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；ESP32-S3 侧：ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；从 STM32F4 迁到 ESP32-S3 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
3. **存储与配置迁移**：源（STM32F4）STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（ESP32-S3）ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
4. **外设寄存器模型** — STM32F4 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；ESP32-S3 侧：目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；从 STM32F4 迁到 ESP32-S3 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
5. **串口日志与可观测性**：源（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（ESP32-S3）ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
6. **引脚/排针映射** — STM32F4 侧：源 STM32F4 代表引脚：PA0、PA1、PA2；ESP32-S3 侧：目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；从 STM32F4 迁到 ESP32-S3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。
7. **中断与定时器**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） 的中断/定时器体系；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
8. **电气与逻辑电平** — STM32F4 侧：STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；从 STM32F4 迁到 ESP32-S3 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
9. **低功耗与唤醒**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置；目标（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
10. **ADC/PWM/定时器精度** — STM32F4 侧：STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；ESP32-S3 侧：ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；从 STM32F4 迁到 ESP32-S3 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
11. **启动配置与下载**：源（STM32F4）STM32F4 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；目标（ESP32-S3）ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
12. **DMA、缓存与内存** — STM32F4 侧：STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP32-S3 侧：ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；从 STM32F4 迁到 ESP32-S3 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| RTC/低功耗时钟 | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| UART/I2C/SPI 外设参数 | STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 存储与配置迁移 | STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 外设寄存器模型 | 源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 串口日志与可观测性 | STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 引脚/排针映射 | 源 STM32F4 代表引脚：PA0、PA1、PA2 | 目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-S3
# 主题：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设
# 安装/版本检查（ESP-IDF v5.5.x）
idf.py --version && python3 --version
# 设置目标芯片（ESP-IDF v5.5.x）
idf.py set-target esp32s3
# 工程配置（ESP-IDF v5.5.x）
idf.py menuconfig
# 配置另存/对比（ESP-IDF v5.5.x）
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

排查 STM32WB/WL 的「从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设」问题时，先对照本表确认 STM32WL55JCI6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**RTC/低功耗时钟**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RT。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 ESP32-S3）

- 从 STM32F4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-wb-wl-porting-001](./r01-stm32-wb-wl-porting-001.md)

---

**上一篇**：[STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ST](./r01-stm32-wb-wl-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 工具链命令速查表：st-info 探测（STM32WB55CGU6 · R](./r01-stm32-wb-wl-toolchain-001.md)
