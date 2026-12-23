---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口与总线引脚**：源（ESP32-S3）ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；目标（ESP32-C3）ESP32-C3：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO21/GPIO20；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
2. **时钟与主频** — ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；ESP32-C3 侧：ESP32-C3：RISC-V 单核 160 MHz（RV32IMC）；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
3. **串口日志与可观测性**：源（ESP32-S3）ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；目标（ESP32-C3）ESP32-C3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
4. **引脚/排针映射** — ESP32-S3 侧：源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；ESP32-C3 侧：目标 ESP32-C3 代表引脚：GPIO0、GPIO1、GPIO2；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 复核。
5. **低功耗与唤醒**：源（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；目标（ESP32-C3）ESP32-C3：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
6. **中断与定时器** — ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系；ESP32-C3 侧：ESP32-C3：RISC-V 单核 160 MHz（RV32IMC） 的中断/定时器体系；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
7. **UART/I2C/SPI 外设参数**：源（ESP32-S3）ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-C3）ESP32-C3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
8. **安全/量产配置与回归归档** — ESP32-S3 侧：ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32-C3 侧：ESP32-C3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
9. **ADC/PWM/定时器精度**：源（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；目标（ESP32-C3）ESP32-C3：12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **启动配置与下载** — ESP32-S3 侧：ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；ESP32-C3 侧：ESP32-C3 启动/调试：GPIO9、GPIO18/19（USB Serial/JTAG）；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
11. **DMA、缓存与内存**：源（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；目标（ESP32-C3）ESP32-C3 内存/存储：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **烧录与调试** — ESP32-S3 侧：ESP32-S3：`idf.py set-target esp32s3`；ESP32-C3 侧：ESP32-C3：`idf.py set-target esp32c3`；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。

## 对照表

| 迁移项 | 源平台：ESP32-S3 | 目标平台：ESP32-C3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 串口与总线引脚 | ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18 | ESP32-C3：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO21/GPIO20 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 时钟与主频 | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | ESP32-C3：RISC-V 单核 160 MHz（RV32IMC） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 串口日志与可观测性 | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 引脚/排针映射 | 源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 目标 ESP32-C3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 复核 |
| 低功耗与唤醒 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置 | ESP32-C3：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 中断与定时器 | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系 | ESP32-C3：RISC-V 单核 160 MHz（RV32IMC） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-C3
# 主题：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲
# 安装/版本检查（ESP-IDF v5.5.x）
idf.py --version && python3 --version
# 设置目标芯片（ESP-IDF v5.5.x）
idf.py set-target esp32c3
# 工程配置（ESP-IDF v5.5.x）
idf.py menuconfig
# 配置另存/对比（ESP-IDF v5.5.x）
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

把本表当作 ESP32-S3 的「从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲」检查单：硬件上先查 ESP32-S3-DevKitC-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**串口与总线引脚**：源（ESP32-S3）ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；目标（ESP32-C3）ESP32-C3：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO21/GPIO20；迁移动。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-S3 迁到 ESP32-C3）

- 从 ESP32-S3 迁到 ESP32-C3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-s3-porting-003](./r01-esp32-s3-porting-003.md)

---

**上一篇**：[ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：ADC/PWM](./r01-esp32-s3-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP](./r01-esp32-s3-porting-007.md)
