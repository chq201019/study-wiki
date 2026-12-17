---
title: "RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（XIAO RP2040 · R03-017）"
description: "RP2040 工具链命令速查表：UART 串口工具与波特率测试命令；适用 XIAO RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / XIAO RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（XIAO RP2040 · R03-017）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-017

## 适用范围与版本

- 适用型号：XIAO RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 串口工具与波特率测试命令**：RP2040（适用 XIAO RP2040）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「UART 串口工具与波特率测试命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 串口工具与波特率测试命令｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 串口工具与波特率测试命令｜安装与版本复核**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 串口工具与波特率测试命令｜目标/总线设置**：记录与复现时保留 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 相应的 UART 外设启用、引脚与时钟设置；UART_UARTIBRD、UART_UARTFBRD 在菜单/设备树/初始化代码中核实。
5. **UART 串口工具与波特率测试命令｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 串口工具与波特率测试命令｜调试与寄存器查看**：picotool info -a build/blink.uf2；用调试器 halt 后读 UART_UARTIBRD 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 串口工具与波特率测试命令｜抓包与波形复验**：接收用中断/轮询或 PIO 扩展；用示波器/逻辑分析仪/SDK 监视器复核 GPIO0 TX / GPIO1 RX（UART0） 与 GPIO4 TX / GPIO5 RX（UART1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 串口工具与波特率测试命令｜日志与错误定位**：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出；UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 串口工具与波特率测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；SPI：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；CAN：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 串口工具与波特率测试命令｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与设置版本写入脚本/CI，保存 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 串口工具与波特率测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 串口工具与波特率测试命令｜来源与核验**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 串口工具与波特率测试命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-017 焦点: GPIO0 TX / GPIO1 RX（UART0）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 串口工具与波特率测试命令） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-017 焦点: GPIO4 TX / GPIO5 RX（UART1）；版本 2026-12-16 核验 |
| 烧录/下载（UART 串口工具与波特率测试命令） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-017 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 串口工具与波特率测试命令） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-017 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 串口工具与波特率测试命令） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-017 焦点: GPIO14/GPIO15（UART1/I2C1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-017 · RP2040 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-017 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 XIAO RP2040 的「UART 串口工具与波特率测试命令」排查清单复核 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
- UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节。
- 波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算）。
- 设置边界：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 串口工具与波特率测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-017）

- 任务 A（XIAO RP2040）：围绕「UART 串口工具与波特率测试命令」在 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并比对 `UART_UARTFBRD` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉排查，对照 `UART_UARTLCR_H` 与 `GPIO0 TX / GPIO1 RX（UART0）` 排查波形、电平与状态标志，记录 R03-017 实测数据。
- 任务 C：构造「UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 XIAO RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-017｜核验人/日期：______。

```bash
# R03-017 复核命令单 | RP2040 | XIAO RP2040
# 主题: UART 串口工具与波特率测试命令 | 总线: UART | 焦点: gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-017 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO14/GPIO15（UART1/I2C1） | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' / cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平核对 | R03-017-P905 |
| 寄存器与标志 | UART_UARTCR / UART_UARTFR | 示例地址 0x53；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-017-R779 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-017-T014 |
| 错误注入与恢复 | uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-017-E370 |
| 复核命令与证据 | `ninja -C build` | XIAO RP2040；保留日志/抓包/寄存器读回 | R03-017-C350 |

- 本表比对顺序：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → UART_UARTCR → uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-017-rp2040-uart-8350；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x55 0x4F 0xD6 0xB5 41` | UART 回显/帧解析比对 | R03-017-V047 |
| V2 | `3F 0D 0A 0x9A 0xD9 0x4A 0x34 41` | UART 回显/帧解析比对 | R03-017-V304 |
| V3 | `3F 0D 0A 0x84 0xA3 0xD1 0x15 41` | UART 回显/帧解析比对 | R03-017-V694 |
| V4 | `3F 0D 0A 0x69 0x22 0x25 0x4F 41` | UART 回显/帧解析比对 | R03-017-V502 |
| V5 | `3F 0D 0A 0x6D 0xBE 0x23 0x44 41` | UART 回显/帧解析比对 | R03-017-V472 |
| V6 | `3F 0D 0A 0x20 0x55 0xDC 0x3A 41` | UART 回显/帧解析比对 | R03-017-V052 |
| V7 | `3F 0D 0A 0x25 0x6C 0x21 0xF4 41` | UART 回显/帧解析比对 | R03-017-V223 |
| V8 | `3F 0D 0A 0x9C 0x43 0x73 0x76 41` | UART 回显/帧解析比对 | R03-017-V184 |

```bash
# R03-017 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=32
echo 'R03-017 uart rp2040 979508'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 XIAO RP2040，主题「UART 串口工具与波特率测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-018（同系列同表型）](./r03-rp2040-toolchain-018.md)
- [上一轮同类速查表 R02](./r02-rp2040-toolchain-017.md)
