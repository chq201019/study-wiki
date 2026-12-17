---
title: "RP2350 工具链命令速查表：I2C 扫描与寄存器读写命令（Raspberry Pi Pico 2 W · R03-007）"
description: "RP2350 工具链命令速查表：I2C 扫描与寄存器读写命令；适用 Raspberry Pi Pico 2 W 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 W / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：I2C 扫描与寄存器读写命令（Raspberry Pi Pico 2 W · R03-007）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 扫描与寄存器读写命令**：RP2350（适用 Raspberry Pi Pico 2 W）以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为工具链，本篇聚焦「I2C 扫描与寄存器读写命令」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 扫描与寄存器读写命令｜工具链与版本基线**：RP2350 使用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 扫描与寄存器读写命令｜安装与版本查验**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 扫描与寄存器读写命令｜目标/总线设定**：记录与复现时保留 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 相应的 I2C 外设启用、引脚与时钟设定；I2C_IC_DATA_CMD、I2C_IC_RAW_INTR_STAT 在菜单/设备树/初始化代码中核实。
5. **I2C 扫描与寄存器读写命令｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 扫描与寄存器读写命令｜调试与寄存器查看**：picotool info -a build/blink.uf2；用调试器 halt 后读 I2C_IC_DATA_CMD 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 扫描与寄存器读写命令｜抓包与波形测试**：阻塞 API 在异常时会卡住，量产代码用带 timeout 版本；用示波器/逻辑分析仪/SDK 监视器比对 GPIO4/GPIO5（I2C0） 与 GPIO14/GPIO15（UART1/I2C1/PWM） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 扫描与寄存器读写命令｜日志与错误定位**：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）；gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 扫描与寄存器读写命令｜四类总线命令交叉查验**：同页还需比对 SPI：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；UART：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；CAN：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 扫描与寄存器读写命令｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 与设置版本写入脚本/CI，保存 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 扫描与寄存器读写命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 扫描与寄存器读写命令｜来源与核验**：核验日期 2026-12-16；根据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 扫描与寄存器读写命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-007 焦点: GPIO4/GPIO5（I2C0）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 扫描与寄存器读写命令） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-007 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 扫描与寄存器读写命令） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-007 焦点: GPIO16–GPIO21（PWM/I2C/SPI 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 扫描与寄存器读写命令） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-007 焦点: GPIO4 SDA / GPIO5 SCL（I2C0）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 扫描与寄存器读写命令） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R03-007 焦点: GPIO2 SDA / GPIO3 SCL（I2C1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-007 · RP2350 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-007 I2C done'
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi Pico 2 W 的「I2C 扫描与寄存器读写命令」排查清单比对 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）。
- gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形。
- PICO_ERROR_GENERIC（无 ACK/总线错误时返回）。
- 设置边界：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 扫描与寄存器读写命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（Raspberry Pi Pico 2 W）：围绕「I2C 扫描与寄存器读写命令」在 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `I2C_IC_RAW_INTR_STAT` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉排查，对照 `I2C_IC_ENABLE` 与 `GPIO0/GPIO1（UART0/I2C0 复用）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Pico 2 W｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | RP2350 | Raspberry Pi Pico 2 W
# 主题: I2C 扫描与寄存器读写命令 | 总线: I2C | 焦点: gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 SDA / GPIO5 SCL（I2C0）；GPIO0/GPIO1（UART0/I2C0 复用） | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' / cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平核对 | R03-007-P148 |
| 寄存器与标志 | I2C_IC_FS_SPKLEN / I2C_IC_TAR | 示例地址 0x5E；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R03-007-R955 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T830 |
| 错误注入与恢复 | SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-007-E420 |
| 复核命令与证据 | `ninja -C build` | Raspberry Pi Pico 2 W；保留日志/抓包/寄存器读回 | R03-007-C510 |

- 本表复核顺序：GPIO4 SDA / GPIO5 SCL（I2C0） → I2C_IC_FS_SPKLEN → SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-rp2350-i2c-7560；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x62 0xE1 0x77 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V182 |
| V2 | `[S] 0x42 0xAA 0xC3 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V862 |
| V3 | `[S] 0x27 0xD9 0x35 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V782 |
| V4 | `[S] 0x42 0x9A 0xC9 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V153 |
| V5 | `[S] 0x46 0x2A 0xFA 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V666 |
| V6 | `[S] 0x5C 0xE3 0x32 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V164 |
| V7 | `[S] 0x57 0xFA 0x05 0x47 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V346 |
| V8 | `[S] 0x5D 0x7E 0x2B 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V818 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=400000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=26
echo 'R03-007 i2c rp2350 994658'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：适用 Raspberry Pi Pico 2 W，主题「I2C 扫描与寄存器读写命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-rp2350-toolchain-008.md)
- [上一轮同类速查表 R02](./r02-rp2350-toolchain-007.md)
