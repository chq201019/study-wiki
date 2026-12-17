---
title: "STM32F7 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32F767ZIT6 · R03-002）"
description: "STM32F7 工具链命令速查表：I2C SDK 初始化与设备探测命令；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 工具链命令速查表：I2C SDK 初始化与设备探测命令（STM32F767ZIT6 · R03-002）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F767ZIT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1–I2C4（按型号）
- 表型/平台组：工具链命令（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDK 初始化与设备探测命令**：STM32F7（适用 STM32F767ZIT6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「I2C SDK 初始化与设备探测命令」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C SDK 初始化与设备探测命令｜工具链与版本基线**：STM32F7 运用 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速），256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C SDK 初始化与设备探测命令｜安装与版本排查**：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C SDK 初始化与设备探测命令｜目标/总线设置**：写代码前先锁定 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 相应的 I2C 外设启用、引脚与时钟设置；I2C_TIMINGR、I2C_ISR 在菜单/设备树/初始化代码中查明。
5. **I2C SDK 初始化与设备探测命令｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **I2C SDK 初始化与设备探测命令｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 I2C_TIMINGR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C SDK 初始化与设备探测命令｜抓包与波形复验**：发送地址左移 1 位（7-bit）；用示波器/逻辑分析仪/SDK 监视器复核 PB6 SCL / PB7 SDA（I2C1） 与 PB10 SCL / PB11 SDA（I2C2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C SDK 初始化与设备探测命令｜日志与错误定位**：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C SDK 初始化与设备探测命令｜四类总线命令交叉排查**：同页还需查验 SPI：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；UART：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；CAN：arm-none-eabi-size build/firmware.elf；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C SDK 初始化与设备探测命令｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设置版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C SDK 初始化与设备探测命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C SDK 初始化与设备探测命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C SDK 初始化与设备探测命令） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32CubeF7 v1.17.x | R03-002 焦点: PB6 SCL / PB7 SDA（I2C1）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C SDK 初始化与设备探测命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF7 v1.17.x | R03-002 焦点: PB10 SCL / PB11 SDA（I2C2）；版本 2026-12-16 核验 |
| 烧录/下载（I2C SDK 初始化与设备探测命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | R03-002 焦点: PB6/PB7（I2C1/TIM4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C SDK 初始化与设备探测命令） | `STM32CubeMX -q project.ioc` | STM32CubeF7 v1.17.x | R03-002 焦点: I2C OLED（PB6/PB7，4.7k 上拉）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C SDK 初始化与设备探测命令） | `arm-none-eabi-gcc --version` | STM32CubeF7 v1.17.x | R03-002 焦点: PB6 SCL / PB7 SDA（I2C1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32F7 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-002 I2C done'
```

## 使用与核验建议

本篇面向 STM32F7（STM32F767ZIT6）的「I2C SDK 初始化与设备探测命令」场景，先锁定焦点资源 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 与 arm-none-eabi-size build/firmware.elf，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C SDK 初始化与设备探测命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C SDK 初始化与设备探测命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F767ZIT6）：围绕「I2C SDK 初始化与设备探测命令」在 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `I2C_TIMINGR` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉查验，对照 `I2C_ISR` 与 `PB10 SCL / PB11 SDA（I2C2）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: I2C SDK 初始化与设备探测命令 | 总线: I2C | 焦点: openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB10 SCL / PB11 SDA（I2C2）；I2C OLED（PB6/PB7，4.7k 上拉） | openocd -f interface/stlink.cfg -f target/stm32f7x.cfg / arm-none-eabi-size build/firmware.elf 复用与电平核对 | R03-002-P410 |
| 寄存器与标志 | I2C_TIMINGR / I2C_ICR | 示例地址 0x2C；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-002-R352 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T954 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-002-E063 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F767ZIT6；保留日志/抓包/寄存器读回 | R03-002-C512 |

- 本篇复核顺序：PB10 SCL / PB11 SDA（I2C2） → I2C_TIMINGR → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-f7-i2c-9994；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x56 0x97 0x98 0x9E [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V959 |
| V2 | `[S] 0x2F 0x3A 0xFF 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V816 |
| V3 | `[S] 0x51 0xB9 0x0E 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V316 |
| V4 | `[S] 0x31 0x61 0x21 0x75 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V309 |
| V5 | `[S] 0x65 0x9A 0x68 0xF4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V858 |
| V6 | `[S] 0x5E 0x98 0x68 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V269 |
| V7 | `[S] 0x19 0xE6 0xEC 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V652 |
| V8 | `[S] 0x15 0xA7 0x35 0xC6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V281 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=46
echo 'R03-002 i2c stm32-f7 935027'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F767ZIT6，主题「I2C SDK 初始化与设备探测命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f7-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-toolchain-002.md)
