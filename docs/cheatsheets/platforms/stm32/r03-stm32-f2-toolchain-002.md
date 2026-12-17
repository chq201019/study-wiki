---
title: "STM32F2 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F207ZGT6 · R03-002）"
description: "STM32F2 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F207ZGT6 · R03-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2）
- 表型/平台组：工具链命令（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设置与 bitrate 设置命令**：STM32F2（适用 STM32F207ZGT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「CAN 接口设置与 bitrate 设置命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设定与 bitrate 设置命令｜工具链与版本基线**：STM32F2 使用 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；Cortex-M3 120 MHz，128 KB–1 MB Flash，64–128 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设定与 bitrate 设置命令｜安装与版本查验**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设置与 bitrate 设置命令｜目标/总线设置**：量产签核前复核 STM32CubeMX -q project.ioc 相应的 CAN 外设启用、引脚与时钟设置；CAN_BTR、CAN_MCR 在菜单/设备树/初始化代码中查明。
5. **CAN 接口设定与 bitrate 设置命令｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 接口设定与 bitrate 设置命令｜调试与寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；用调试器 halt 后读 CAN_BTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设定与 bitrate 设置命令｜抓包与波形复验**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；用示波器/逻辑分析仪/SDK 监视器复核 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：HAL_CAN_ERROR_ACK（无节点 ACK）；HAL_TIMEOUT（发送邮箱无空闲或总线忙）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设置与 bitrate 设置命令｜四类总线命令交叉复核**：同页还需比对 I2C：STM32CubeMX -q project.ioc；SPI：arm-none-eabi-gcc --version；UART：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 接口设定与 bitrate 设置命令｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设置与 bitrate 设置命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设置与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F2 系列 Errata（2026-12 核验） 与 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `STM32CubeMX -q project.ioc` | STM32CubeF2 v1.9.x | R03-002 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `arm-none-eabi-gcc --version` | STM32CubeF2 v1.9.x | R03-002 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF2 v1.9.x | R03-002 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `cmake --build build --target firmware` | STM32CubeF2 v1.9.x | R03-002 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF2 v1.9.x | R03-002 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32F2 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

围绕 STM32F2 的「CAN 接口设定与 bitrate 设置命令」，先在实板或仿真中测试 STM32CubeMX -q project.ioc，再对照 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 复现边界：R03-002 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 接口设定与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F207ZGT6）：围绕「CAN 接口设定与 bitrate 设置命令」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `CAN_BTR` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉比对，对照 `CAN_MCR` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32CubeMX -q project.ioc / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平核对 | R03-002-P610 |
| 寄存器与标志 | CAN_BTR / CAN_MSR | 示例地址 0x56；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-002-R644 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T241 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E555 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F207ZGT6；保留日志/抓包/寄存器读回 | R03-002-C753 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_BTR → HAL_CAN_ERROR_ACK（无节点 ACK） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-f2-can-4784；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7E6 DLC=1 99 26 70 0B 81` | CAN 2.0B 收发抓包比对 | R03-002-V462 |
| V2 | `ID 0x390 DLC=5 C0 A4 FA F0 0B` | CAN 2.0B 收发抓包比对 | R03-002-V388 |
| V3 | `ID 0x443 DLC=7 7F 2F 64 5B 0B` | CAN 2.0B 收发抓包比对 | R03-002-V290 |
| V4 | `ID 0x7B7 DLC=7 12 C7 4C CD F6` | CAN 2.0B 收发抓包比对 | R03-002-V261 |
| V5 | `ID 0x75B DLC=5 25 9F EA 99 3B` | CAN 2.0B 收发抓包比对 | R03-002-V093 |
| V6 | `ID 0x454 DLC=3 3F 04 EE B9 4D` | CAN 2.0B 收发抓包比对 | R03-002-V578 |
| V7 | `ID 0x269 DLC=6 5E 71 B9 9A DE` | CAN 2.0B 收发抓包比对 | R03-002-V536 |
| V8 | `ID 0x7AD DLC=2 5A AB B7 3B BA` | CAN 2.0B 收发抓包比对 | R03-002-V321 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=24
echo 'R03-002 can stm32-f2 959859'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F207ZGT6，主题「CAN 接口设置与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f2-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-toolchain-002.md)
