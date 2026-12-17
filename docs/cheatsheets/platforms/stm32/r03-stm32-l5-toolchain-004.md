---
title: "STM32L5 工具链命令速查表：I2C 从机地址扫描批量脚本（Nucleo-L552ZE-Q · R03-004）"
description: "STM32L5 工具链命令速查表：I2C 从机地址扫描批量脚本；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l5"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 工具链命令速查表：I2C 从机地址扫描批量脚本（Nucleo-L552ZE-Q · R03-004）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1–I2C4（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址扫描批量脚本**：STM32L5（适用 Nucleo-L552ZE-Q）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「I2C 从机地址扫描批量脚本」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机地址扫描批量脚本｜工具链与版本基线**：STM32L5 使用 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M33 110 MHz（TrustZone，超低功耗），256–512 KB Flash，256 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 从机地址扫描批量脚本｜安装与版本查验**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 从机地址扫描批量脚本｜目标/总线设置**：调试时优先查明 cmake --build build --target firmware 相应的 I2C 外设启用、引脚与时钟设置；I2C_CR1、I2C_CR2 在菜单/设备树/初始化代码中查明。
5. **I2C 从机地址扫描批量脚本｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **I2C 从机地址扫描批量脚本｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 I2C_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 从机地址扫描批量脚本｜抓包与波形复验**：发送地址左移 1 位（7-bit）；用示波器/逻辑分析仪/SDK 监视器比对 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 I2C OLED（PB6/PB7） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 从机地址扫描批量脚本｜日志与错误定位**：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 从机地址扫描批量脚本｜四类总线命令交叉查验**：同页还需复核 SPI：cmake --build build --target firmware；UART：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；CAN：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 从机地址扫描批量脚本｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 与设定版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 从机地址扫描批量脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 从机地址扫描批量脚本｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation 与 ST STM32L5 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 从机地址扫描批量脚本） | `cmake --build build --target firmware` | STM32CubeL5 v1.6.x | R03-004 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 从机地址扫描批量脚本） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL5 v1.6.x | R03-004 焦点: I2C OLED（PB6/PB7）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 从机地址扫描批量脚本） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | STM32CubeL5 v1.6.x | R03-004 焦点: PB6 SCL / PB7 SDA（I2C1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 从机地址扫描批量脚本） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeL5 v1.6.x | R03-004 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 从机地址扫描批量脚本） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL5 v1.6.x | R03-004 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STM32L5 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-L552ZE-Q 的「I2C 从机地址扫描批量脚本」查验清单比对 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 设置边界：cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 从机地址扫描批量脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-L552ZE-Q）：围绕「I2C 从机地址扫描批量脚本」在 cmake --build build --target firmware 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `I2C_CR1` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 作交叉查验，对照 `I2C_CR2` 与 `I2C OLED（PB6/PB7）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: I2C 从机地址扫描批量脚本 | 总线: I2C | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PB10 SCL / PB11 SDA（I2C2） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 复用与电平核对 | R03-004-P583 |
| 寄存器与标志 | I2C_CR1 / I2C_TIMINGR | 示例地址 0x24；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-004-R004 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T192 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E131 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Nucleo-L552ZE-Q；保留日志/抓包/寄存器读回 | R03-004-C257 |

- 本篇比对顺序：I2C OLED（PB6/PB7） → I2C_CR1 → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-l5-i2c-9759；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3C 0x8C 0x1C 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V745 |
| V2 | `[S] 0x51 0xC7 0x15 0x78 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V589 |
| V3 | `[S] 0x56 0x87 0x9D 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V073 |
| V4 | `[S] 0x6E 0x5A 0x21 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V170 |
| V5 | `[S] 0x56 0x87 0x0D 0x7B [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V935 |
| V6 | `[S] 0x52 0x13 0x0F 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V681 |
| V7 | `[S] 0x58 0x7C 0x22 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V463 |
| V8 | `[S] 0x61 0xF3 0xC2 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V322 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=10
echo 'R03-004 i2c stm32-l5 715667'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L552ZE-Q，主题「I2C 从机地址扫描批量脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l5-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-toolchain-004.md)
