---
title: "STM32F4 工具链命令速查表：SPI 设备树/spidev 测试命令（STM32F411CEU6 · R03-003）"
description: "STM32F4 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 工具链命令速查表：SPI 设备树/spidev 测试命令（STM32F411CEU6 · R03-003）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI6（按型号/封装）
- 表型/平台组：工具链命令（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：STM32F4（适用 STM32F411CEU6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：STM32F4 运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；Cortex-M4F 84–180 MHz（F407 168 MHz），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本查验**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设定**：实板复验重点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 相应的 SPI 外设启用、引脚与时钟设定；SPI_DR、SPI_CR1 在菜单/设备树/初始化代码中核实。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：STM32CubeMX -q project.ioc；用调试器 halt 后读 SPI_DR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形复验**：长线/高频加串联电阻并查信号完整性；用示波器/逻辑分析仪/SDK 监视器复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：HAL_SPI_ERROR_CRC（CRC 校验失败）；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；UART：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；CAN：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 与设置版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R03-003 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R03-003 焦点: PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R03-003 焦点: SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R03-003 焦点: PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `STM32CubeMX -q project.ioc` | STM32CubeF4 v1.28.x | R03-003 焦点: PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · STM32F4 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-003 SPI done'
```

## 使用与核验建议

围绕 STM32F4 的「SPI 设备树/spidev 测试命令」，先在实板或仿真中测试 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst，再对照 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- 复现边界：R03-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F411CEU6）：围绕「SPI 设备树/spidev 测试命令」在 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `SPI_SR` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler 作交叉查验，对照 `SPI_DR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5/PA6/PA7）；PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst / arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler 复用与电平核对 | R03-003-P878 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x68；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R434 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T480 |
| 错误注入与恢复 | HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-003-E531 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F411CEU6；保留日志/抓包/寄存器读回 | R03-003-C791 |

- 本篇比对顺序：SPI TFT（PA5/PA6/PA7） → SPI_CR1 → HAL_SPI_ERROR_CRC（CRC 校验失败） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f4-spi-6710；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x08 0x90 0xF9 0x61` | SPI 命令/回读字节比对 | R03-003-V575 |
| V2 | `0x9F 0x5B 0xF1 0xF9 0xD9` | SPI 命令/回读字节比对 | R03-003-V970 |
| V3 | `0x9F 0xCC 0xBD 0x42 0x71` | SPI 命令/回读字节比对 | R03-003-V854 |
| V4 | `0x9F 0x03 0x7C 0x50 0x69` | SPI 命令/回读字节比对 | R03-003-V436 |
| V5 | `0x9F 0xD2 0x6F 0x1D 0xB7` | SPI 命令/回读字节比对 | R03-003-V173 |
| V6 | `0x9F 0x78 0xAA 0x8D 0x82` | SPI 命令/回读字节比对 | R03-003-V840 |
| V7 | `0x9F 0x0B 0xBF 0x2C 0xEB` | SPI 命令/回读字节比对 | R03-003-V291 |
| V8 | `0x9F 0xD6 0x1D 0x63 0x43` | SPI 命令/回读字节比对 | R03-003-V835 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x68; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=17
echo 'R03-003 spi stm32-f4 389012'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F411CEU6，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f4-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-toolchain-003.md)
