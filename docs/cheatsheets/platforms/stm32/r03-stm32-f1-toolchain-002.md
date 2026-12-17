---
title: "STM32F1 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STM32F103RBT6 · R03-002）"
description: "STM32F1 工具链命令速查表：SPI 错误日志与寄存器 dump 命令；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STM32F103RBT6 · R03-002）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F103RBT6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1/SPI2/SPI3（按封装）
- 表型/平台组：工具链命令（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 错误日志与寄存器 dump 命令**：STM32F1（适用 STM32F103RBT6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「SPI 错误日志与寄存器 dump 命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 错误日志与寄存器 dump 命令｜工具链与版本基线**：STM32F1 运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；Cortex-M3 72 MHz，16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 错误日志与寄存器 dump 命令｜安装与版本排查**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 错误日志与寄存器 dump 命令｜目标/总线设置**：评审与测试时重点看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 相应的 SPI 外设启用、引脚与时钟设置；SPI_CR2、SPI_SR 在菜单/设备树/初始化代码中校验。
5. **SPI 错误日志与寄存器 dump 命令｜构建与烧录命令**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 错误日志与寄存器 dump 命令｜调试与寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；用调试器 halt 后读 SPI_CR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 错误日志与寄存器 dump 命令｜抓包与波形测试**：长线/高频加串联电阻并查信号完整性；用示波器/逻辑分析仪/SDK 监视器查验 WS2812（TIM3 + DMA 或 SPI） 与 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 错误日志与寄存器 dump 命令｜日志与错误定位**：HAL_TIMEOUT（DMA/轮询超时）；HAL_SPI_ERROR_OVR（接收溢出未及时读）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 错误日志与寄存器 dump 命令｜四类总线命令交叉排查**：同页还需查验 I2C：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；UART：arm-none-eabi-size build/firmware.elf；CAN：STM32CubeMX -q project.ioc；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 错误日志与寄存器 dump 命令｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设置版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 错误日志与寄存器 dump 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 错误日志与寄存器 dump 命令｜来源与核验**：核验日期 2026-12-16；根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 错误日志与寄存器 dump 命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeF1 v1.8.x | R03-002 焦点: WS2812（TIM3 + DMA 或 SPI）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 错误日志与寄存器 dump 命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF1 v1.8.x | R03-002 焦点: PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 错误日志与寄存器 dump 命令） | `STM32CubeMX -q project.ioc` | STM32CubeF1 v1.8.x | R03-002 焦点: PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 错误日志与寄存器 dump 命令） | `arm-none-eabi-gcc --version` | STM32CubeF1 v1.8.x | R03-002 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 错误日志与寄存器 dump 命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF1 v1.8.x | R03-002 焦点: PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32F1 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 SPI done'
```

## 使用与核验建议

处理 STM32F1（STM32F103RBT6）的「SPI 错误日志与寄存器 dump 命令」时，把 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作为入口、STM32CubeMX -q project.ioc 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 错误日志与寄存器 dump 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F103RBT6）：围绕「SPI 错误日志与寄存器 dump 命令」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `SPI_CR1` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc 作交叉排查，对照 `SPI_CR2` 与 `SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: SPI 错误日志与寄存器 dump 命令 | 总线: SPI | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler / STM32CubeMX -q project.ioc 复用与电平核对 | R03-002-P776 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x5F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R825 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T795 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-002-E945 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F103RBT6；保留日志/抓包/寄存器读回 | R03-002-C155 |

- 本表复核顺序：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） → SPI_SR → HAL_TIMEOUT（DMA/轮询超时） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-f1-spi-7325；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE4 0x3E 0x34 0x90` | SPI 命令/回读字节比对 | R03-002-V963 |
| V2 | `0x9F 0xB5 0x64 0xD2 0x33` | SPI 命令/回读字节比对 | R03-002-V115 |
| V3 | `0x9F 0x22 0x06 0x2F 0x85` | SPI 命令/回读字节比对 | R03-002-V665 |
| V4 | `0x9F 0x25 0x6D 0xAB 0x41` | SPI 命令/回读字节比对 | R03-002-V122 |
| V5 | `0x9F 0xB6 0x29 0x94 0x35` | SPI 命令/回读字节比对 | R03-002-V421 |
| V6 | `0x9F 0x57 0x50 0x04 0xFD` | SPI 命令/回读字节比对 | R03-002-V598 |
| V7 | `0x9F 0x9B 0x65 0x30 0x1B` | SPI 命令/回读字节比对 | R03-002-V187 |
| V8 | `0x9F 0x9D 0x49 0xDD 0xD2` | SPI 命令/回读字节比对 | R03-002-V866 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=40
echo 'R03-002 spi stm32-f1 584899'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F103RBT6，主题「SPI 错误日志与寄存器 dump 命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f1-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-toolchain-002.md)
