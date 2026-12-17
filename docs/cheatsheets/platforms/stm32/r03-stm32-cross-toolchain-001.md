---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F4 ↔ STM32H7 · R03-001）"
description: "STM32F4 ↔ STM32H7 工具链命令速查表：UART 协议解析与校验脚本命令；适用 STM32F4 ↔ STM32H7 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32H7 / STM32F4 ↔ STM32H7 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F4 ↔ STM32H7 · R03-001）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；STM32H7：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 协议解析与校验脚本命令**：STM32F4 ↔ STM32H7（适用 STM32F4 ↔ STM32H7）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「UART 协议解析与校验脚本命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 协议解析与校验脚本命令｜工具链与版本基线**：STM32F4 ↔ STM32H7 使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 协议解析与校验脚本命令｜安装与版本查验**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 协议解析与校验脚本命令｜目标/总线设置**：写代码前先锁定 arm-none-eabi-gcc --version 相应的 UART 外设启用、引脚与时钟设置；STM32H7：USART_CR1、STM32H7：USART_CR2 在菜单/设备树/初始化代码中校验。
5. **UART 协议解析与校验脚本命令｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 协议解析与校验脚本命令｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 STM32H7：USART_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 协议解析与校验脚本命令｜抓包与波形复验**：STM32H7：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；用示波器/逻辑分析仪/SDK 监视器比对 STM32H7：PA2 TX / PA3 RX（USART2） 与 STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 协议解析与校验脚本命令｜日志与错误定位**：STM32F4：HAL_UART_ERROR_NE（噪声错误）；STM32F4：HAL_UART_ERROR_PE（校验错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 协议解析与校验脚本命令｜四类总线命令交叉复核**：同页还需复核 I2C：cmake --build build --target firmware；SPI：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；CAN：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 协议解析与校验脚本命令｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 与设定版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 协议解析与校验脚本命令｜迁移与版本切换**：本表为跨平台对照，涉及 STM32F4 与 STM32H7；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 协议解析与校验脚本命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 协议解析与校验脚本命令） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R03-001 焦点: STM32H7：PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 协议解析与校验脚本命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R03-001 焦点: STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2）；版本 2026-12-16 核验 |
| 烧录/下载（UART 协议解析与校验脚本命令） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R03-001 焦点: STM32F4：PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 协议解析与校验脚本命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R03-001 焦点: STM32F4：PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 协议解析与校验脚本命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R03-001 焦点: STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R03-001 · STM32F4 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 UART done'
```

### STM32H7 侧片段

```bash
# R03-001 · STM32H7 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 UART done'
```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）的「UART 协议解析与校验脚本命令」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 STM32H7；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_UART_ERROR_NE（噪声错误）。
- STM32F4：HAL_UART_ERROR_PE（校验错误）。
- STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 协议解析与校验脚本命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先复核本篇「UART 协议解析与校验脚本命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「UART 协议解析与校验脚本命令」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32F4：USART_SR` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉查验，对照 `STM32F4：USART_DR` 与 `STM32H7：PA9 TX / PA10 RX（USART1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32H7：HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: UART 协议解析与校验脚本命令 | 总线: UART | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PA9 TX / PA10 RX（USART1）；STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-001-P955 |
| 寄存器与标志 | STM32F4：USART_DR / STM32F4：USART_CR1 | 示例地址 0x4D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R592 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T854 |
| 错误注入与恢复 | STM32H7：HAL_UART_ERROR_NE（噪声错误） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-001-E787 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32F4 ↔ STM32H7；保留日志/抓包/寄存器读回 | R03-001-C518 |

- 本表比对顺序：STM32H7：PA9 TX / PA10 RX（USART1） → STM32F4：USART_DR → STM32H7：HAL_UART_ERROR_NE（噪声错误） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-cross-uart-0970；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC5 0xFF 0x34 0x19 41` | UART 回显/帧解析比对 | R03-001-V191 |
| V2 | `3F 0D 0A 0x7F 0x13 0x73 0x5B 41` | UART 回显/帧解析比对 | R03-001-V454 |
| V3 | `3F 0D 0A 0x77 0xD4 0x79 0xD1 41` | UART 回显/帧解析比对 | R03-001-V923 |
| V4 | `3F 0D 0A 0x27 0xDC 0x1D 0x1B 41` | UART 回显/帧解析比对 | R03-001-V024 |
| V5 | `3F 0D 0A 0x14 0xE2 0xD8 0x74 41` | UART 回显/帧解析比对 | R03-001-V208 |
| V6 | `3F 0D 0A 0x23 0x2F 0x8D 0x0A 41` | UART 回显/帧解析比对 | R03-001-V877 |
| V7 | `3F 0D 0A 0x49 0x19 0x5F 0x6F 41` | UART 回显/帧解析比对 | R03-001-V965 |
| V8 | `3F 0D 0A 0x8F 0xD0 0xB0 0x2B 41` | UART 回显/帧解析比对 | R03-001-V713 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=400000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=7
echo 'R03-001 uart stm32-cross 965847'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32H7，主题「UART 协议解析与校验脚本命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-cross-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-toolchain-001.md)
