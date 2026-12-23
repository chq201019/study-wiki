---
title: "STM32 跨系列移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32 跨系列移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与实时性**：源（STM32F1）STM32F1 中断/RTOS：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；目标（STM32L4/L4+）STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
2. **烧录与调试** — STM32F1 侧：STM32F1：`STM32CubeMX -q project.ioc`；STM32L4/L4+ 侧：STM32L4/L4+：`STM32CubeMX -q project.ioc`；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
3. **存储与配置迁移**：源（STM32F1）STM32F1：64–512 KB Flash，20–64 KB SRAM（按型号）；目标（STM32L4/L4+）STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
4. **安全/量产配置与回归归档** — STM32F1 侧：STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；STM32L4/L4+ 侧：STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **GPIO 与外设 API**：源（STM32F1）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；目标（STM32L4/L4+）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
6. **时钟与主频** — STM32F1 侧：STM32F1：Cortex-M3 72 MHz；STM32L4/L4+ 侧：STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
7. **工具链构建**：源（STM32F1）STM32F1：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；目标（STM32L4/L4+）STM32L4/L4+：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
8. **串口与总线引脚** — STM32F1 侧：STM32F1：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；STM32L4/L4+ 侧：STM32L4/L4+：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
9. **回归验证与验收**：源（STM32F1）源平台基线：STM32F1；目标（STM32L4/L4+）目标平台：STM32L4/L4+；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
10. **DMA、缓存与内存** — STM32F1 侧：STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32L4/L4+ 侧：STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
11. **串口日志与可观测性**：源（STM32F1）STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；目标（STM32L4/L4+）STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
12. **外设寄存器模型** — STM32F1 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；STM32L4/L4+ 侧：目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。

## 对照表

| 迁移项 | 源平台：STM32F1 | 目标平台：STM32L4/L4+ | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断优先级与实时性 | STM32F1 中断/RTOS：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 | STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 烧录与调试 | STM32F1：'STM32CubeMX -q project.ioc' | STM32L4/L4+：'STM32CubeMX -q project.ioc' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 存储与配置迁移 | STM32F1：64–512 KB Flash，20–64 KB SRAM（按型号） | STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 安全/量产配置与回归归档 | STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 | STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| GPIO 与外设 API | STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码 |
| 时钟与主频 | STM32F1：Cortex-M3 72 MHz | STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |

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

用于 STM32 跨系列项目评审时，可按「从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：**中断优先级与实时性**：源（STM32F1）STM32F1 中断/RTOS：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；目标（STM32L4/L4+）STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x；迁移动作。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F1 迁到 STM32L4/L4+）

- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-cross-porting-002](./r01-stm32-cross-porting-002.md)

---

**上一篇**：[STM32 跨系列引脚映射速查表：PC13（STM32 F0/F1/F2/F3/F4/F7/G](./r01-stm32-cross-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM](./r01-stm32-cross-porting-002.md)
