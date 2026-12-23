---
title: "STM32H7 工具链命令速查表：构建与编译命令（STM32H723ZGT6）"
description: "STM32H7 工具链命令速查表：构建与编译命令；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 工具链命令速查表：构建与编译命令（STM32H723ZGT6）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：STM32H7 运用 STM32CubeH7 v1.11.x；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本排查**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；arm-none-eabi-size build/firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：STM32CubeMX -q project.ioc；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（构建与编译命令）**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；需查看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 或 STM32CubeMX -q project.ioc 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：arm-none-eabi-gcc --version；结合调试命令复验 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：STM32CubeMX -q project.ioc；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先比对 cmake --build build --target firmware 的校验/回读选项；双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁） 高发于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 STM32CubeMX -q project.ioc 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（构建与编译命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x（按本表版本） | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `STM32CubeMX -q project.ioc` | STM32CubeH7 v1.11.x（按本表版本） | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `arm-none-eabi-gcc --version` | STM32CubeH7 v1.11.x（按本表版本） | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH7 v1.11.x（按本篇版本） | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32H7 · 工具链命令 · 构建与编译命令（）
# 适用: STM32H723ZGT6 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 核验: 2026-12-16
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
```

## 使用与核验建议

本页面向 STM32H7（STM32H723ZGT6）的「构建与编译命令」场景，先锁定焦点资源 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler 与 STM32CubeMX -q project.ioc，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）。
- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。
- IWDG 复位（喂狗超时）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H723ZGT6）：围绕「构建与编译命令」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc 作交叉复核，对照 `TIM1_CCMR1` 与 `TIMx_CCx` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 构建与编译命令 | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：核验口径：STM32H7 的 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 与 STM32CubeMX -q project.ioc 相关数据来自 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32CubeH7 v1.11.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-toolchain-001.md)

---

**上一篇**：[STM32H7 工具链命令速查表：目标芯片/板级选择（STM32H750VBT6](./r02-stm32-h7-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 模块接线速查表：光敏/LDR 与 ADC 分压（STM32H743ZIT6](./r02-stm32-h7-wiring-001.md)
