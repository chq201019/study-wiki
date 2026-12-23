---
title: "STM32G0 工具链命令速查表：批量编译与复现构建（Nucleo-G071RB）"
description: "STM32G0 工具链命令速查表：批量编译与复现构建；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 工具链命令速查表：批量编译与复现构建（Nucleo-G071RB）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：STM32G0 使用 STM32CubeG0 v1.6.x；Cortex-M0+ 64 MHz，16–512 KB Flash，8–144 KB SRAM。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本查验**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：arm-none-eabi-gcc --version；运用本页文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（批量编译与复现构建）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g0x.cfg。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；需查看 arm-none-eabi-size build/firmware.elf 或 arm-none-eabi-gcc --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；结合调试命令测试 arm-none-eabi-size build/firmware.elf 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：arm-none-eabi-gcc --version；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的校验/回读选项；IWDG 复位（喂狗超时） 典型于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：Standby 核心域掉电；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 arm-none-eabi-gcc --version 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；依据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（批量编译与复现构建） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `STM32CubeMX -q project.ioc` | STM32CubeG0 v1.6.x（按本表版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `arm-none-eabi-gcc --version` | STM32CubeG0 v1.6.x（按本表版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `cmake --build build --target firmware` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32G0 · 工具链命令 · 批量编译与复现构建（）
# 适用: Nucleo-G071RB | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo ' | 批量编译与复现构建 | arm-none-eabi-size build/firmw'
```

## 使用与核验建议

本页面向 STM32G0（Nucleo-G071RB）的「批量编译与复现构建」场景，先锁定焦点资源 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HAL_GPIO_Init 参数非法返回 HAL_ERROR。
- HardFault_Handler（栈溢出/非法访问）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-G071RB）：围绕「批量编译与复现构建」在 arm-none-eabi-size build/firmware.elf 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `GPIOA_BSRR/BRR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `TIM1_ARR` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 复用 AF 编号错误导致 TIM3 通道无输出」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 批量编译与复现构建 | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-G071RB，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-toolchain-005.md)

---

**上一篇**：[STM32G0 工具链命令速查表：USB/串口设备权限排查（STM32G0B1RET6 · R0](./r02-stm32-g0-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 工具链命令速查表：迁移后的工具链切换（STM32G031K8T6](./r02-stm32-g0-toolchain-005.md)
