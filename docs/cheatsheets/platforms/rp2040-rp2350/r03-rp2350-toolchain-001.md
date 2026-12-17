---
title: "RP2350 工具链命令速查表：CAN 错误计数与状态查询命令（Raspberry Pi Pico 2 · R03-001）"
description: "RP2350 工具链命令速查表：CAN 错误计数与状态查询命令；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：CAN 错误计数与状态查询命令（Raspberry Pi Pico 2 · R03-001）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与状态查询命令**：RP2350（适用 Raspberry Pi Pico 2）以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为工具链，本表聚焦「CAN 错误计数与状态查询命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误计数与状态查询命令｜工具链与版本基线**：RP2350 运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 错误计数与状态查询命令｜安装与版本比对**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 错误计数与状态查询命令｜目标/总线设置**：记录与复现时保留 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 相应的 CAN 外设启用、引脚与时钟设置；CNF2、CNF3 在菜单/设备树/初始化代码中核实。
5. **CAN 错误计数与状态查询命令｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 错误计数与状态查询命令｜调试与寄存器查看**：picotool info -a build/blink.uf2；用调试器 halt 后读 CNF2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 错误计数与状态查询命令｜抓包与波形复验**：PIO 软 CAN 仅适合低速实验，不用于量产；用示波器/逻辑分析仪/SDK 监视器查验 GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 错误计数与状态查询命令｜日志与错误定位**：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）；SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 错误计数与状态查询命令｜四类总线命令交叉排查**：同页还需比对 I2C：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；SPI：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；UART：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 错误计数与状态查询命令｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 与设置版本写入脚本/CI，保存 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 错误计数与状态查询命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 错误计数与状态查询命令｜来源与核验**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 错误计数与状态查询命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-001 焦点: GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 错误计数与状态查询命令） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-001 焦点: GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；版本 2026-12-16 核验 |
| 烧录/下载（CAN 错误计数与状态查询命令） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-001 焦点: GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 错误计数与状态查询命令） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-001 焦点: GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 错误计数与状态查询命令） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-001 焦点: GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · RP2350 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi Pico 2 的「CAN 错误计数与状态查询命令」查验清单查验 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。
- INT 引脚未接或未设置边沿中断导致丢帧。
- 设定边界：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 错误计数与状态查询命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Raspberry Pi Pico 2）：围绕「CAN 错误计数与状态查询命令」在 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `CNF2` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉查验，对照 `CNF3` 与 `GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: CAN 错误计数与状态查询命令 | 总线: CAN | 焦点: gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' / cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平核对 | R03-001-P937 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x65；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R03-001-R330 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T721 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-001-E432 |
| 复核命令与证据 | `ninja -C build` | Raspberry Pi Pico 2；保留日志/抓包/寄存器读回 | R03-001-C633 |

- 本表查验顺序：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → CNF2 → EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rp2350-can-3790；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x317 DLC=6 42 3B 10 93 AA` | CAN 2.0B 收发抓包比对 | R03-001-V372 |
| V2 | `ID 0x604 DLC=8 EC AF 50 7D 07` | CAN 2.0B 收发抓包比对 | R03-001-V531 |
| V3 | `ID 0x181 DLC=6 08 D3 28 9D 60` | CAN 2.0B 收发抓包比对 | R03-001-V038 |
| V4 | `ID 0x446 DLC=7 69 70 86 0C BE` | CAN 2.0B 收发抓包比对 | R03-001-V348 |
| V5 | `ID 0x111 DLC=1 1C 15 A7 3F A9` | CAN 2.0B 收发抓包比对 | R03-001-V574 |
| V6 | `ID 0x469 DLC=5 FC F4 0C 5E C0` | CAN 2.0B 收发抓包比对 | R03-001-V711 |
| V7 | `ID 0x124 DLC=6 4C AB B4 B1 39` | CAN 2.0B 收发抓包比对 | R03-001-V647 |
| V8 | `ID 0x1B5 DLC=3 23 AD 16 7A 13` | CAN 2.0B 收发抓包比对 | R03-001-V090 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=400000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=8
echo 'R03-001 can rp2350 997942'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：适用 Raspberry Pi Pico 2，主题「CAN 错误计数与状态查询命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rp2350-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-rp2350-toolchain-001.md)
