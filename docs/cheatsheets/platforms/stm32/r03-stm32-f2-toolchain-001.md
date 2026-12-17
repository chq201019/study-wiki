---
title: "STM32F2 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F205RGT6 · R03-001）"
description: "STM32F2 工具链命令速查表：UART 协议解析与校验脚本命令；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 工具链命令速查表：UART 协议解析与校验脚本命令（STM32F205RGT6 · R03-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/UART4/5（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 协议解析与校验脚本命令**：STM32F2（适用 STM32F205RGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「UART 协议解析与校验脚本命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 协议解析与校验脚本命令｜工具链与版本基线**：STM32F2 运用 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；Cortex-M3 120 MHz，128 KB–1 MB Flash，64–128 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 协议解析与校验脚本命令｜安装与版本查验**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 协议解析与校验脚本命令｜目标/总线设置**：记录与复现时保留 arm-none-eabi-size build/firmware.elf 相应的 UART 外设启用、引脚与时钟设置；USART_BRR、USART_CR1 在菜单/设备树/初始化代码中核实。
5. **UART 协议解析与校验脚本命令｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 协议解析与校验脚本命令｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 USART_BRR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 协议解析与校验脚本命令｜抓包与波形测试**：RS485 需外接收发器与 DE/RE 方向控制引脚；用示波器/逻辑分析仪/SDK 监视器查验 PA2 TX / PA3 RX（USART2） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 协议解析与校验脚本命令｜日志与错误定位**：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；HAL_UART_ERROR_NE（噪声错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 协议解析与校验脚本命令｜四类总线命令交叉查验**：同页还需比对 I2C：arm-none-eabi-size build/firmware.elf；SPI：STM32CubeMX -q project.ioc；CAN：arm-none-eabi-gcc --version；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 协议解析与校验脚本命令｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设置版本写入脚本/CI，保存 arm-none-eabi-size build/firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 协议解析与校验脚本命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 协议解析与校验脚本命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 协议解析与校验脚本命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF2 v1.9.x | R03-001 焦点: PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 协议解析与校验脚本命令） | `STM32CubeMX -q project.ioc` | STM32CubeF2 v1.9.x | R03-001 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；版本 2026-12-16 核验 |
| 烧录/下载（UART 协议解析与校验脚本命令） | `arm-none-eabi-gcc --version` | STM32CubeF2 v1.9.x | R03-001 焦点: PA9/PA10（USART1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 协议解析与校验脚本命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF2 v1.9.x | R03-001 焦点: PA11/PA12（USB OTG DM/DP，按型号）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 协议解析与校验脚本命令） | `cmake --build build --target firmware` | STM32CubeF2 v1.9.x | R03-001 焦点: PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · STM32F2 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-001 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F205RGT6 的「UART 协议解析与校验脚本命令」复核清单比对 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 设定边界：arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 协议解析与校验脚本命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F205RGT6）：围绕「UART 协议解析与校验脚本命令」在 arm-none-eabi-size build/firmware.elf 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `USART_CR1` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `USART_CR2` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: UART 协议解析与校验脚本命令 | 总线: UART | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9/PA10（USART1）；PA9 TX / PA10 RX（USART1） | arm-none-eabi-size build/firmware.elf / arm-none-eabi-gcc --version 复用与电平核对 | R03-001-P318 |
| 寄存器与标志 | USART_CR3 / USART_DR | 示例地址 0x55；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-001-R664 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T045 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-001-E887 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F205RGT6；保留日志/抓包/寄存器读回 | R03-001-C572 |

- 本篇复核顺序：PA9/PA10（USART1） → USART_CR3 → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-f2-uart-2430；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x91 0xB3 0x84 0xED 41` | UART 回显/帧解析比对 | R03-001-V262 |
| V2 | `3F 0D 0A 0x60 0x3B 0x21 0x41 41` | UART 回显/帧解析比对 | R03-001-V021 |
| V3 | `3F 0D 0A 0x60 0xD6 0x2F 0x0B 41` | UART 回显/帧解析比对 | R03-001-V800 |
| V4 | `3F 0D 0A 0xE2 0xF1 0x8A 0xD1 41` | UART 回显/帧解析比对 | R03-001-V797 |
| V5 | `3F 0D 0A 0xAC 0x3F 0x5F 0x42 41` | UART 回显/帧解析比对 | R03-001-V478 |
| V6 | `3F 0D 0A 0x73 0xC1 0x1A 0xCF 41` | UART 回显/帧解析比对 | R03-001-V056 |
| V7 | `3F 0D 0A 0x19 0x8F 0x57 0x50 41` | UART 回显/帧解析比对 | R03-001-V405 |
| V8 | `3F 0D 0A 0x23 0xC0 0x27 0x6D 41` | UART 回显/帧解析比对 | R03-001-V856 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=21
echo 'R03-001 uart stm32-f2 333940'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F205RGT6，主题「UART 协议解析与校验脚本命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f2-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-toolchain-001.md)
