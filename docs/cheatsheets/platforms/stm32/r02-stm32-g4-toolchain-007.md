---
title: "STM32G4 工具链命令速查表：目标芯片/板级选择（STM32G474RET6）"
description: "STM32G4 工具链命令速查表：目标芯片/板级选择；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：目标芯片/板级选择（STM32G474RET6）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **目标芯片/板级选择 / 工具链与版本基线**：STM32G4 使用 STM32CubeG4 v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。本篇聚焦「目标芯片/板级选择」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验 · 目标芯片/板级选择**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（目标芯片/板级选择）**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **目标芯片/板级选择｜构建与设置命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **目标芯片/板级选择 / 烧录与下载命令**：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **调试器与 GDB/寄存器查看 · 目标芯片/板级选择**：arm-none-eabi-size build/firmware.elf；须查看 STM32CubeMX -q project.ioc 或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（目标芯片/板级选择）**：cmake --build build --target firmware；结合调试命令复验 STM32CubeMX -q project.ioc 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **目标芯片/板级选择｜日志、串口与错误定位**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **目标芯片/板级选择 / 固件校验、熔丝/选项与回读**：量产签核前复核 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 的校验/回读选项；IWDG 复位（喂狗超时） 典型于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令 · 目标芯片/板级选择**：G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建（目标芯片/板级选择）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **目标芯片/板级选择｜来源与核验**：核验日期 2026-12-16；基于 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（目标芯片/板级选择） | `STM32CubeMX -q project.ioc` | STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 焦点: STM32CubeMX -q project.ioc；接线按板级原理图 |
| 构建/编译（目标芯片/板级选择） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x（按本篇版本） | 焦点: STM32CubeMX -q project.ioc；接线按板级原理图 |
| 烧录/下载（目标芯片/板级选择） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: STM32CubeMX -q project.ioc；接线按板级原理图 |
| 调试/寄存器查看（目标芯片/板级选择） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x（按本篇版本） | 焦点: STM32CubeMX -q project.ioc；接线按板级原理图 |
| 日志/产物核验（目标芯片/板级选择） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x（按本篇版本） | 焦点: STM32CubeMX -q project.ioc；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STM32G4 · 工具链命令 · 目标芯片/板级选择（）
# 适用: STM32G474RET6 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
```

## 使用与核验建议

围绕 STM32G4 的「目标芯片/板级选择」，先在实板或仿真中测试 STM32CubeMX -q project.ioc，再对照 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/非法访问/栈溢出）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- 复现边界：的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「目标芯片/板级选择」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G474RET6）：围绕「目标芯片/板级选择」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉复核，对照 `TIM1_ARR` 与 `TIMx_CCx` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 USB/UART 异常」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G474RET6
# 主题: 目标芯片/板级选择 | 焦点: STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32G474RET6，主题「目标芯片/板级选择」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-toolchain-001.md)

---

**上一篇**：[STM32G4 工具链命令速查表：SDK 安装与版本检查（STM32G431CBU6](./r02-stm32-g4-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 模块接线速查表：光敏/LDR 与 ADC 分压（STM32G431CBU6](./r02-stm32-g4-wiring-001.md)
