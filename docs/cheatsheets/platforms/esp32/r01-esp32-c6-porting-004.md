---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C6-MINI-1）"
description: "ESP32-C6 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与实时性**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4 中断/RTOS：ESP-IDF v5.5.x（按型号支持矩阵）；目标（ESP32-S3）ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
2. **低功耗与唤醒** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍，按 SDK 低功耗模式配置；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
3. **烧录与调试**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：`idf.py set-target esp32c6`；目标（ESP32-S3）ESP32-S3：`idf.py set-target esp32s3`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
4. **时钟与主频** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
5. **外设寄存器模型**：源（ESP32-C2/C5/C61/H2/P4）源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-S3）目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **串口与总线引脚** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO16/GPIO17；ESP32-S3 侧：ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
7. **DMA、缓存与内存**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4 内存/存储：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；目标（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **引脚/排针映射** — ESP32-C2/C5/C61/H2/P4 侧：源 ESP32-C2/C5/C61/H2/P4 代表引脚：GPIO0、GPIO1、GPIO2；ESP32-S3 侧：目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。
9. **ADC/PWM/定时器精度**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：12-bit SAR ADC（通道数与通道映射按型号数据手册）；目标（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **GPIO 上电默认态与输出驱动** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 上电默认：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；输出能力见数据手册；ESP32-S3 侧：ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **量产与恢复路径**：源（ESP32-C2/C5/C61/H2/P4）源平台：ESP32-C2/C5/C61/H2/P4；目标（ESP32-S3）目标平台：ESP32-S3；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
12. **启动配置与下载** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 启动/调试：GPIO9、USB Serial/JTAG（按型号）；ESP32-S3 侧：ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。

## 对照表

| 迁移项 | 源平台：ESP32-C2/C5/C61/H2/P4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断优先级与实时性 | ESP32-C2/C5/C61/H2/P4 中断/RTOS：ESP-IDF v5.5.x（按型号支持矩阵） | ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 低功耗与唤醒 | ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍，按 SDK 低功耗模式配置 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 烧录与调试 | ESP32-C2/C5/C61/H2/P4：'idf.py set-target esp32c6' | ESP32-S3：'idf.py set-target esp32s3' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 时钟与主频 | ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 外设寄存器模型 | 源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 串口与总线引脚 | ESP32-C2/C5/C61/H2/P4：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO16/GPIO17 | ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |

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

在 ESP32-C6-MINI-1 上落实「从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**中断优先级与实时性**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4 中断/RTOS：ESP-IDF v5.5.x（按型号支持矩阵）；目标（ESP32-S3）ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3）

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-c6-porting-003](./r01-esp32-c6-porting-003.md)

---

**上一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2](./r01-esp32-c6-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：ADC/PWM](./r01-esp32-c6-porting-005.md)
