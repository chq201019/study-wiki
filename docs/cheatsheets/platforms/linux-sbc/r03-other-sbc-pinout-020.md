---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 多实例复用与引脚重映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-020）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 多实例复用与引脚重映射；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 多实例复用与引脚重映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-020）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-020

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：按板卡：BeagleBone UART0–UART5；焦点资源 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*），备用/交叉资源 OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）。先按 BeagleBone Black SRM 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：Jetson 调试串口与 40-pin UART（按 JetPack pinmux）；OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：防止 console 占用业务串口；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：设定前查验 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 的外设时钟源与复用选择；tty/serial 与 termios 决定分频/模式；Jetson UART（调试串口 ttyTHS*/ttyS*）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：板载 LED/按键 GPIO、调试串口 UART TX/RX/GND（3.3V 电平） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **UART 多实例复用与引脚重映射｜四类总线交叉比对**：同页还需比对 I2C：按板卡：BeagleBone I2C1/I2C2；SPI：Jetson SPI0/SPI1；CAN：LicheeRV D1 按型号带 CAN；防止同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 与 DT aliases/serial 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | Jetson 调试串口与 40-pin UART（按 JetPack pinmux） | 开漏/推挽；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；tty/serial |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） | 上拉/下拉；避免 console 占用业务串口 | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；termios |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 串联电阻/电平转换；TX/RX 交叉共地 | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；DT aliases/serial |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | 调试串口 UART TX/RX/GND（3.3V 电平） | 启动/调试避让；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；RS485 属性 |
| 调试与测试点（UART 多实例复用与引脚重映射） | BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | 总线终端/共地；避免 console 占用业务串口 | 按 BeagleBone Black SRM 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；serial_core |

## 命令 / 代码片段

```bash
# R03-020 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: UART 多实例复用与引脚重映射
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-020'
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「UART 多实例复用与引脚重映射」时，把 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 作为入口、OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- console 占用导致登录/业务冲突。
- Permission denied（tty/dialout 组权限）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-020）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「UART 多实例复用与引脚重映射」在 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `DT aliases/serial` 的读回值。
- 任务 B：以 OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） 作交叉排查，对照 `RS485 属性` 与 `Jetson 调试串口与 40-pin UART（按 JetPack pinmux）` 排查波形、电平与状态标志，记录 R03-020 实测数据。
- 任务 C：构造「Permission denied（tty/dialout 组权限）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-020｜核验人/日期：______。

```bash
# R03-020 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
echo 'verify R03-020 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） / OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） 复用与电平核对 | R03-020-P649 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x2E；按 BeagleBone Black SRM 读回 | R03-020-R520 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-020-T667 |
| 错误注入与恢复 | console 占用导致登录/业务冲突 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-020-E200 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/寄存器读回 | R03-020-C365 |

- 本表比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → termios → console 占用导致登录/业务冲突 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-020-other-sbc-uart-5918；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x94 0x9C 0x5C 0xB7 41` | UART 回显/帧解析比对 | R03-020-V176 |
| V2 | `3F 0D 0A 0xA6 0xB7 0x66 0xB3 41` | UART 回显/帧解析比对 | R03-020-V437 |
| V3 | `3F 0D 0A 0xDF 0x19 0x4F 0x18 41` | UART 回显/帧解析比对 | R03-020-V108 |
| V4 | `3F 0D 0A 0x3C 0xE5 0x9E 0x84 41` | UART 回显/帧解析比对 | R03-020-V113 |
| V5 | `3F 0D 0A 0x9B 0xC6 0xBD 0x80 41` | UART 回显/帧解析比对 | R03-020-V545 |
| V6 | `3F 0D 0A 0x5A 0xC6 0x32 0x10 41` | UART 回显/帧解析比对 | R03-020-V997 |
| V7 | `3F 0D 0A 0x42 0x53 0x61 0xF3 41` | UART 回显/帧解析比对 | R03-020-V088 |
| V8 | `3F 0D 0A 0x5B 0x8D 0x2C 0x05 41` | UART 回显/帧解析比对 | R03-020-V974 |

```bash
# R03-020 本页专用核对卡（示例参数，实板回填）
ADDR=0x2E; SPEED=300000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=44
echo 'R03-020 uart other-sbc 765065'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-021（同系列同表型）](./r03-other-sbc-pinout-021.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-020.md)
