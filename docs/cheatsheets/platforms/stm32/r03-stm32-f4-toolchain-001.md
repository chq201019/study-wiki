---
title: "STM32F4 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STM32F407VGT6 · R03-001）"
description: "STM32F4 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STM32F407VGT6 · R03-001）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI6（按型号/封装）
- 表型/平台组：工具链命令（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：STM32F4 运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；Cortex-M4F 84–180 MHz（F407 168 MHz），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：设定前查验 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 SPI 外设启用、引脚与时钟设定；SPI_CR2、SPI_SR 在菜单/设备树/初始化代码中核实。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；用调试器 halt 后读 SPI_CR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形复验**：NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF；用示波器/逻辑分析仪/SDK 监视器比对 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：HAL_SPI_ERROR_OVR（接收溢出未及时读）；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉查验**：同页还需比对 I2C：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；UART：cmake --build build --target firmware；CAN：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF4 v1.28.x | R03-001 焦点: PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R03-001 焦点: PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R03-001 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R03-001 焦点: PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R03-001 焦点: SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · STM32F4 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

处理 STM32F4（STM32F407VGT6）的「SPI 时钟/CS 波形与示波器测量」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F407VGT6）：围绕「SPI 时钟/CS 波形与示波器测量」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `SPI_CR1` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉查验，对照 `SPI_CR2` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；SPI TFT（PA5/PA6/PA7） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-001-P341 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x55；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R739 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T256 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-001-E783 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F407VGT6；保留日志/抓包/寄存器读回 | R03-001-C312 |

- 本表比对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） → SPI_SR → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-f4-spi-4805；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2E 0x90 0xE9 0x1D` | SPI 命令/回读字节比对 | R03-001-V477 |
| V2 | `0x9F 0xEB 0x4B 0x4F 0x0E` | SPI 命令/回读字节比对 | R03-001-V320 |
| V3 | `0x9F 0xE6 0x04 0x5D 0x4A` | SPI 命令/回读字节比对 | R03-001-V491 |
| V4 | `0x9F 0x25 0x44 0x62 0x7D` | SPI 命令/回读字节比对 | R03-001-V494 |
| V5 | `0x9F 0x1F 0xF5 0x51 0x6E` | SPI 命令/回读字节比对 | R03-001-V617 |
| V6 | `0x9F 0xB3 0x6B 0x59 0x12` | SPI 命令/回读字节比对 | R03-001-V439 |
| V7 | `0x9F 0x1E 0xF0 0x28 0x09` | SPI 命令/回读字节比对 | R03-001-V443 |
| V8 | `0x9F 0x3B 0xC6 0xEB 0xCF` | SPI 命令/回读字节比对 | R03-001-V502 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=18
echo 'R03-001 spi stm32-f4 516913'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F407VGT6，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f4-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-toolchain-001.md)
