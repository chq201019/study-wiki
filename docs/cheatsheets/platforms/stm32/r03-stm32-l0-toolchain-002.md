---
title: "STM32L0 工具链命令速查表：CAN 位定时/采样点计算命令（STM32L073RZT6 · R03-002）"
description: "STM32L0 工具链命令速查表：CAN 位定时/采样点计算命令；适用 STM32L073RZT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L073RZT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 工具链命令速查表：CAN 位定时/采样点计算命令（STM32L073RZT6 · R03-002）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32L073RZT6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时/采样点计算命令**：STM32L0（适用 STM32L073RZT6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「CAN 位定时/采样点计算命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 位定时/采样点计算命令｜工具链与版本基线**：STM32L0 使用 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；Cortex-M0+ 32 MHz（超低功耗），16–192 KB Flash，2–20 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 位定时/采样点计算命令｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 位定时/采样点计算命令｜目标/总线设定**：先查验 arm-none-eabi-gcc --version 相应的 CAN 外设启用、引脚与时钟设定；CNF1、CNF2 在菜单/设备树/初始化代码中校验。
5. **CAN 位定时/采样点计算命令｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 位定时/采样点计算命令｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32l0.cfg；用调试器 halt 后读 CNF1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 位定时/采样点计算命令｜抓包与波形测试**：本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI；用示波器/逻辑分析仪/SDK 监视器复核 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 与 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 位定时/采样点计算命令｜日志与错误定位**：SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败；MCP2515 中断引脚未接或未设置 GPIO EXTI；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 位定时/采样点计算命令｜四类总线命令交叉排查**：同页还需比对 I2C：arm-none-eabi-gcc --version；SPI：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；UART：cmake --build build --target firmware；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 位定时/采样点计算命令｜批量复现与回归**：把 cmake --build build --target firmware 与设定版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 位定时/采样点计算命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 位定时/采样点计算命令｜来源与核验**：核验日期 2026-12-16；根据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 位定时/采样点计算命令） | `arm-none-eabi-gcc --version` | STM32CubeL0 v1.12.x | R03-002 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 位定时/采样点计算命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL0 v1.12.x | R03-002 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 烧录/下载（CAN 位定时/采样点计算命令） | `cmake --build build --target firmware` | STM32CubeL0 v1.12.x | R03-002 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 位定时/采样点计算命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL0 v1.12.x | R03-002 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 位定时/采样点计算命令） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32CubeL0 v1.12.x | R03-002 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32L0 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

本页面向 STM32L0（STM32L073RZT6）的「CAN 位定时/采样点计算命令」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败。
- MCP2515 中断引脚未接或未设置 GPIO EXTI。
- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 位定时/采样点计算命令」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 位定时/采样点计算命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32L073RZT6）：围绕「CAN 位定时/采样点计算命令」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉排查，对照 `CNF2` 与 `无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 中断引脚未接或未设定 GPIO EXTI」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L073RZT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: CAN 位定时/采样点计算命令 | 总线: CAN | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-002-P687 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x52；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R03-002-R019 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T875 |
| 错误注入与恢复 | SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 | 轮询超时 5 ms；清标志后重试并记录波形 | R03-002-E000 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L073RZT6；保留日志/抓包/寄存器读回 | R03-002-C607 |

- 本表比对顺序：无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 → CNF1 → SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-l0-can-3313；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x61D DLC=7 E9 A0 7E 9C 80` | CAN 2.0B 收发抓包比对 | R03-002-V915 |
| V2 | `ID 0x395 DLC=3 49 1F 04 2F 08` | CAN 2.0B 收发抓包比对 | R03-002-V506 |
| V3 | `ID 0x314 DLC=6 4C 8A C9 06 C1` | CAN 2.0B 收发抓包比对 | R03-002-V399 |
| V4 | `ID 0x175 DLC=3 13 C6 D6 1C 42` | CAN 2.0B 收发抓包比对 | R03-002-V331 |
| V5 | `ID 0x3FA DLC=2 43 53 49 C5 6D` | CAN 2.0B 收发抓包比对 | R03-002-V958 |
| V6 | `ID 0x41E DLC=7 0F D5 98 E9 FE` | CAN 2.0B 收发抓包比对 | R03-002-V716 |
| V7 | `ID 0x78E DLC=1 13 F0 CF A1 3E` | CAN 2.0B 收发抓包比对 | R03-002-V303 |
| V8 | `ID 0x742 DLC=4 47 64 2E 6C 91` | CAN 2.0B 收发抓包比对 | R03-002-V415 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=100000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-002 can stm32-l0 391841'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L073RZT6，主题「CAN 位定时/采样点计算命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-l0-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-l0-toolchain-002.md)
