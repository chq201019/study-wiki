---
title: "STM32G0 工具链命令速查表：CMake/Kconfig 配置（STM32G030F6P6）"
description: "STM32G0 工具链命令速查表：CMake/Kconfig 配置；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g0"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 工具链命令速查表：CMake/Kconfig 配置（STM32G030F6P6）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：STM32G0 运用 STM32CubeG0 v1.6.x；Cortex-M0+ 64 MHz，16–512 KB Flash，8–144 KB SRAM。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：arm-none-eabi-size build/firmware.elf；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；需查看 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 或 arm-none-eabi-size build/firmware.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：STM32CubeMX -q project.ioc；结合调试命令复验 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：arm-none-eabi-size build/firmware.elf；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前排查 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的校验/回读选项；GPIO 复用 AF 编号错误导致 TIM3 通道无输出典型于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设定｜低功耗与功耗测量命令**：Standby 核心域掉电；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；使用 arm-none-eabi-size build/firmware.elf 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；基于 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设置） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设定） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `STM32CubeMX -q project.ioc` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `arm-none-eabi-gcc --version` | STM32CubeG0 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32G0 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: STM32G030F6P6 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo ' | CMake/Kconfig 配置 | openocd -f interface/stlink.cf'
```

## 使用与核验建议

处理 STM32G0（STM32G030F6P6）的「CMake/Kconfig 设定」时，把 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 作为入口、arm-none-eabi-size build/firmware.elf 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO 复用 AF 编号错误导致 TIM3 通道无输出。
- Stop 唤醒后时钟未恢复导致 UART 乱码。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G030F6P6）：围绕「CMake/Kconfig 设定」在 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉查验，对照 `TIM1_CR1` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32G030F6P6
# 主题: CMake/Kconfig 配置 | 焦点: openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32G030F6P6，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-toolchain-002.md)

---

**上一篇**：[STM32G0 移植/验证速查表：从 STM32H5 迁到 STM32G0——调试引脚与烧录接口](./r02-stm32-g0-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 工具链命令速查表：OpenOCD/GDB 脚本（STM32G071RBT6](./r02-stm32-g0-toolchain-002.md)
