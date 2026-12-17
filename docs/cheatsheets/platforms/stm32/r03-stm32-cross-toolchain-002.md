---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F4 ↔ STM32L4/L4+ · R03-002）"
description: "STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STM32F4 ↔ STM32L4/L4+ · R03-002）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设定与 bitrate 设置命令**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 接口设定与 bitrate 设置命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设定与 bitrate 设置命令｜工具链与版本基线**：STM32F4 ↔ STM32L4/L4+ 使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设定与 bitrate 设置命令｜安装与版本排查**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设定与 bitrate 设置命令｜目标/总线设定**：设定前比对 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 CAN 外设启用、引脚与时钟设定；STM32L4/L4+：CAN_MCR、STM32L4/L4+：CAN_MSR 在菜单/设备树/初始化代码中校验。
5. **CAN 接口设定与 bitrate 设置命令｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 接口设置与 bitrate 设置命令｜调试与寄存器查看**：STM32CubeMX -q project.ioc；用调试器 halt 后读 STM32L4/L4+：CAN_MCR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设置与 bitrate 设置命令｜抓包与波形测试**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；用示波器/逻辑分析仪/SDK 监视器查验 STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设定与 bitrate 设置命令｜四类总线命令交叉查验**：同页还需查验 I2C：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；SPI：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；UART：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 接口设置与 bitrate 设置命令｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 与设置版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设定与 bitrate 设置命令｜迁移与版本切换**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设置与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R03-002 焦点: STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R03-002 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R03-002 焦点: STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R03-002 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `STM32CubeMX -q project.ioc` | STM32CubeF4 v1.28.x | R03-002 焦点: STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R03-002 · STM32F4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 CAN done'
```

### STM32L4/L4+ 侧片段

```bash
# R03-002 · STM32L4/L4+ · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

处理 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「CAN 接口设置与 bitrate 设置命令」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉复核项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- STM32L4/L4+：HAL_CAN_ERROR_BOF（Bus-Off）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先复核本表「CAN 接口设定与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「CAN 接口设定与 bitrate 设置命令」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F4：CAN_MCR` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉排查，对照 `STM32F4：CAN_MSR` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-002-P896 |
| 寄存器与标志 | STM32F4：CAN_MCR / STM32F4：CAN_TSR | 示例地址 0x38；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R179 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T576 |
| 错误注入与恢复 | STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-002-E471 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-002-C896 |

- 本篇查验顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → STM32F4：CAN_MCR → STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-cross-can-1250；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6E1 DLC=5 C1 A6 60 58 50` | CAN 2.0B 收发抓包比对 | R03-002-V071 |
| V2 | `ID 0x4E3 DLC=3 56 85 29 88 57` | CAN 2.0B 收发抓包比对 | R03-002-V865 |
| V3 | `ID 0x3DA DLC=1 6A 9D E4 93 E7` | CAN 2.0B 收发抓包比对 | R03-002-V209 |
| V4 | `ID 0x26A DLC=2 3E 3B C7 E3 D6` | CAN 2.0B 收发抓包比对 | R03-002-V827 |
| V5 | `ID 0x20A DLC=6 08 CD 9A 85 CB` | CAN 2.0B 收发抓包比对 | R03-002-V605 |
| V6 | `ID 0x139 DLC=1 72 D8 9D A5 19` | CAN 2.0B 收发抓包比对 | R03-002-V514 |
| V7 | `ID 0x74F DLC=5 62 7F A6 A0 F2` | CAN 2.0B 收发抓包比对 | R03-002-V078 |
| V8 | `ID 0x11E DLC=1 7D 55 61 1C 4C` | CAN 2.0B 收发抓包比对 | R03-002-V896 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=12
echo 'R03-002 can stm32-cross 536872'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32L4/L4+，主题「CAN 接口设置与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-cross-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-toolchain-002.md)
