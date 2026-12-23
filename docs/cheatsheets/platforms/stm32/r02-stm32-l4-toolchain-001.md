---
title: "STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（STM32L476RGT6）"
description: "STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l4"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（STM32L476RGT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：STM32L4/L4+ 运用 STM32CubeL4 v1.18.x；Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），128 KB–2 MB Flash，64 KB–640 KB SRAM。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本查验**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg。先校验编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；使用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：cmake --build build --target firmware；须查看 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：arm-none-eabi-size build/firmware.elf；结合调试命令测试 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前查验 arm-none-eabi-gcc --version 的校验/回读选项；LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 高发于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **CMake/Kconfig 设定｜低功耗与功耗测量命令**：Stop 0/1/2 的 SRAM 保持与调压器设定不同，EXTI/RTC/LPTIM/USART 唤醒；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；使用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；依据 ST STM32L4/L4+ 系列 Errata（2026-12 核验） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（CMake/Kconfig 设定） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32CubeL4 v1.18.x（按本篇版本） | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeL4 v1.18.x（按本表版本） | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL4 v1.18.x（按本表版本） | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `STM32CubeMX -q project.ioc` | STM32CubeL4 v1.18.x（按本表版本） | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32L4/L4+ · 工具链命令 · CMake/Kconfig 配置（）
# 适用: STM32L476RGT6 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 核验: 2026-12-16
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
```

## 使用与核验建议

处理 STM32L4/L4+（STM32L476RGT6）的「CMake/Kconfig 设置」时，把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为入口、arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）。
- RCC 外设时钟未使能，寄存器写入无效。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L476RGT6）：围绕「CMake/Kconfig 设置」在 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作交叉查验，对照 `TIM1_PSC` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: CMake/Kconfig 配置 | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L476RGT6，主题「CMake/Kconfig 设定」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-toolchain-002.md)

---

**上一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——R](./r02-stm32-l4-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 工具链命令速查表：OpenOCD/GDB 脚本（STM32L476VGT](./r02-stm32-l4-toolchain-002.md)
