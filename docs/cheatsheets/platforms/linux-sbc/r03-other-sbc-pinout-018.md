---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Orange Pi Zero 3/Orange Pi 3B · R03-018）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 自动下载与 BOOT 控制引脚；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Orange Pi Zero 3/Orange Pi 3B · R03-018）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载与 BOOT 控制引脚**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「UART 自动下载与 BOOT 控制引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：Jetson UART（调试串口 ttyTHS*/ttyS*）；焦点资源 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM），备用/交叉资源 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 自动下载与 BOOT 控制引脚｜信号分组与方向**：调试串口 UART TX/RX/GND（3.3V 电平）；BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 自动下载与 BOOT 控制引脚｜电平、上拉与终端**：TX/RX 交叉共地；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 自动下载与 BOOT 控制引脚｜时钟与引脚复用约束**：设置前查验 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的外设时钟源与复用选择；RS485 属性 与 serial_core 决定分频/模式；Orange Pi/NanoPi/LicheeRV 按 DT。
6. **UART 自动下载与 BOOT 控制引脚｜启动、调试与下载避让**：Jetson 12-pin/按键排针（按模组载板）、Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **UART 自动下载与 BOOT 控制引脚｜四类总线交叉查验**：同页还需查验 I2C：Jetson I2C0–I2C8；SPI：Orange Pi/NanoPi/LicheeRV 按 SoC/DT；CAN：LicheeRV D1 按型号带 CAN；防止同一引脚被多总线/多外设占用。
8. **UART 自动下载与 BOOT 控制引脚｜典型模块引脚选择**：旋转编码器 EC11（两路 GPIO 回调/中断）、PWM 调光 LED（板级 PWM 通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 自动下载与 BOOT 控制引脚｜中断/DMA 引脚限制**：minicom/picocom 与 tty/serial 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 自动下载与 BOOT 控制引脚｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 自动下载与 BOOT 控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 自动下载与 BOOT 控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 自动下载与 BOOT 控制引脚） | 调试串口 UART TX/RX/GND（3.3V 电平） | 开漏/推挽；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；RS485 属性 |
| 时钟/控制脚（UART 自动下载与 BOOT 控制引脚） | BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | 上拉/下拉；避免 console 占用业务串口 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；serial_core |
| 复用/备用引脚（UART 自动下载与 BOOT 控制引脚） | Jetson 调试串口与 40-pin UART（按 JetPack pinmux） | 串联电阻/电平转换；TX/RX 交叉共地 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；tty/serial |
| 电平/上拉约束（UART 自动下载与 BOOT 控制引脚） | OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） | 启动/调试避让；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；termios |
| 调试与测试点（UART 自动下载与 BOOT 控制引脚） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 总线终端/共地；避免 console 占用业务串口 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；DT aliases/serial |

## 命令 / 代码片段

```bash
# R03-018 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · Orange Pi Zero 3/Orange Pi 3B
# 主题: UART 自动下载与 BOOT 控制引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-018'
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「UART 自动下载与 BOOT 控制引脚」时，把 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作为入口、BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- console 占用导致登录/业务冲突。
- Permission denied（tty/dialout 组权限）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 自动下载与 BOOT 控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「UART 自动下载与 BOOT 控制引脚」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `tty/serial` 的读回值。
- 任务 B：以 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 作交叉复核，对照 `termios` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 复核波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「Permission denied（tty/dialout 组权限）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: UART 自动下载与 BOOT 控制引脚 | 总线: UART | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 调试串口与 40-pin UART（按 JetPack pinmux）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） / BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 复用与电平核对 | R03-018-P520 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x2F；按 BeagleBone Black SRM 读回 | R03-018-R653 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T796 |
| 错误注入与恢复 | console 占用导致登录/业务冲突 | 轮询超时 17 ms；清标志后重试并记录波形 | R03-018-E174 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-018-C776 |

- 本表查验顺序：Jetson 调试串口与 40-pin UART（按 JetPack pinmux） → serial_core → console 占用导致登录/业务冲突 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-018-other-sbc-uart-9518；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x26 0x64 0x83 0x4A 41` | UART 回显/帧解析比对 | R03-018-V201 |
| V2 | `3F 0D 0A 0x5A 0xE4 0x5D 0xB2 41` | UART 回显/帧解析比对 | R03-018-V954 |
| V3 | `3F 0D 0A 0x3E 0xCC 0x18 0xAC 41` | UART 回显/帧解析比对 | R03-018-V365 |
| V4 | `3F 0D 0A 0x1E 0xD2 0x9C 0xBC 41` | UART 回显/帧解析比对 | R03-018-V800 |
| V5 | `3F 0D 0A 0xAA 0xF3 0xB3 0x83 41` | UART 回显/帧解析比对 | R03-018-V787 |
| V6 | `3F 0D 0A 0x1F 0xE0 0x48 0x30 41` | UART 回显/帧解析比对 | R03-018-V364 |
| V7 | `3F 0D 0A 0x24 0xFF 0xCA 0x69 41` | UART 回显/帧解析比对 | R03-018-V203 |
| V8 | `3F 0D 0A 0xFE 0x08 0x21 0x4E 41` | UART 回显/帧解析比对 | R03-018-V610 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=300000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-018 uart other-sbc 866818'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「UART 自动下载与 BOOT 控制引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-019（同系列同表型）](./r03-other-sbc-pinout-019.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-018.md)
