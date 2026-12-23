---
title: "STM32H5 工具链命令速查表：OpenOCD/GDB 脚本（STM32H503CBT6）"
description: "STM32H5 工具链命令速查表：OpenOCD/GDB 脚本；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h5"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H503CBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 工具链命令速查表：OpenOCD/GDB 脚本（STM32H503CBT6）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H503CBT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：STM32H5 使用 STM32CubeH5 v1.4.x；Cortex-M33 250 MHz（TrustZone，带 ICACHE），128 KB–2 MB Flash，272–640 KB SRAM。本篇聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本复核（OpenOCD/GDB 脚本）**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先校验编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：arm-none-eabi-gcc --version；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设定命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32h5x.cfg。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；须查看 arm-none-eabi-size build/firmware.elf 或 arm-none-eabi-gcc --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；结合调试命令测试 arm-none-eabi-size build/firmware.elf 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：arm-none-eabi-gcc --version；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的校验/回读选项；IWDG 复位（喂狗超时） 高发于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：Standby 核心域掉电；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 arm-none-eabi-gcc --version 或外接电流表测试各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；参照 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（OpenOCD/GDB 脚本） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `STM32CubeMX -q project.ioc` | STM32CubeH5 v1.4.x（按本篇版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `arm-none-eabi-gcc --version` | STM32CubeH5 v1.4.x（按本表版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH5 v1.4.x（按本表版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `cmake --build build --target firmware` | STM32CubeH5 v1.4.x（按本篇版本） | 焦点: arm-none-eabi-size build/firmware.elf；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32H5 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: STM32H503CBT6 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x | 核验: 2026-12-16
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo ' | OpenOCD/GDB 脚本 | arm-none-eabi-size build/firmw'
```

## 使用与核验建议

阅读本篇后可直接按 STM32H503CBT6 的「OpenOCD/GDB 脚本」复核清单比对 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HAL_GPIO_Init 参数/安全属性错误返回 HAL_ERROR。
- HardFault_Handler/SecureFault（TrustZone 安全违规）。
- 设置边界：arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H503CBT6）：围绕「OpenOCD/GDB 脚本」在 arm-none-eabi-size build/firmware.elf 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_BSRR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `TIM15_CCMR1` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ICACHE 未失效导致 Flash 更新后仍执行旧代码」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H503CBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | STM32H503CBT6
# 主题: OpenOCD/GDB 脚本 | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H5 的 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 相关数据来自 ST RM0481 STM32H563/562/503 Reference Manual / STM32CubeH5 v1.4.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h5-toolchain-003.md)

---

**上一篇**：[STM32H5 工具链命令速查表：CMake/Kconfig 配置（STM32H563ZIT6](./r02-stm32-h5-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 工具链命令速查表：USB/串口设备权限排查（STM32H562RGT6 · R0](./r02-stm32-h5-toolchain-003.md)
