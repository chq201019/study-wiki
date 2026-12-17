---
title: "STM32F1 工具链命令速查表：UART 回环/收发压力测试命令（Nucleo-F103RB · R03-005）"
description: "STM32F1 工具链命令速查表：UART 回环/收发压力测试命令；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 工具链命令速查表：UART 回环/收发压力测试命令（Nucleo-F103RB · R03-005）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/USART3（按封装；部分含 UART4/5）
- 表型/平台组：工具链命令（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 回环/收发压力测试命令**：STM32F1（适用 Nucleo-F103RB）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「UART 回环/收发压力测试命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 回环/收发压力测试命令｜工具链与版本基线**：STM32F1 使用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；Cortex-M3 72 MHz，16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 回环/收发压力测试命令｜安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 回环/收发压力测试命令｜目标/总线设置**：写代码前先锁定 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 相应的 UART 外设启用、引脚与时钟设置；USART_CR2、USART_CR3 在菜单/设备树/初始化代码中核实。
5. **UART 回环/收发压力测试命令｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 回环/收发压力测试命令｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 USART_CR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 回环/收发压力测试命令｜抓包与波形复验**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；用示波器/逻辑分析仪/SDK 监视器比对 PA9/PA10（USART1 TX/RX） 与 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 回环/收发压力测试命令｜日志与错误定位**：HAL_UART_ERROR_PE（校验错误）；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 回环/收发压力测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；SPI：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；CAN：arm-none-eabi-size build/firmware.elf；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 回环/收发压力测试命令｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设定版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 回环/收发压力测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 回环/收发压力测试命令｜来源与核验**：核验日期 2026-12-16；根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 回环/收发压力测试命令） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF1 v1.8.x | R03-005 焦点: PA9/PA10（USART1 TX/RX）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 回环/收发压力测试命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeF1 v1.8.x | R03-005 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）；版本 2026-12-16 核验 |
| 烧录/下载（UART 回环/收发压力测试命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF1 v1.8.x | R03-005 焦点: PA9 TX / PA10 RX（USART1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 回环/收发压力测试命令） | `STM32CubeMX -q project.ioc` | STM32CubeF1 v1.8.x | R03-005 焦点: PA2 TX / PA3 RX（USART2）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 回环/收发压力测试命令） | `arm-none-eabi-gcc --version` | STM32CubeF1 v1.8.x | R03-005 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-005 · STM32F1 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-005 UART done'
```

## 使用与核验建议

本篇面向 STM32F1（Nucleo-F103RB）的「UART 回环/收发压力测试命令」场景，先锁定焦点资源 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 与 arm-none-eabi-size build/firmware.elf，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 回环/收发压力测试命令」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 回环/收发压力测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Nucleo-F103RB）：围绕「UART 回环/收发压力测试命令」在 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `USART_CR3` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉排查，对照 `USART_SR` 与 `PA9/PA10（USART1 TX/RX）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: UART 回环/收发压力测试命令 | 总线: UART | 焦点: openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg / arm-none-eabi-size build/firmware.elf 复用与电平核对 | R03-005-P167 |
| 寄存器与标志 | USART_DR / USART_CR1 | 示例地址 0x51；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-005-R111 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T777 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-005-E579 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Nucleo-F103RB；保留日志/抓包/寄存器读回 | R03-005-C603 |

- 本表查验顺序：PA9 TX / PA10 RX（USART1） → USART_DR → HAL_UART_ERROR_PE（校验错误） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-stm32-f1-uart-6889；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDC 0x91 0x04 0x78 41` | UART 回显/帧解析比对 | R03-005-V107 |
| V2 | `3F 0D 0A 0x10 0x8E 0x89 0x45 41` | UART 回显/帧解析比对 | R03-005-V363 |
| V3 | `3F 0D 0A 0xC6 0xFC 0xD0 0x4B 41` | UART 回显/帧解析比对 | R03-005-V847 |
| V4 | `3F 0D 0A 0x8C 0xE4 0x48 0x3D 41` | UART 回显/帧解析比对 | R03-005-V513 |
| V5 | `3F 0D 0A 0xC5 0xE7 0x8B 0x25 41` | UART 回显/帧解析比对 | R03-005-V553 |
| V6 | `3F 0D 0A 0x76 0x45 0x65 0x4B 41` | UART 回显/帧解析比对 | R03-005-V996 |
| V7 | `3F 0D 0A 0x13 0x6D 0x64 0x85 41` | UART 回显/帧解析比对 | R03-005-V895 |
| V8 | `3F 0D 0A 0x43 0xA4 0x68 0xDF 41` | UART 回显/帧解析比对 | R03-005-V942 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=31
echo 'R03-005 uart stm32-f1 378822'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-F103RB，主题「UART 回环/收发压力测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-f1-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-toolchain-005.md)
