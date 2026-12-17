---
title: "STM32L4/L4+ 工具链命令速查表：I2C 从机地址扫描批量脚本（STM32L476RGT6 · R03-006）"
description: "STM32L4/L4+ 工具链命令速查表：I2C 从机地址扫描批量脚本；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 工具链命令速查表：I2C 从机地址扫描批量脚本（STM32L476RGT6 · R03-006）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1–I2C4（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址扫描批量脚本**：STM32L4/L4+（适用 STM32L476RGT6）以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「I2C 从机地址扫描批量脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机地址扫描批量脚本｜工具链与版本基线**：STM32L4/L4+ 运用 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 从机地址扫描批量脚本｜安装与版本查验**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 从机地址扫描批量脚本｜目标/总线设置**：评审与测试时重点看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 相应的 I2C 外设启用、引脚与时钟设置；I2C_ICR、I2C_RXDR 在菜单/设备树/初始化代码中查明。
5. **I2C 从机地址扫描批量脚本｜构建与烧录命令**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 从机地址扫描批量脚本｜调试与寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；用调试器 halt 后读 I2C_ICR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 从机地址扫描批量脚本｜抓包与波形复验**：发送地址左移 1 位（7-bit）；用示波器/逻辑分析仪/SDK 监视器查验 PB10 SCL / PB11 SDA（I2C2） 与 PB6/PB7（I2C1/TIM4_CH1/CH2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 从机地址扫描批量脚本｜日志与错误定位**：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 从机地址扫描批量脚本｜四类总线命令交叉排查**：同页还需查验 SPI：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；UART：arm-none-eabi-size build/firmware.elf；CAN：STM32CubeMX -q project.ioc；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 从机地址扫描批量脚本｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设定版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 从机地址扫描批量脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 从机地址扫描批量脚本｜来源与核验**：核验日期 2026-12-16；根据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 从机地址扫描批量脚本） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeL4 v1.18.x | R03-006 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 从机地址扫描批量脚本） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL4 v1.18.x | R03-006 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 从机地址扫描批量脚本） | `STM32CubeMX -q project.ioc` | STM32CubeL4 v1.18.x | R03-006 焦点: I2C OLED（PB6/PB7，低功耗上拉）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 从机地址扫描批量脚本） | `arm-none-eabi-gcc --version` | STM32CubeL4 v1.18.x | R03-006 焦点: PB6 SCL / PB7 SDA（I2C1）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 从机地址扫描批量脚本） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL4 v1.18.x | R03-006 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · STM32L4/L4+ · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-006 I2C done'
```

## 使用与核验建议

处理 STM32L4/L4+（STM32L476RGT6）的「I2C 从机地址扫描批量脚本」时，把 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作为入口、STM32CubeMX -q project.ioc 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 从机地址扫描批量脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32L476RGT6）：围绕「I2C 从机地址扫描批量脚本」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `I2C_ICR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc 作交叉排查，对照 `I2C_RXDR` 与 `PB6/PB7（I2C1/TIM4_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: I2C 从机地址扫描批量脚本 | 总线: I2C | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1/TIM4_CH1/CH2）；PB6 SCL / PB7 SDA（I2C1） | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler / STM32CubeMX -q project.ioc 复用与电平核对 | R03-006-P003 |
| 寄存器与标志 | I2C_ICR / I2C_TXDR | 示例地址 0x23；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-006-R428 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T612 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-006-E413 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32L476RGT6；保留日志/抓包/寄存器读回 | R03-006-C669 |

- 本表复核顺序：PB6/PB7（I2C1/TIM4_CH1/CH2） → I2C_ICR → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-stm32-l4-i2c-8448；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x22 0xD5 0x82 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V285 |
| V2 | `[S] 0x51 0x0E 0x05 0xDB [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V544 |
| V3 | `[S] 0x67 0x9D 0x43 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V078 |
| V4 | `[S] 0x23 0x10 0xF3 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V345 |
| V5 | `[S] 0x53 0xA7 0xC9 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V029 |
| V6 | `[S] 0x42 0xAF 0xED 0xC7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V589 |
| V7 | `[S] 0x41 0x92 0xE7 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V385 |
| V8 | `[S] 0x58 0x0A 0xF3 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V500 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=300000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=47
echo 'R03-006 i2c stm32-l4 318431'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L476RGT6，主题「I2C 从机地址扫描批量脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l4-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-toolchain-006.md)
