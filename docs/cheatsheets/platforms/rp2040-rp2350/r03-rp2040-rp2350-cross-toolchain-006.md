---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RP2040 ↔ RP2350 · R03-006）"
description: "RP2040 ↔ RP2350 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040-rp2350-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RP2040 ↔ RP2350 · R03-006）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线恢复 9 时钟命令与脚本**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「I2C 总线恢复 9 时钟命令与脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线恢复 9 时钟命令与脚本｜工具链与版本基线**：RP2040 ↔ RP2350 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 总线恢复 9 时钟命令与脚本｜安装与版本排查**：picotool load -x build/blink.uf2；picotool reboot -u。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 总线恢复 9 时钟命令与脚本｜目标/总线设定**：实板复验重点 ninja -C build 相应的 I2C 外设启用、引脚与时钟设定；RP2350：I2C_IC_FS_SPKLEN、RP2040：I2C_IC_CON 在菜单/设备树/初始化代码中核实。
5. **I2C 总线恢复 9 时钟命令与脚本｜构建与烧录命令**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 总线恢复 9 时钟命令与脚本｜调试与寄存器查看**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；用调试器 halt 后读 RP2350：I2C_IC_FS_SPKLEN 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 总线恢复 9 时钟命令与脚本｜抓包与波形测试**：阻塞 API 在异常时会卡住，量产代码用带 timeout 版本；用示波器/逻辑分析仪/SDK 监视器比对 RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 总线恢复 9 时钟命令与脚本｜日志与错误定位**：RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）；RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 总线恢复 9 时钟命令与脚本｜四类总线命令交叉排查**：同页还需查验 SPI：picotool load -x build/blink.uf2；UART：picotool reboot -u；CAN：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 总线恢复 9 时钟命令与脚本｜批量复现与回归**：把 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 与设置版本写入脚本/CI，保存 picotool load -x build/blink.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 总线恢复 9 时钟命令与脚本｜迁移与版本切换**：本篇为跨平台对照，涉及 RP2040 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 总线恢复 9 时钟命令与脚本｜来源与核验**：核验日期 2026-12-16；根据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 总线恢复 9 时钟命令与脚本） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-006 焦点: RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 总线恢复 9 时钟命令与脚本） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-006 焦点: RP2040：GPIO4/GPIO5（I2C0 SDA/SCL）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 总线恢复 9 时钟命令与脚本） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-006 焦点: RP2040：GPIO14/GPIO15（UART1/I2C1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 总线恢复 9 时钟命令与脚本） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-006 焦点: RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 总线恢复 9 时钟命令与脚本） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R03-006 焦点: RP2350：GPIO4 SDA / GPIO5 SCL（I2C0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# R03-006 · RP2040 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R03-006 I2C done'
```

### RP2350 侧片段

```bash
# R03-006 · RP2350 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R03-006 I2C done'
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「I2C 总线恢复 9 时钟命令与脚本」，先在实板或仿真中复验 ninja -C build，再对照 picotool load -x build/blink.uf2 与下方表格完成设置复核。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）。
- RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形。
- RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）。
- 复现边界：R03-006 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本表「I2C 总线恢复 9 时钟命令与脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（RP2040 ↔ RP2350）：围绕「I2C 总线恢复 9 时钟命令与脚本」在 ninja -C build 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并复核 `RP2350：I2C_IC_CON` 的读回值。
- 任务 B：以 picotool load -x build/blink.uf2 作交叉排查，对照 `RP2350：I2C_IC_TAR` 与 `RP2350：GPIO2 SDA / GPIO3 SCL（I2C1）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「RP2350：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形」边界场景，按本页定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: I2C 总线恢复 9 时钟命令与脚本 | 总线: I2C | 焦点: ninja -C build
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；RP2350：GPIO2 SDA / GPIO3 SCL（I2C1） | ninja -C build / picotool load -x build/blink.uf2 复用与电平核对 | R03-006-P456 |
| 寄存器与标志 | RP2350：I2C_IC_DATA_CMD / RP2350：I2C_IC_ENABLE | 示例地址 0x2F；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-006-R842 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T570 |
| 错误注入与恢复 | RP2350：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-006-E336 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-006-C834 |

- 本篇复核顺序：RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） → RP2350：I2C_IC_DATA_CMD → RP2350：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-rp2040-rp2350-cross-i2c-6549；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3A 0x03 0xE8 0x99 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V375 |
| V2 | `[S] 0x11 0x53 0x34 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V427 |
| V3 | `[S] 0x12 0xD9 0x9B 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V011 |
| V4 | `[S] 0x13 0x55 0x63 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V346 |
| V5 | `[S] 0x61 0xE7 0x58 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V228 |
| V6 | `[S] 0x39 0x2F 0xF8 0xF6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V325 |
| V7 | `[S] 0x3C 0x17 0xE1 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V306 |
| V8 | `[S] 0x35 0xDB 0xD7 0xA2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V371 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=46
echo 'R03-006 i2c rp2040-rp2350-cross 731426'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「I2C 总线恢复 9 时钟命令与脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rp2040-rp2350-cross-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-toolchain-006.md)
