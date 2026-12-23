---
title: "ESP32-C3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C3-MINI-1）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-C3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C3-MINI-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM/定时器精度**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：12-bit SAR ADC（通道数与通道映射按型号数据手册）；目标（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
2. **RTC/低功耗时钟** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
3. **引脚/排针映射**：源（ESP32-C2/C5/C61/H2/P4）源 ESP32-C2/C5/C61/H2/P4 代表引脚：GPIO0、GPIO1、GPIO2；目标（ESP32-S3）目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。
4. **错误码与诊断** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；ESP32-S3 侧：ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
5. **时钟与主频**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
6. **启动配置与下载** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 启动/调试：GPIO9、USB Serial/JTAG（按型号）；ESP32-S3 侧：ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
7. **安全/量产配置与回归归档**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：ESP-IDF v5.5.x（按型号支持矩阵）；目标（ESP32-S3）ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
8. **中断与定时器** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） 的中断/定时器体系；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
9. **外设寄存器模型**：源（ESP32-C2/C5/C61/H2/P4）源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-S3）目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **低功耗与唤醒** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍，按 SDK 低功耗模式配置；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
11. **GPIO 与外设 API**：源（ESP32-C2/C5/C61/H2/P4）Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；目标（ESP32-S3）Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino-ESP32 实现；保留统一超时/错误码。
12. **烧录与调试** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：`idf.py set-target esp32c6`；ESP32-S3 侧：ESP32-S3：`idf.py set-target esp32s3`；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。

## 对照表

| 迁移项 | 源平台：ESP32-C2/C5/C61/H2/P4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| ADC/PWM/定时器精度 | ESP32-C2/C5/C61/H2/P4：12-bit SAR ADC（通道数与通道映射按型号数据手册） | ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| RTC/低功耗时钟 | ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 引脚/排针映射 | 源 ESP32-C2/C5/C61/H2/P4 代表引脚：GPIO0、GPIO1、GPIO2 | 目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核 |
| 错误码与诊断 | ESP32-C2/C5/C61/H2/P4 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received | ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 时钟与主频 | ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 启动配置与下载 | ESP32-C2/C5/C61/H2/P4 启动/调试：GPIO9、USB Serial/JTAG（按型号） | ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-S3
# 主题：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器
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

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C3 的「从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器」往往牵涉时钟、复用与电平三处约束，ESP32-C3-MINI-1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**ADC/PWM/定时器精度**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：12-bit SAR ADC（通道数与通道映射按型号数据手册）；目标（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；US。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3）

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-c3-porting-006](./r01-esp32-c3-porting-006.md)

---

**上一篇**：[ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：UART/I2](./r01-esp32-c3-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：ADC/PWM](./r01-esp32-c3-porting-005.md)
