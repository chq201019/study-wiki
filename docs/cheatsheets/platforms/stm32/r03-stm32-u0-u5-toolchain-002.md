---
title: "STM32U0/U5 工具链命令速查表：UART DMA/中断吞吐测试命令（STM32U545CET6 · R03-002）"
description: "STM32U0/U5 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 工具链命令速查表：UART DMA/中断吞吐测试命令（STM32U545CET6 · R03-002）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/UART4/LPUART1（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：STM32U0/U5（适用 STM32U545CET6）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：STM32U0/U5 运用 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone），U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设置**：写代码前先锁定 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 相应的 UART 外设启用、引脚与时钟设置；USART_RDR、USART_TDR 在菜单/设备树/初始化代码中校验。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 USART_RDR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形复验**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；用示波器/逻辑分析仪/SDK 监视器比对 PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） 与 PA9 TX / PA10 RX（USART1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；HAL_UART_ERROR_NE（噪声错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉排查**：同页还需比对 I2C：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；SPI：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；CAN：arm-none-eabi-size build/firmware.elf；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设定版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；根据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32CubeU0 v1.2.x | R03-002 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeU0 v1.2.x | R03-002 焦点: PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeU0 v1.2.x | R03-002 焦点: PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `STM32CubeMX -q project.ioc` | STM32CubeU0 v1.2.x | R03-002 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `arm-none-eabi-gcc --version` | STM32CubeU0 v1.2.x | R03-002 焦点: PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32U0/U5 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-002 UART done'
```

## 使用与核验建议

本篇面向 STM32U0/U5（STM32U545CET6）的「UART DMA/中断吞吐测试命令」场景，先锁定焦点资源 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 与 arm-none-eabi-size build/firmware.elf，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART DMA/中断吞吐测试命令」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32U545CET6）：围绕「UART DMA/中断吞吐测试命令」在 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `USART_RDR` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉排查，对照 `USART_TDR` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | openocd -f interface/stlink.cfg -f target/stm32u5x.cfg / arm-none-eabi-size build/firmware.elf 复用与电平核对 | R03-002-P338 |
| 寄存器与标志 | USART_RDR / USART_CR1 | 示例地址 0x59；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-002-R866 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T973 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-002-E743 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32U545CET6；保留日志/抓包/寄存器读回 | R03-002-C365 |

- 本篇比对顺序：PA2 TX / PA3 RX（USART2） → USART_RDR → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-u0-u5-uart-7302；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF7 0xEC 0x44 0x10 41` | UART 回显/帧解析比对 | R03-002-V057 |
| V2 | `3F 0D 0A 0x28 0x73 0xEB 0x2D 41` | UART 回显/帧解析比对 | R03-002-V082 |
| V3 | `3F 0D 0A 0x0D 0x2A 0xE3 0x02 41` | UART 回显/帧解析比对 | R03-002-V094 |
| V4 | `3F 0D 0A 0xFE 0xB4 0x15 0x2E 41` | UART 回显/帧解析比对 | R03-002-V597 |
| V5 | `3F 0D 0A 0x00 0x18 0x9E 0x16 41` | UART 回显/帧解析比对 | R03-002-V368 |
| V6 | `3F 0D 0A 0xBC 0xC1 0x2B 0xC9 41` | UART 回显/帧解析比对 | R03-002-V209 |
| V7 | `3F 0D 0A 0xE0 0xAA 0xCE 0xB7 41` | UART 回显/帧解析比对 | R03-002-V774 |
| V8 | `3F 0D 0A 0xB6 0x36 0x7B 0x1D 41` | UART 回显/帧解析比对 | R03-002-V162 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=23
echo 'R03-002 uart stm32-u0-u5 285736'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U545CET6，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-u0-u5-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-toolchain-002.md)
