---
title: "STM32F1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F103C8T6 (BluePill)）"
description: "STM32F1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射；适用 STM32F103C8T6 (BluePill) 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 (BluePill) / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F103C8T6 (BluePill)）

> **适用型号/版本**：STM32F1（代表型号：STM32F103C8T6 (BluePill)）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6 (BluePill)（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM/定时器精度**：源（STM32F1）STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；目标（STM32L4/L4+）STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
2. **GPIO 上电默认态与输出驱动** — STM32F1 侧：STM32F1 上电默认：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；输出能力见数据手册；STM32L4/L4+ 侧：STM32L4/L4+ 上电默认：1.71–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
3. **GPIO 与外设 API**：源（STM32F1）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；目标（STM32L4/L4+）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
4. **中断与定时器** — STM32F1 侧：STM32F1：Cortex-M3 72 MHz 的中断/定时器体系；STM32L4/L4+ 侧：STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz） 的中断/定时器体系；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
5. **UART/I2C/SPI 外设参数**：源（STM32F1）STM32F1 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32L4/L4+）STM32L4/L4+ 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
6. **低功耗与唤醒** — STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍，按 SDK 低功耗模式配置；STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
7. **存储与配置迁移**：源（STM32F1）STM32F1：64–512 KB Flash，20–64 KB SRAM（按型号）；目标（STM32L4/L4+）STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
8. **错误码与诊断** — STM32F1 侧：STM32F1 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；STM32L4/L4+ 侧：STM32L4/L4+ 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
9. **DMA、缓存与内存**：源（STM32F1）STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号）；目标（STM32L4/L4+）STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
10. **回归验证与验收** — STM32F1 侧：源平台基线：STM32F1；STM32L4/L4+ 侧：目标平台：STM32L4/L4+；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
11. **引脚/排针映射**：源（STM32F1）源 STM32F1 代表引脚：PA0、PA1、PA2；目标（STM32L4/L4+）目标 STM32L4/L4+ 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0351 STM32L4x5/x6 Reference Manual Rev 9 复核。
12. **串口日志与可观测性** — STM32F1 侧：STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；STM32L4/L4+ 侧：STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。

## 对照表

| 迁移项 | 源平台：STM32F1 | 目标平台：STM32L4/L4+ | 迁移动作/验收 |
| --- | --- | --- | --- |
| ADC/PWM/定时器精度 | STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT） | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| GPIO 上电默认态与输出驱动 | STM32F1 上电默认：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；输出能力见数据手册 | STM32L4/L4+ 上电默认：1.71–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| GPIO 与外设 API | STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码 |
| 中断与定时器 | STM32F1：Cortex-M3 72 MHz 的中断/定时器体系 | STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| UART/I2C/SPI 外设参数 | STM32F1 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | STM32L4/L4+ 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 低功耗与唤醒 | STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍，按 SDK 低功耗模式配置 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32L4/L4+
# 主题：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射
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

把本表当作 STM32F1 的「从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射」检查单：硬件上先查 STM32F103C8T6 (BluePill) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**ADC/PWM/定时器精度**：源（STM32F1）STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；目标（STM32L4/L4+）STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F1 迁到 STM32L4/L4+）

- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions
- ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-f1-porting-002](./r01-stm32-f1-porting-002.md)

---

**上一篇**：[STM32F1 引脚映射速查表：PB8（STM32F103RCT6）](./r01-stm32-f1-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-f1-porting-002.md)
