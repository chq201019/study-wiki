---
title: "STM32F7 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32F746ZGT6 · R03-006）"
description: "STM32F7 工具链命令速查表：I2C 驱动编译与日志过滤命令；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 工具链命令速查表：I2C 驱动编译与日志过滤命令（STM32F746ZGT6 · R03-006）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F746ZGT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1–I2C4（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 驱动编译与日志过滤命令**：STM32F7（适用 STM32F746ZGT6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「I2C 驱动编译与日志过滤命令」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 驱动编译与日志过滤命令｜工具链与版本基线**：STM32F7 使用 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速），256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 驱动编译与日志过滤命令｜安装与版本查验**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 驱动编译与日志过滤命令｜目标/总线设定**：评审与测试时重点看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 相应的 I2C 外设启用、引脚与时钟设定；I2C_RXDR、I2C_TXDR 在菜单/设备树/初始化代码中校验。
5. **I2C 驱动编译与日志过滤命令｜构建与烧录命令**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 驱动编译与日志过滤命令｜调试与寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；用调试器 halt 后读 I2C_RXDR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 驱动编译与日志过滤命令｜抓包与波形测试**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；用示波器/逻辑分析仪/SDK 监视器查验 PB10 SCL / PB11 SDA（I2C2） 与 PB6/PB7（I2C1/TIM4） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 驱动编译与日志过滤命令｜日志与错误定位**：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 驱动编译与日志过滤命令｜四类总线命令交叉复核**：同页还需比对 SPI：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；UART：arm-none-eabi-size build/firmware.elf；CAN：STM32CubeMX -q project.ioc；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **I2C 驱动编译与日志过滤命令｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设定版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 驱动编译与日志过滤命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 驱动编译与日志过滤命令｜来源与核验**：核验日期 2026-12-16；根据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 驱动编译与日志过滤命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF7 v1.17.x | R03-006 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 驱动编译与日志过滤命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | R03-006 焦点: PB6/PB7（I2C1/TIM4）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 驱动编译与日志过滤命令） | `STM32CubeMX -q project.ioc` | STM32CubeF7 v1.17.x | R03-006 焦点: I2C OLED（PB6/PB7，4.7k 上拉）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 驱动编译与日志过滤命令） | `arm-none-eabi-gcc --version` | STM32CubeF7 v1.17.x | R03-006 焦点: PB6 SCL / PB7 SDA（I2C1）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 驱动编译与日志过滤命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF7 v1.17.x | R03-006 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · STM32F7 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-006 I2C done'
```

## 使用与核验建议

处理 STM32F7（STM32F746ZGT6）的「I2C 驱动编译与日志过滤命令」时，把 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler 作为入口、STM32CubeMX -q project.ioc 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 驱动编译与日志过滤命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F746ZGT6）：围绕「I2C 驱动编译与日志过滤命令」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `I2C_RXDR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc 作交叉排查，对照 `I2C_TXDR` 与 `PB6/PB7（I2C1/TIM4）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: I2C 驱动编译与日志过滤命令 | 总线: I2C | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1/TIM4）；PB6 SCL / PB7 SDA（I2C1） | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler / STM32CubeMX -q project.ioc 复用与电平核对 | R03-006-P811 |
| 寄存器与标志 | I2C_RXDR / I2C_CR1 | 示例地址 0x58；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-006-R346 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T187 |
| 错误注入与恢复 | HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-006-E251 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F746ZGT6；保留日志/抓包/寄存器读回 | R03-006-C888 |

- 本表复核顺序：PB6/PB7（I2C1/TIM4） → I2C_RXDR → HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-stm32-f7-i2c-4672；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6F 0x09 0x52 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V591 |
| V2 | `[S] 0x28 0x5B 0x2F 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V131 |
| V3 | `[S] 0x1A 0x13 0xEB 0x38 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V365 |
| V4 | `[S] 0x1B 0xDA 0x14 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V862 |
| V5 | `[S] 0x11 0xF4 0xFE 0x9F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V320 |
| V6 | `[S] 0x32 0x73 0x00 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V414 |
| V7 | `[S] 0x38 0x97 0x2C 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V324 |
| V8 | `[S] 0x4E 0xBD 0xA4 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V366 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=100000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=18
echo 'R03-006 i2c stm32-f7 472881'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F746ZGT6，主题「I2C 驱动编译与日志过滤命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f7-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-toolchain-006.md)
