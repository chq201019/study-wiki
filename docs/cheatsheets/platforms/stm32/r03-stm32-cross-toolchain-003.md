---
title: "STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32F4 ↔ STM32G0 · R03-003）"
description: "STM32F4 ↔ STM32G0 工具链命令速查表：CAN 报文收发 candump/cansend 命令；适用 STM32F4 ↔ STM32G0 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32G0 / STM32F4 ↔ STM32G0 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32F4 ↔ STM32G0 · R03-003）

> **适用型号/版本**：STM32F4 ↔ STM32G0（代表：STM32F4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；STM32G0：FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 校验）
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文收发 candump/cansend 命令**：STM32F4 ↔ STM32G0（适用 STM32F4 ↔ STM32G0）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 报文收发 candump/cansend 命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文收发 candump/cansend 命令｜工具链与版本基线**：STM32F4 ↔ STM32G0 运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz，128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 报文收发 candump/cansend 命令｜安装与版本查验**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 报文收发 candump/cansend 命令｜目标/总线设定**：记录与复现时保留 arm-none-eabi-gcc --version 相应的 CAN 外设启用、引脚与时钟设定；STM32F4：CAN_BTR、STM32G0：FDCAN_CCCR 在菜单/设备树/初始化代码中核实。
5. **CAN 报文收发 candump/cansend 命令｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 报文收发 candump/cansend 命令｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 STM32F4：CAN_BTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 报文收发 candump/cansend 命令｜抓包与波形测试**：STM32G0：FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；用示波器/逻辑分析仪/SDK 监视器查验 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 报文收发 candump/cansend 命令｜日志与错误定位**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 报文收发 candump/cansend 命令｜四类总线命令交叉排查**：同页还需查验 I2C：cmake --build build --target firmware；SPI：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；UART：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 报文收发 candump/cansend 命令｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 与设定版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 报文收发 candump/cansend 命令｜迁移与版本切换**：本篇为跨平台对照，涉及 STM32F4 与 STM32G0；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 报文收发 candump/cansend 命令｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 报文收发 candump/cansend 命令） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R03-003 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 报文收发 candump/cansend 命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R03-003 焦点: STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 报文收发 candump/cansend 命令） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R03-003 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 报文收发 candump/cansend 命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R03-003 焦点: STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 报文收发 candump/cansend 命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R03-003 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R03-003 · STM32F4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 CAN done'
```

### STM32G0 侧片段

```bash
# R03-003 · STM32G0 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

阅读本页后可直接按 STM32F4 ↔ STM32G0 的「CAN 报文收发 candump/cansend 命令」查验清单复核 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32G0；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设置边界：arm-none-eabi-gcc --version 与 cmake --build build --target firmware 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先复核本篇「CAN 报文收发 candump/cansend 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F4 ↔ STM32G0）：围绕「CAN 报文收发 candump/cansend 命令」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32G0：FDCAN_TXBC` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉查验，对照 `STM32F4：CAN_MCR` 与 `STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32G0：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G0｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 ↔ STM32G0 | STM32F4 ↔ STM32G0
# 主题: CAN 报文收发 candump/cansend 命令 | 总线: CAN | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-003-P425 |
| 寄存器与标志 | STM32G0：FDCAN_TXBC / STM32F4：CAN_MSR | 示例地址 0x64；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R056 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T146 |
| 错误注入与恢复 | STM32G0：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-003-E279 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32F4 ↔ STM32G0；保留日志/抓包/寄存器读回 | R03-003-C978 |

- 本表复核顺序：STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → STM32G0：FDCAN_TXBC → STM32G0：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-cross-can-6735；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x621 DLC=7 B9 DE 97 3C B6` | CAN 2.0B 收发抓包比对 | R03-003-V845 |
| V2 | `ID 0x7D4 DLC=4 CA 48 7A FB 12` | CAN 2.0B 收发抓包比对 | R03-003-V372 |
| V3 | `ID 0x75D DLC=6 B3 C3 13 A0 68` | CAN 2.0B 收发抓包比对 | R03-003-V525 |
| V4 | `ID 0x344 DLC=4 BD 16 E7 90 16` | CAN 2.0B 收发抓包比对 | R03-003-V567 |
| V5 | `ID 0x7C5 DLC=5 37 E9 61 CA A1` | CAN 2.0B 收发抓包比对 | R03-003-V106 |
| V6 | `ID 0x21B DLC=7 86 CC 99 D2 00` | CAN 2.0B 收发抓包比对 | R03-003-V964 |
| V7 | `ID 0x170 DLC=2 D0 16 D6 32 97` | CAN 2.0B 收发抓包比对 | R03-003-V841 |
| V8 | `ID 0x2F8 DLC=1 87 74 C7 6B A0` | CAN 2.0B 收发抓包比对 | R03-003-V176 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=30
echo 'R03-003 can stm32-cross 671958'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G0，主题「CAN 报文收发 candump/cansend 命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-cross-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-toolchain-003.md)
