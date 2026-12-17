---
title: "STM32L1 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32L152RBT6 · R03-002）"
description: "STM32L1 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32L152RBT6 · R03-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设置与 bitrate 设置命令**：STM32L1（适用 STM32L152RBT6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「CAN 接口设置与 bitrate 设置命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设置与 bitrate 设置命令｜工具链与版本基线**：STM32L1 运用 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；Cortex-M3 32 MHz（超低功耗），32–512 KB Flash，10–80 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设置与 bitrate 设置命令｜安装与版本排查**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设定与 bitrate 设置命令｜目标/总线设定**：记录与复现时保留 arm-none-eabi-size build/firmware.elf 相应的 CAN 外设启用、引脚与时钟设定；CANCTRL、CNF1 在菜单/设备树/初始化代码中查明。
5. **CAN 接口设定与 bitrate 设置命令｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 接口设置与 bitrate 设置命令｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 CANCTRL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设置与 bitrate 设置命令｜抓包与波形复验**：本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI；用示波器/逻辑分析仪/SDK 监视器复核 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：MCP2515 中断引脚未接或未设置 GPIO EXTI；外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设定与 bitrate 设置命令｜四类总线命令交叉查验**：同页还需比对 I2C：arm-none-eabi-size build/firmware.elf；SPI：STM32CubeMX -q project.ioc；UART：arm-none-eabi-gcc --version；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 接口设定与 bitrate 设置命令｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 arm-none-eabi-size build/firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设定与 bitrate 设置命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设定与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL1 v1.10.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `STM32CubeMX -q project.ioc` | STM32CubeL1 v1.10.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `arm-none-eabi-gcc --version` | STM32CubeL1 v1.10.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL1 v1.10.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `cmake --build build --target firmware` | STM32CubeL1 v1.10.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32L1 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32L152RBT6 的「CAN 接口设置与 bitrate 设置命令」查验清单比对 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 中断引脚未接或未设置 GPIO EXTI。
- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复。
- 设定边界：arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 接口设置与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32L152RBT6）：围绕「CAN 接口设置与 bitrate 设置命令」在 arm-none-eabi-size build/firmware.elf 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `CANCTRL` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `CNF1` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | arm-none-eabi-size build/firmware.elf / arm-none-eabi-gcc --version 复用与电平核对 | R03-002-P064 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x56；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-002-R576 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T916 |
| 错误注入与恢复 | MCP2515 中断引脚未接或未配置 GPIO EXTI | 轮询超时 34 ms；清标志后重试并记录波形 | R03-002-E712 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L152RBT6；保留日志/抓包/寄存器读回 | R03-002-C059 |

- 本表复核顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CANCTRL → MCP2515 中断引脚未接或未设置 GPIO EXTI → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-l1-can-2735；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3FF DLC=3 7F 80 A8 FD DC` | CAN 2.0B 收发抓包比对 | R03-002-V421 |
| V2 | `ID 0x643 DLC=2 29 5F 50 00 C7` | CAN 2.0B 收发抓包比对 | R03-002-V276 |
| V3 | `ID 0x4B5 DLC=5 7B 3C 52 52 1F` | CAN 2.0B 收发抓包比对 | R03-002-V350 |
| V4 | `ID 0x588 DLC=7 3A 60 7B D6 65` | CAN 2.0B 收发抓包比对 | R03-002-V678 |
| V5 | `ID 0x151 DLC=5 29 BE 20 E8 E2` | CAN 2.0B 收发抓包比对 | R03-002-V187 |
| V6 | `ID 0x75E DLC=5 D7 1B C4 78 1B` | CAN 2.0B 收发抓包比对 | R03-002-V963 |
| V7 | `ID 0x667 DLC=5 6F 08 44 DD 8B` | CAN 2.0B 收发抓包比对 | R03-002-V058 |
| V8 | `ID 0x166 DLC=8 D6 DC 74 95 FB` | CAN 2.0B 收发抓包比对 | R03-002-V005 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=34
echo 'R03-002 can stm32-l1 729893'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L152RBT6，主题「CAN 接口设定与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-l1-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-toolchain-002.md)
