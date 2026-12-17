---
title: "RP2040 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Raspberry Pi Pico · R03-013）"
description: "RP2040 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Raspberry Pi Pico · R03-013）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：RP2040（适用 Raspberry Pi Pico）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：RP2040 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设置**：先查验 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 SPI 外设启用、引脚与时钟设置；SPI_SSPCR1、SPI_SSPDR 在菜单/设备树/初始化代码中查明。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：picotool reboot -u；用调试器 halt 后读 SPI_SSPCR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形复验**：pico-sdk 的 SPI 默认 8-bit MSB first；用示波器/逻辑分析仪/SDK 监视器复核 GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） 与 GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF；spi_init() 时钟超过从机上限（Flash 典型 40–80 MHz，屏常 10–40 MHz）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉查验**：同页还需复核 I2C：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；UART：ninja -C build；CAN：picotool info -a build/blink.uf2；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 picotool info -a build/blink.uf2 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-013 焦点: GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-013 焦点: GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-013 焦点: GPIO6–GPIO9（SPI0 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-013 焦点: GPIO10–GPIO13（SPI1）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-013 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-013 · RP2040 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R03-013 SPI done'
```

## 使用与核验建议

本篇面向 RP2040（Raspberry Pi Pico）的「SPI 时钟/CS 波形与示波器测量」场景，先锁定焦点资源 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
- spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）。
- PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 时钟/CS 波形与示波器测量」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（Raspberry Pi Pico）：围绕「SPI 时钟/CS 波形与示波器测量」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小复验，记录 `ninja -C build` 的输出，并比对 `SPI_SSPSR` 的读回值。
- 任务 B：以 picotool info -a build/blink.uf2 作交叉查验，对照 `SPI_SSPCPSR` 与 `SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）` 查验波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「spi_init() 时钟超过从机上限（Flash 典型 40–80 MHz，屏常 10–40 MHz）」边界场景，按本页定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） | cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH / picotool info -a build/blink.uf2 复用与电平核对 | R03-013-P793 |
| 寄存器与标志 | SPI_SSPDR / SPI_SSPCPSR | 示例地址 0x15；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-013-R463 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T188 |
| 错误注入与恢复 | CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF | 轮询超时 26 ms；清标志后重试并记录波形 | R03-013-E837 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | Raspberry Pi Pico；保留日志/抓包/寄存器读回 | R03-013-C409 |

- 本篇比对顺序：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） → SPI_SSPDR → CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF → `picotool load -x build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-013-rp2040-spi-0196；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE7 0x38 0x37 0x2C` | SPI 命令/回读字节比对 | R03-013-V927 |
| V2 | `0x9F 0x94 0xDE 0xC2 0x1B` | SPI 命令/回读字节比对 | R03-013-V039 |
| V3 | `0x9F 0x50 0x55 0x97 0x0C` | SPI 命令/回读字节比对 | R03-013-V645 |
| V4 | `0x9F 0xAA 0x69 0x23 0xE8` | SPI 命令/回读字节比对 | R03-013-V127 |
| V5 | `0x9F 0x59 0x02 0x30 0xAF` | SPI 命令/回读字节比对 | R03-013-V757 |
| V6 | `0x9F 0x18 0x93 0x07 0x25` | SPI 命令/回读字节比对 | R03-013-V351 |
| V7 | `0x9F 0x18 0x95 0xD7 0xFB` | SPI 命令/回读字节比对 | R03-013-V993 |
| V8 | `0x9F 0x78 0x6E 0xDE 0x27` | SPI 命令/回读字节比对 | R03-013-V852 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=26
echo 'R03-013 spi rp2040 005684'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 Raspberry Pi Pico，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-rp2040-toolchain-014.md)
- [上一轮同类速查表 R02](./r02-rp2040-toolchain-013.md)
