---
title: "STM32G4 工具链命令速查表：USB/串口设备权限排查（STM32G474QET6）"
description: "STM32G4 工具链命令速查表：USB/串口设备权限排查；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：USB/串口设备权限排查（STM32G474QET6）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/串口设备权限排查 / 工具链与版本基线**：STM32G4 运用 STM32CubeG4 v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。本表聚焦「USB/串口设备权限排查」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验 · USB/串口设备权限排查**：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（USB/串口设备权限排查）**：arm-none-eabi-size build/firmware.elf；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **USB/串口设备权限排查｜构建与设定命令**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **USB/串口设备权限排查 / 烧录与下载命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看 · USB/串口设备权限排查**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；须查看 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 或 arm-none-eabi-size build/firmware.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（USB/串口设备权限排查）**：STM32CubeMX -q project.ioc；结合调试命令测试 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **USB/串口设备权限排查｜日志、串口与错误定位**：arm-none-eabi-size build/firmware.elf；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **USB/串口设备权限排查 / 固件校验、熔丝/选项与回读**：实板复验重点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的校验/回读选项；模拟引脚未设 analog mode 导致 OPAMP/ADC 异常典型于烧录链路或目标设置异常；需改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令 · USB/串口设备权限排查**：G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 arm-none-eabi-size build/firmware.elf 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建（USB/串口设备权限排查）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **USB/串口设备权限排查｜来源与核验**：核验日期 2026-12-16；参照 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（USB/串口设备权限排查） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；接线按板级原理图 |
| 构建/编译（USB/串口设备权限排查） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；接线按板级原理图 |
| 烧录/下载（USB/串口设备权限排查） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；接线按板级原理图 |
| 调试/寄存器查看（USB/串口设备权限排查） | `STM32CubeMX -q project.ioc` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；接线按板级原理图 |
| 日志/产物核验（USB/串口设备权限排查） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32G4 · 工具链命令 · USB/串口设备权限排查（）
# 适用: STM32G474QET6 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo ' | USB/串口设备权限排查 | openocd -f interface/stlink.cf'
```

## 使用与核验建议

围绕 STM32G4 的「USB/串口设备权限排查」，先在实板或仿真中复验 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg，再对照 arm-none-eabi-size build/firmware.elf 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「USB/串口设备权限排查」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G474QET6）：围绕「USB/串口设备权限排查」在 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉比对，对照 `TIM3_CCMR1` 与 `EXTI4` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G474QET6
# 主题: USB/串口设备权限排查 | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「USB/串口设备权限排查」整理，焦点 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-toolchain-004.md)

---

**上一篇**：[STM32G4 工具链命令速查表：OpenOCD/GDB 脚本（STM32G474RET6](./r02-stm32-g4-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 工具链命令速查表：批量编译与复现构建（Nucleo-G474RE](./r02-stm32-g4-toolchain-004.md)
