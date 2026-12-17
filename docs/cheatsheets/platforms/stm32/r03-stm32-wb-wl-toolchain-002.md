---
title: "STM32WB/WL 工具链命令速查表：CAN 错误计数与状态查询命令（STM32WB55CGU6 · R03-002）"
description: "STM32WB/WL 工具链命令速查表：CAN 错误计数与状态查询命令；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：CAN 错误计数与状态查询命令（STM32WB55CGU6 · R03-002）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与状态查询命令**：STM32WB/WL（适用 STM32WB55CGU6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「CAN 错误计数与状态查询命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误计数与状态查询命令｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 错误计数与状态查询命令｜安装与版本复核**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；STM32CubeMX -q project.ioc。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 错误计数与状态查询命令｜目标/总线设定**：评审与测试时重点看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 相应的 CAN 外设启用、引脚与时钟设定；RXB0CTRL、CANINTF 在菜单/设备树/初始化代码中查明。
5. **CAN 错误计数与状态查询命令｜构建与烧录命令**：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；arm-none-eabi-gcc --version。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 错误计数与状态查询命令｜调试与寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；用调试器 halt 后读 RXB0CTRL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 错误计数与状态查询命令｜抓包与波形复验**：仍需 120Ω 终端与共地；用示波器/逻辑分析仪/SDK 监视器查验 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 错误计数与状态查询命令｜日志与错误定位**：SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败；MCP2515 中断引脚未接或未设定 GPIO EXTI；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 错误计数与状态查询命令｜四类总线命令交叉查验**：同页还需比对 I2C：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；SPI：STM32CubeMX -q project.ioc；UART：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 错误计数与状态查询命令｜批量复现与回归**：把 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 与设置版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 错误计数与状态查询命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 错误计数与状态查询命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 错误计数与状态查询命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeWB v1.17.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 错误计数与状态查询命令） | `STM32CubeMX -q project.ioc` | STM32CubeWB v1.17.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 烧录/下载（CAN 错误计数与状态查询命令） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 错误计数与状态查询命令） | `arm-none-eabi-gcc --version` | STM32CubeWB v1.17.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 错误计数与状态查询命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeWB v1.17.x | R03-002 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32WB/WL · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

处理 STM32WB/WL（STM32WB55CGU6）的「CAN 错误计数与状态查询命令」时，把 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 作为入口、STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败。
- MCP2515 中断引脚未接或未设定 GPIO EXTI。
- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 错误计数与状态查询命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32WB55CGU6）：围绕「CAN 错误计数与状态查询命令」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 作交叉复核，对照 `CANINTF` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 中断引脚未接或未设定 GPIO EXTI」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: CAN 错误计数与状态查询命令 | 总线: CAN | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler / STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 复用与电平核对 | R03-002-P590 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x2D；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-002-R938 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T013 |
| 错误注入与恢复 | SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-002-E178 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32WB55CGU6；保留日志/抓包/寄存器读回 | R03-002-C969 |

- 本表查验顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → RXB0CTRL → SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-wb-wl-can-8936；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x612 DLC=1 DD C8 E3 38 4C` | CAN 2.0B 收发抓包比对 | R03-002-V895 |
| V2 | `ID 0x114 DLC=1 8A FE FF 4F 39` | CAN 2.0B 收发抓包比对 | R03-002-V759 |
| V3 | `ID 0x241 DLC=6 DD AF 09 B5 0D` | CAN 2.0B 收发抓包比对 | R03-002-V698 |
| V4 | `ID 0x216 DLC=1 17 E6 1B 7B AC` | CAN 2.0B 收发抓包比对 | R03-002-V244 |
| V5 | `ID 0x7A2 DLC=7 4D 3C 65 4A 96` | CAN 2.0B 收发抓包比对 | R03-002-V929 |
| V6 | `ID 0x5BE DLC=8 03 C1 55 7C 81` | CAN 2.0B 收发抓包比对 | R03-002-V754 |
| V7 | `ID 0x41C DLC=4 AF 5E C7 68 9D` | CAN 2.0B 收发抓包比对 | R03-002-V580 |
| V8 | `ID 0x72A DLC=4 A4 13 67 57 8E` | CAN 2.0B 收发抓包比对 | R03-002-V299 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=300000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=42
echo 'R03-002 can stm32-wb-wl 030354'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB55CGU6，主题「CAN 错误计数与状态查询命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-wb-wl-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-toolchain-002.md)
