---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-WROVER-E）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚/排针映射**：源（ESP32-S3）源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；目标（ESP32-C3）目标 ESP32-C3 代表引脚：GPIO0、GPIO1、GPIO2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 复核。
2. **存储与配置迁移** — ESP32-S3 侧：ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP32-C3 侧：ESP32-C3：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **烧录与调试**：源（ESP32-S3）ESP32-S3：`idf.py set-target esp32s3`；目标（ESP32-C3）ESP32-C3：`idf.py set-target esp32c3`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
4. **低功耗与唤醒** — ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；ESP32-C3 侧：ESP32-C3：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5，按 SDK 低功耗模式配置；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
5. **工具链构建**：源（ESP32-S3）ESP32-S3：`idf.py --version && python3 --version`；目标（ESP32-C3）ESP32-C3：`idf.py --version && python3 --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
6. **GPIO 上电默认态与输出驱动** — ESP32-S3 侧：ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册；ESP32-C3 侧：ESP32-C3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；输出能力见数据手册；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
7. **引脚复用表与原理图核对**：源（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；目标（ESP32-C3）ESP32-C3 引脚示例：GPIO0、GPIO1、GPIO2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
8. **时钟与主频** — ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；ESP32-C3 侧：ESP32-C3：RISC-V 单核 160 MHz（RV32IMC）；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
9. **外设寄存器模型**：源（ESP32-S3）源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-C3）目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **ADC/PWM/定时器精度** — ESP32-S3 侧：ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；ESP32-C3 侧：ESP32-C3：12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19）；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
11. **回归验证与验收**：源（ESP32-S3）源平台基线：ESP32-S3；目标（ESP32-C3）目标平台：ESP32-C3；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
12. **电气与逻辑电平** — ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；ESP32-C3 侧：ESP32-C3：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；从 ESP32-S3 迁到 ESP32-C3 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。

## 对照表

| 迁移项 | 源平台：ESP32-S3 | 目标平台：ESP32-C3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚/排针映射 | 源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 目标 ESP32-C3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 复核 |
| 存储与配置迁移 | ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | ESP32-C3：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口 | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 烧录与调试 | ESP32-S3：'idf.py set-target esp32s3' | ESP32-C3：'idf.py set-target esp32c3' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 低功耗与唤醒 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置 | ESP32-C3：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 工具链构建 | ESP32-S3：'idf.py --version && python3 --version' | ESP32-C3：'idf.py --version && python3 --version' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| GPIO 上电默认态与输出驱动 | ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册 | ESP32-C3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |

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

排查 ESP32 classic 的「从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲」问题时，先对照本表确认 ESP32-WROVER-E 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**引脚/排针映射**：源（ESP32-S3）源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；目标（ESP32-C3）目标 ESP32-C3 代表引脚：GPIO0、GPIO1、GPIO2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-S3 迁到 ESP32-C3）

- 从 ESP32-S3 迁到 ESP32-C3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-S3 迁到 ESP32-C3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-classic-porting-005](./r01-esp32-classic-porting-005.md)

---

**上一篇**：[ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040](./r01-esp32-classic-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 工具链命令速查表：擦除整片 Flash（ESP32-WROOM-32](./r01-esp32-classic-toolchain-001.md)
