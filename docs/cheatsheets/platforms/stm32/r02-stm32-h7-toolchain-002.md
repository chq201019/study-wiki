---
title: "STM32H7 工具链命令速查表：OpenOCD/GDB 脚本（STM32H750VBT6）"
description: "STM32H7 工具链命令速查表：OpenOCD/GDB 脚本；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 工具链命令速查表：OpenOCD/GDB 脚本（STM32H750VBT6）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H750VBT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：STM32H7 使用 STM32CubeH7 v1.11.x；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。本表聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（OpenOCD/GDB 脚本）**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先核实编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；运用本页文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设置命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；需查看 cmake --build build --target firmware 或 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；结合调试命令复验 cmake --build build --target firmware 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 STM32CubeMX -q project.ioc 的校验/回读选项；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 典型于烧录链路或目标设置故障；须改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 或外接电流表复验各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；基于 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32H743/H750 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（OpenOCD/GDB 脚本） | `cmake --build build --target firmware` | STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH7 v1.11.x（按本表版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32CubeH7 v1.11.x（按本篇版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32CubeH7 v1.11.x（按本篇版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x（按本篇版本） | 焦点: cmake --build build --target firmware；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32H7 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: STM32H750VBT6 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 核验: 2026-12-16
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo ' | OpenOCD/GDB 脚本 | cmake --build build --target f'
```

## 使用与核验建议

阅读本页后可直接按 STM32H750VBT6 的「OpenOCD/GDB 脚本」比对清单查验 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）。
- RCC 外设时钟未使能，寄存器写入无效。
- 设置边界：cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H750VBT6）：围绕「OpenOCD/GDB 脚本」在 cmake --build build --target firmware 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 作交叉查验，对照 `TIM1_CR1` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H750VBT6
# 主题: OpenOCD/GDB 脚本 | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-toolchain-003.md)

---

**上一篇**：[STM32H7 工具链命令速查表：CMake/Kconfig 配置（STM32H743ZIT6](./r02-stm32-h7-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 工具链命令速查表：USB/串口设备权限排查（STM32H723ZGT6 · R0](./r02-stm32-h7-toolchain-003.md)
