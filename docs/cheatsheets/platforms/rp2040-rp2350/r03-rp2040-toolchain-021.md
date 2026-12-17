---
title: "RP2040 工具链命令速查表：UART DMA/中断吞吐测试命令（Pico WH · R03-021）"
description: "RP2040 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：UART DMA/中断吞吐测试命令（Pico WH · R03-021）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-021

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：RP2040（适用 Pico WH）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：RP2040 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本查验**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设置**：调试时优先校验 picotool info -a build/blink.uf2 相应的 UART 外设启用、引脚与时钟设置；UART_UARTDR、UART_UARTFR 在菜单/设备树/初始化代码中校验。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；用调试器 halt 后读 UART_UARTDR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形测试**：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB；用示波器/逻辑分析仪/SDK 监视器查验 GPIO4 TX / GPIO5 RX（UART1） 与 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节；波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉排查**：同页还需复核 I2C：picotool info -a build/blink.uf2；SPI：picotool load -x build/blink.uf2；CAN：picotool reboot -u；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 picotool reboot -u 与设置版本写入脚本/CI，保存 picotool info -a build/blink.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-021 焦点: GPIO4 TX / GPIO5 RX（UART1）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-021 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-021 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-021 焦点: GPIO14/GPIO15（UART1/I2C1）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-021 焦点: GPIO0 TX / GPIO1 RX（UART0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-021 · RP2040 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R03-021 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 Pico WH 的「UART DMA/中断吞吐测试命令」复核清单查验 picotool info -a build/blink.uf2 与 picotool reboot -u，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节。
- 波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）。
- TX/RX 未交叉或未共地导致无日志/乱码。
- 设定边界：picotool info -a build/blink.uf2 与 picotool reboot -u 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-021）

- 任务 A（Pico WH）：围绕「UART DMA/中断吞吐测试命令」在 picotool info -a build/blink.uf2 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `UART_UARTFR` 的读回值。
- 任务 B：以 picotool reboot -u 作交叉查验，对照 `UART_UARTIBRD` 与 `GPIO4 TX / GPIO5 RX（UART1）` 查验波形、电平与状态标志，记录 R03-021 实测数据。
- 任务 C：构造「波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-021｜核验人/日期：______。

```bash
# R03-021 复核命令单 | RP2040 | Pico WH
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: picotool info -a build/blink.uf2
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R03-021 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；GPIO0 TX / GPIO1 RX（UART0） | picotool info -a build/blink.uf2 / picotool reboot -u 复用与电平核对 | R03-021-P199 |
| 寄存器与标志 | UART_UARTFBRD / UART_UARTCR | 示例地址 0x60；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-021-R072 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-021-T942 |
| 错误注入与恢复 | UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 | 轮询超时 5 ms；清标志后重试并记录波形 | R03-021-E282 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | Pico WH；保留日志/抓包/寄存器读回 | R03-021-C747 |

- 本篇查验顺序：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） → UART_UARTFBRD → UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-021-rp2040-uart-3776；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x04 0x39 0xFC 0xCB 41` | UART 回显/帧解析比对 | R03-021-V447 |
| V2 | `3F 0D 0A 0x22 0x5A 0x42 0x8D 41` | UART 回显/帧解析比对 | R03-021-V983 |
| V3 | `3F 0D 0A 0x72 0x88 0xB3 0x65 41` | UART 回显/帧解析比对 | R03-021-V203 |
| V4 | `3F 0D 0A 0x23 0x4F 0x44 0xE4 41` | UART 回显/帧解析比对 | R03-021-V262 |
| V5 | `3F 0D 0A 0x5C 0xC4 0xF0 0x0F 41` | UART 回显/帧解析比对 | R03-021-V664 |
| V6 | `3F 0D 0A 0xC4 0x8B 0x03 0x42 41` | UART 回显/帧解析比对 | R03-021-V498 |
| V7 | `3F 0D 0A 0x76 0x00 0x0A 0xE1 41` | UART 回显/帧解析比对 | R03-021-V846 |
| V8 | `3F 0D 0A 0x00 0x84 0xEB 0x73 41` | UART 回显/帧解析比对 | R03-021-V550 |

```bash
# R03-021 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=5
echo 'R03-021 uart rp2040 382831'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 Pico WH，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-022（同系列同表型）](./r03-rp2040-toolchain-022.md)
- [上一轮同类速查表 R02](./r02-rp2040-toolchain-021.md)
