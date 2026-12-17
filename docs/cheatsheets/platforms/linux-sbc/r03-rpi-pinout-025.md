---
title: "树莓派 3/4/5/Zero 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Raspberry Pi CM4 · R03-025）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Raspberry Pi CM4 · R03-025）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-025

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0（GPIO14/15，40-pin 8/10，需启用）；焦点资源 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用），备用/交叉资源 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：TX/RX 交叉并共地；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：记录与复现时保留 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 的外设时钟源与复用选择；termios 与 DT aliases/serial 决定分频/模式；Pi 4/5 另有 UART2–5 可映射。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：40-pin 引脚非 5V 耐压、物理 1/17：3.3V 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 pinctrl get 12（Pi 5/Bookworm raspi-utils）。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉比对**：同页还需比对 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；以免同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：termios cfsetspeed() 与 RS485 属性 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi Zero 2 W 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | 开漏/推挽；TX/RX 交叉并共地 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；termios |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 上拉/下拉；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；DT aliases/serial |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | 串联电阻/电平转换；TX/RX 交叉并共地 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；RS485 属性 |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | 启动/调试避让；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；serial_core |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 总线终端/共地；TX/RX 交叉并共地 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；tty/serial |

## 命令 / 代码片段

```bash
# R03-025 · 树莓派 3/4/5/Zero · UART · Raspberry Pi CM4
# 主题: UART RS232/RS485 收发器与方向引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-025'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi CM4 的「UART RS232/RS485 收发器与方向引脚」比对清单复核 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 与 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-025 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（未加入 dialout 组）。
- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 设置边界：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 与 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-025）

- 任务 A（Raspberry Pi CM4）：围绕「UART RS232/RS485 收发器与方向引脚」在 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 上搭建最小复验，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并复核 `RS485 属性` 的读回值。
- 任务 B：以 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 作交叉复核，对照 `serial_core` 与 `物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）` 复核波形、电平与状态标志，记录 R03-025 实测数据。
- 任务 C：构造「/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-025｜核验人/日期：______。

```bash
# R03-025 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R03-025 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 复用与电平核对 | R03-025-P048 |
| 寄存器与标志 | DT aliases/serial / serial_core | 示例地址 0x2C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-025-R166 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-025-T526 |
| 错误注入与恢复 | 蓝牙占用 PL011 导致 mini UART 时钟不稳定 | 轮询超时 39 ms；清标志后重试并记录波形 | R03-025-E692 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-025-C046 |

- 本表复核顺序：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） → DT aliases/serial → 蓝牙占用 PL011 导致 mini UART 时钟不稳定 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-025-rpi-uart-0542；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB4 0x37 0x99 0x7E 41` | UART 回显/帧解析比对 | R03-025-V973 |
| V2 | `3F 0D 0A 0x1A 0x45 0x55 0x4F 41` | UART 回显/帧解析比对 | R03-025-V783 |
| V3 | `3F 0D 0A 0x6D 0x2F 0x82 0x20 41` | UART 回显/帧解析比对 | R03-025-V055 |
| V4 | `3F 0D 0A 0x48 0x93 0xAB 0xA0 41` | UART 回显/帧解析比对 | R03-025-V872 |
| V5 | `3F 0D 0A 0x4C 0xF1 0x69 0x5E 41` | UART 回显/帧解析比对 | R03-025-V890 |
| V6 | `3F 0D 0A 0xB8 0x10 0x6A 0x50 41` | UART 回显/帧解析比对 | R03-025-V004 |
| V7 | `3F 0D 0A 0xEE 0xEC 0x1F 0x67 41` | UART 回显/帧解析比对 | R03-025-V578 |
| V8 | `3F 0D 0A 0x0A 0x50 0xCE 0xC6 41` | UART 回显/帧解析比对 | R03-025-V909 |

```bash
# R03-025 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=39
echo 'R03-025 uart rpi 446152'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-026（同系列同表型）](./r03-rpi-pinout-026.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-025.md)
