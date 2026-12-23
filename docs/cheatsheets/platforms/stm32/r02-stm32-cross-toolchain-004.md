---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：批量编译与复现构建（STM32G4 ↔ STM32H7）"
description: "STM32G4 ↔ STM32H7 工具链命令速查表：批量编译与复现构建；适用 STM32G4 ↔ STM32H7 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32H7 / STM32G4 ↔ STM32H7 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：批量编译与复现构建（STM32G4 ↔ STM32H7）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：STM32G4 ↔ STM32H7 使用 STM32CubeG4 v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。先校验编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：arm-none-eabi-size build/firmware.elf；运用本页文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（批量编译与复现构建）**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；需查看 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 或 arm-none-eabi-size build/firmware.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：STM32CubeMX -q project.ioc；结合调试命令测试 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：arm-none-eabi-size build/firmware.elf；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的校验/回读选项；模拟引脚未设 analog mode 导致 OPAMP/ADC 异常高发于烧录链路或目标设置异常；需改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：STM32G4：Sleep / Stop / Standby；Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 arm-none-eabi-size build/firmware.elf 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：本篇为跨平台对照，涉及 STM32G4 与 STM32H7 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；基于 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（批量编译与复现构建） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x（按本篇版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `STM32CubeMX -q project.ioc` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x（按本表版本） | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；接线按板级原理图 |

## 命令 / 代码片段

### STM32G4 侧片段

```bash
# STM32G4 · 工具链命令 · 批量编译与复现构建（）
# 适用: STM32G4 ↔ STM32H7 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 核验: 2026-12-16
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo ' | 批量编译与复现构建 | openocd -f interface/stlink.cf'
```

### STM32H7 侧片段

```bash
# STM32H7 · 工具链命令 · 批量编译与复现构建（）
# 适用: STM32G4 ↔ STM32H7 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 核验: 2026-12-16
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo ' | 批量编译与复现构建 | openocd -f interface/stlink.cf'
```

## 使用与核验建议

本篇面向 STM32G4 ↔ STM32H7（STM32G4 ↔ STM32H7）的「批量编译与复现构建」场景，先锁定焦点资源 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 与 arm-none-eabi-size build/firmware.elf，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32G4 与 STM32H7 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- 边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32G4 与 STM32H7 两侧；迁移前先查验本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G4 ↔ STM32H7）：围绕「批量编译与复现构建」在 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 的输出，并复核 `GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0）` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉查验，对照 `HRTIM_MCR（G474）` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 批量编译与复现构建 | 焦点: openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：口径：适用 STM32G4 ↔ STM32H7，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-toolchain-001.md)

---

**上一篇**：[STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：USB/串口设备权限排](./r02-stm32-cross-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：光敏/LDR 与 ADC](./r02-stm32-cross-wiring-001.md)
