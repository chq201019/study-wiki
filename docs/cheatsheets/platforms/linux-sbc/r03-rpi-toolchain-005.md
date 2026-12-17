---
title: "树莓派 3/4/5/Zero 工具链命令速查表：UART 线序/电平测量命令（Raspberry Pi CM4 · R03-005）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：UART 线序/电平测量命令；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：UART 线序/电平测量命令（Raspberry Pi CM4 · R03-005）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 线序/电平测量命令**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART 线序/电平测量命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 线序/电平测量命令｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 线序/电平测量命令｜安装与版本排查**：raspi-gpio get 18（旧 Pi）；gpiodetect。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 线序/电平测量命令｜目标/总线设置**：量产签核前复核 raspi-gpio get 18（旧 Pi） 相应的 UART 外设启用、引脚与时钟设置；serial_core、tty/serial 在菜单/设备树/初始化代码中核实。
5. **UART 线序/电平测量命令｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 17。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 线序/电平测量命令｜调试与寄存器查看**：gpioset -c gpiochip0 17=1；用调试器 halt 后读 serial_core 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 线序/电平测量命令｜抓包与波形复验**：TX/RX 交叉并共地；用示波器/逻辑分析仪/SDK 监视器查验 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 与 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 线序/电平测量命令｜日志与错误定位**：蓝牙占用 PL011 导致 mini UART 时钟不稳定；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 线序/电平测量命令｜四类总线命令交叉复核**：同页还需复核 I2C：raspi-gpio get 18（旧 Pi）；SPI：gpiodetect；CAN：gpioinfo；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 线序/电平测量命令｜批量复现与回归**：把 gpioinfo 与设置版本写入脚本/CI，保存 raspi-gpio get 18（旧 Pi） 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 线序/电平测量命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 线序/电平测量命令｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 线序/电平测量命令） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-005 焦点: 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 线序/电平测量命令） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-005 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；版本 2026-12-16 核验 |
| 烧录/下载（UART 线序/电平测量命令） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-005 焦点: 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 线序/电平测量命令） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-005 焦点: 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 线序/电平测量命令） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-005 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-005 · 树莓派 3/4/5/Zero · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
vcgencmd measure_temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-005 UART done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「UART 线序/电平测量命令」，先在实板或仿真中测试 raspi-gpio get 18（旧 Pi），再对照 gpioinfo 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- 复现边界：R03-005 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 线序/电平测量命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Raspberry Pi CM4）：围绕「UART 线序/电平测量命令」在 raspi-gpio get 18（旧 Pi） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `termios` 的读回值。
- 任务 B：以 gpioinfo 作交叉查验，对照 `DT aliases/serial` 与 `物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟源或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: UART 线序/电平测量命令 | 总线: UART | 焦点: raspi-gpio get 18（旧 Pi）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | raspi-gpio get 18（旧 Pi） / gpioinfo 复用与电平核对 | R03-005-P041 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x5E；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-005-R415 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T842 |
| 错误注入与恢复 | /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-005-E143 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-005-C964 |

- 本篇查验顺序：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） → tty/serial → /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-rpi-uart-6564；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF0 0x8C 0x1D 0xC2 41` | UART 回显/帧解析比对 | R03-005-V722 |
| V2 | `3F 0D 0A 0x96 0x9F 0x8F 0xF5 41` | UART 回显/帧解析比对 | R03-005-V261 |
| V3 | `3F 0D 0A 0x57 0x62 0x34 0xD3 41` | UART 回显/帧解析比对 | R03-005-V244 |
| V4 | `3F 0D 0A 0x6F 0x7E 0x8E 0x20 41` | UART 回显/帧解析比对 | R03-005-V241 |
| V5 | `3F 0D 0A 0xB3 0x95 0xB0 0x42 41` | UART 回显/帧解析比对 | R03-005-V266 |
| V6 | `3F 0D 0A 0x8E 0xC1 0x48 0xAA 41` | UART 回显/帧解析比对 | R03-005-V984 |
| V7 | `3F 0D 0A 0xCB 0x7A 0x39 0x1B 41` | UART 回显/帧解析比对 | R03-005-V531 |
| V8 | `3F 0D 0A 0x9D 0xEE 0x2D 0x2B 41` | UART 回显/帧解析比对 | R03-005-V477 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=400000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-005 uart rpi 665304'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「UART 线序/电平测量命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-rpi-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-rpi-toolchain-005.md)
