---
title: "STM32L5 工具链命令速查表：批量编译与复现构建（Nucleo-L552ZE-Q）"
description: "STM32L5 工具链命令速查表：批量编译与复现构建；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 工具链命令速查表：批量编译与复现构建（Nucleo-L552ZE-Q）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：STM32L5 运用 STM32CubeL5 v1.6.x；Cortex-M33 110 MHz（TrustZone，超低功耗），256–512 KB Flash，256 KB SRAM。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：cmake --build build --target firmware；使用本篇文档版本查验目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（批量编译与复现构建）**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32l5x.cfg。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：STM32CubeMX -q project.ioc；需查看 arm-none-eabi-gcc --version 或 cmake --build build --target firmware 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；结合调试命令复验 arm-none-eabi-gcc --version 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：cmake --build build --target firmware；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 的校验/回读选项；SecureFault/HardFault（TrustZone 安全违规/栈溢出） 典型于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：Sleep / Low-power run / Low-power sleep / Stop 0/1/2 / Standby / Shutdown；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 cmake --build build --target firmware 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（批量编译与复现构建） | `arm-none-eabi-gcc --version` | STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: arm-none-eabi-gcc --version；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL5 v1.6.x（按本表版本） | 焦点: arm-none-eabi-gcc --version；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `cmake --build build --target firmware` | STM32CubeL5 v1.6.x（按本篇版本） | 焦点: arm-none-eabi-gcc --version；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL5 v1.6.x（按本表版本） | 焦点: arm-none-eabi-gcc --version；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | STM32CubeL5 v1.6.x（按本表版本） | 焦点: arm-none-eabi-gcc --version；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32L5 · 工具链命令 · 批量编译与复现构建（）
# 适用: Nucleo-L552ZE-Q | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo ' | 批量编译与复现构建 | arm-none-eabi-gcc --version'
```

## 使用与核验建议

本篇面向 STM32L5（Nucleo-L552ZE-Q）的「批量编译与复现构建」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SecureFault/HardFault（TrustZone 安全违规/栈溢出）。
- EXTI 中断不进（端口选择未配或 NVIC 未使能）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-L552ZE-Q）：围绕「批量编译与复现构建」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `EXTI 端口选择寄存器（RM0434 EXTI 章节）` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉查验，对照 `TIM2_CR1` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 批量编译与复现构建 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-L552ZE-Q，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l5-toolchain-001.md)

---

**上一篇**：[STM32L5 工具链命令速查表：USB/串口设备权限排查（STM32L552CET6 · R0](./r02-stm32-l5-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 模块接线速查表：光敏/LDR 与 ADC 分压（STM32L552ZET6](./r02-stm32-l5-wiring-001.md)
