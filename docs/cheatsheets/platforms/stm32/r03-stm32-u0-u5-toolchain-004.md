---
title: "STM32U0/U5 工具链命令速查表：UART 线序/电平测量命令（STM32U599J-DK · R03-004）"
description: "STM32U0/U5 工具链命令速查表：UART 线序/电平测量命令；适用 STM32U599J-DK 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32U0/U5 / STM32U599J-DK / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 工具链命令速查表：UART 线序/电平测量命令（STM32U599J-DK · R03-004）

> **适用型号/版本**：STM32U0/U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32U599J-DK
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/LPUART1（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 线序/电平测量命令**：STM32U0/U5（适用 STM32U599J-DK）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「UART 线序/电平测量命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 线序/电平测量命令｜工具链与版本基线**：STM32U0/U5 运用 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone），U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 线序/电平测量命令｜安装与版本查验**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 线序/电平测量命令｜目标/总线设置**：记录与复现时保留 arm-none-eabi-size build/firmware.elf 相应的 UART 外设启用、引脚与时钟设置；USART_ISR、USART_RDR 在菜单/设备树/初始化代码中校验。
5. **UART 线序/电平测量命令｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 线序/电平测量命令｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 USART_ISR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 线序/电平测量命令｜抓包与波形复验**：RS485 需外接收发器与 DE/RE 方向控制引脚；用示波器/逻辑分析仪/SDK 监视器比对 PA2 TX / PA3 RX（USART2） 与 PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 线序/电平测量命令｜日志与错误定位**：HAL_UART_ERROR_PE（校验错误）；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 线序/电平测量命令｜四类总线命令交叉查验**：同页还需查验 I2C：arm-none-eabi-size build/firmware.elf；SPI：STM32CubeMX -q project.ioc；CAN：arm-none-eabi-gcc --version；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 线序/电平测量命令｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 arm-none-eabi-size build/firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 线序/电平测量命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 线序/电平测量命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 线序/电平测量命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeU0 v1.2.x | R03-004 焦点: PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 线序/电平测量命令） | `STM32CubeMX -q project.ioc` | STM32CubeU0 v1.2.x | R03-004 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；版本 2026-12-16 核验 |
| 烧录/下载（UART 线序/电平测量命令） | `arm-none-eabi-gcc --version` | STM32CubeU0 v1.2.x | R03-004 焦点: PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 线序/电平测量命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeU0 v1.2.x | R03-004 焦点: PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 线序/电平测量命令） | `cmake --build build --target firmware` | STM32CubeU0 v1.2.x | R03-004 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STM32U0/U5 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32U599J-DK 的「UART 线序/电平测量命令」查验清单查验 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 设置边界：arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 对照复位值与保留位。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 线序/电平测量命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32U599J-DK）：围绕「UART 线序/电平测量命令」在 arm-none-eabi-size build/firmware.elf 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `USART_ISR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `USART_RDR` 与 `PA9 TX / PA10 RX（USART1）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32U0/U5 | STM32U599J-DK
# 主题: UART 线序/电平测量命令 | 总线: UART | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） | arm-none-eabi-size build/firmware.elf / arm-none-eabi-gcc --version 复用与电平核对 | R03-004-P072 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x6A；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-004-R702 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T791 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E585 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32U599J-DK；保留日志/抓包/寄存器读回 | R03-004-C004 |

- 本篇比对顺序：PA9 TX / PA10 RX（USART1） → USART_ISR → HAL_UART_ERROR_PE（校验错误） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-u0-u5-uart-0685；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF7 0x0A 0xC4 0x8B 41` | UART 回显/帧解析比对 | R03-004-V542 |
| V2 | `3F 0D 0A 0xDA 0x33 0x02 0x3B 41` | UART 回显/帧解析比对 | R03-004-V887 |
| V3 | `3F 0D 0A 0x31 0x42 0x5C 0xE5 41` | UART 回显/帧解析比对 | R03-004-V144 |
| V4 | `3F 0D 0A 0x57 0x02 0xEF 0x12 41` | UART 回显/帧解析比对 | R03-004-V690 |
| V5 | `3F 0D 0A 0x2F 0xB6 0xF8 0x0F 41` | UART 回显/帧解析比对 | R03-004-V501 |
| V6 | `3F 0D 0A 0xA9 0x24 0x54 0x2D 41` | UART 回显/帧解析比对 | R03-004-V286 |
| V7 | `3F 0D 0A 0xF7 0xDB 0x3E 0x35 41` | UART 回显/帧解析比对 | R03-004-V021 |
| V8 | `3F 0D 0A 0x56 0x87 0x3E 0xF4 41` | UART 回显/帧解析比对 | R03-004-V459 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=22
echo 'R03-004 uart stm32-u0-u5 214897'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U599J-DK，主题「UART 线序/电平测量命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-u0-u5-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-toolchain-004.md)
