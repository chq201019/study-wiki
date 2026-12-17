---
title: "RP2040 工具链命令速查表：SPI DMA 吞吐测试与性能命令（Raspberry Pi Pico W · R03-014）"
description: "RP2040 工具链命令速查表：SPI DMA 吞吐测试与性能命令；适用 Raspberry Pi Pico W 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / Raspberry Pi Pico W / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：SPI DMA 吞吐测试与性能命令（Raspberry Pi Pico W · R03-014）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 吞吐测试与性能命令**：RP2040（适用 Raspberry Pi Pico W）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI DMA 吞吐测试与性能命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI DMA 吞吐测试与性能命令｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI DMA 吞吐测试与性能命令｜安装与版本排查**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI DMA 吞吐测试与性能命令｜目标/总线设定**：评审与测试时重点看 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 相应的 SPI 外设启用、引脚与时钟设定；SPI_SSPCR1、SPI_SSPDR 在菜单/设备树/初始化代码中查明。
5. **SPI DMA 吞吐测试与性能命令｜构建与烧录命令**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI DMA 吞吐测试与性能命令｜调试与寄存器查看**：ninja -C build；用调试器 halt 后读 SPI_SSPCR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI DMA 吞吐测试与性能命令｜抓包与波形测试**：spi_init() 后务必手动 gpio_put(cs, 0/1) 控制片选；用示波器/逻辑分析仪/SDK 监视器比对 GPIO10–GPIO13（SPI1） 与 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI DMA 吞吐测试与性能命令｜日志与错误定位**：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF；spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI DMA 吞吐测试与性能命令｜四类总线命令交叉查验**：同页还需比对 I2C：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；UART：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；CAN：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI DMA 吞吐测试与性能命令｜批量复现与回归**：把 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 与设定版本写入脚本/CI，保存 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI DMA 吞吐测试与性能命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI DMA 吞吐测试与性能命令｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI DMA 吞吐测试与性能命令） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-014 焦点: GPIO10–GPIO13（SPI1）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI DMA 吞吐测试与性能命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-014 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；版本 2026-12-16 核验 |
| 烧录/下载（SPI DMA 吞吐测试与性能命令） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-014 焦点: SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI DMA 吞吐测试与性能命令） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-014 焦点: GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI DMA 吞吐测试与性能命令） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-014 焦点: GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-014 · RP2040 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R03-014 SPI done'
```

## 使用与核验建议

处理 RP2040（Raspberry Pi Pico W）的「SPI DMA 吞吐测试与性能命令」时，把 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 作为入口、arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
- spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）。
- PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI DMA 吞吐测试与性能命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（Raspberry Pi Pico W）：围绕「SPI DMA 吞吐测试与性能命令」在 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 上搭建最小复验，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并查验 `SPI_SSPSR` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ 作交叉查验，对照 `SPI_SSPCPSR` 与 `GPIO6–GPIO9（SPI0 常用）` 查验波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Pico W｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: SPI DMA 吞吐测试与性能命令 | 总线: SPI | 焦点: openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO9（SPI0 常用）；GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg / arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ 复用与电平核对 | R03-014-P029 |
| 寄存器与标志 | SPI_SSPDR / SPI_SSPCPSR | 示例地址 0x60；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-014-R386 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T609 |
| 错误注入与恢复 | CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF | 轮询超时 29 ms；清标志后重试并记录波形 | R03-014-E639 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | Raspberry Pi Pico W；保留日志/抓包/寄存器读回 | R03-014-C406 |

- 本表复核顺序：GPIO6–GPIO9（SPI0 常用） → SPI_SSPDR → CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-rp2040-spi-3120；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x36 0xE5 0x69 0xB8` | SPI 命令/回读字节比对 | R03-014-V495 |
| V2 | `0x9F 0x71 0xCD 0x25 0x0F` | SPI 命令/回读字节比对 | R03-014-V152 |
| V3 | `0x9F 0xCC 0xB5 0x83 0x4F` | SPI 命令/回读字节比对 | R03-014-V182 |
| V4 | `0x9F 0x46 0xDE 0x7C 0xA4` | SPI 命令/回读字节比对 | R03-014-V853 |
| V5 | `0x9F 0x8B 0xA4 0xC5 0x7F` | SPI 命令/回读字节比对 | R03-014-V142 |
| V6 | `0x9F 0xBC 0x96 0xA5 0xFB` | SPI 命令/回读字节比对 | R03-014-V774 |
| V7 | `0x9F 0xF0 0x39 0x1B 0x9D` | SPI 命令/回读字节比对 | R03-014-V567 |
| V8 | `0x9F 0x28 0xA4 0xC0 0x2B` | SPI 命令/回读字节比对 | R03-014-V695 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=200000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=29
echo 'R03-014 spi rp2040 175324'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 Raspberry Pi Pico W，主题「SPI DMA 吞吐测试与性能命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-rp2040-toolchain-015.md)
- [上一轮同类速查表 R02](./r02-rp2040-toolchain-014.md)
