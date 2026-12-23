---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM/定时器精度**：源（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；目标（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
2. **GPIO 上电默认态与输出驱动** — ESP32-S3 侧：ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册；STM32F4 侧：STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册；从 ESP32-S3 迁到 STM32F4 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
3. **中断与定时器**：源（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系；目标（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **安全/量产配置与回归归档** — ESP32-S3 侧：ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；STM32F4 侧：STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；从 ESP32-S3 迁到 STM32F4 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **DMA、缓存与内存**：源（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；目标（STM32F4）STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
6. **时钟与主频** — ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；STM32F4 侧：STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；从 ESP32-S3 迁到 STM32F4 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
7. **低功耗与唤醒**：源（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；目标（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
8. **量产与恢复路径** — ESP32-S3 侧：源平台：ESP32-S3；STM32F4 侧：目标平台：STM32F4；从 ESP32-S3 迁到 STM32F4 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
9. **引脚/排针映射**：源（ESP32-S3）源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；目标（STM32F4）目标 STM32F4 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19 复核。
10. **烧录与调试** — ESP32-S3 侧：ESP32-S3：`idf.py set-target esp32s3`；STM32F4 侧：STM32F4：`STM32CubeMX -q project.ioc`；从 ESP32-S3 迁到 STM32F4 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
11. **引脚复用表与原理图核对**：源（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；目标（STM32F4）STM32F4 引脚示例：PA0、PA1、PA2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
12. **串口与总线引脚** — ESP32-S3 侧：ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；STM32F4 侧：STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；从 ESP32-S3 迁到 STM32F4 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。

## 对照表

| 迁移项 | 源平台：ESP32-S3 | 目标平台：STM32F4 | 迁移动作/验收 |
| --- | --- | --- | --- |
| ADC/PWM/定时器精度 | ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| GPIO 上电默认态与输出驱动 | ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册 | STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 中断与定时器 | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系 | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 安全/量产配置与回归归档 | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| DMA、缓存与内存 | ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 时钟与主频 | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32F4
# 主题：从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设
# 工具链版本（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeMX 生成（STM32CubeMX v6.14.x）
STM32CubeMX -q project.ioc
# CubeIDE 无头构建（STM32CubeIDE v1.19.x）
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# CMake 配置构建（CMake 3.25+ / Ninja 1.11+）
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
```

## 使用与核验建议

本表用于 ESP32-S3 的「从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设」核对：先确认供电/共地与 ESP32-S3-WROOM-1 N16R8 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**ADC/PWM/定时器精度**：源（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；目标（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；迁移动作/验收：核。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-S3 迁到 STM32F4）

- 从 ESP32-S3 迁到 STM32F4 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-S3 迁到 STM32F4 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-S3 迁到 STM32F4 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-S3 迁到 STM32F4 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-S3 迁到 STM32F4 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-esp32-s3-porting-001](./r01-esp32-s3-porting-001.md)

---

**上一篇**：[ESP32-S3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP](./r01-esp32-s3-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲](./r01-esp32-s3-porting-006.md)
