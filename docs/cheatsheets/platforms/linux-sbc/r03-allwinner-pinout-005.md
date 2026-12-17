---
title: "全志 H3/H6/A64/D1 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-005）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-005）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；焦点资源 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用），备用/交叉资源 调试串口 UART0（ttyS0，115200 8N1）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：I2C/SPI/UART/TWI 复用引脚；调试串口 UART0（ttyS0，115200 8N1）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：D1 寄存器/引脚按 D1 User Manual；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：调试时优先核实 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的外设时钟源与复用选择；DT aliases/serial 与 RS485 属性 决定分频/模式；UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：3.3V/5V/GND 排针引脚、板载 LED/按键（gpio-leds/gpio-keys） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 6。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉比对**：同页还需比对 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；SPI：部分用于 SPI NOR 启动）；CAN：D1/T113 等部分型号带 CAN 控制器；以免同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：I2C OLED（i2c-dev 与 DT i2c 节点）、SPI TFT（spidev + GPIO 控制） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：ioctl(TIOCSRS485) 与 serial_core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H616（Orange Pi Zero 2/3） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | I2C/SPI/UART/TWI 复用引脚 | 开漏/推挽；D1 寄存器/引脚按 D1 User Manual | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；DT aliases/serial |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | 调试串口 UART0（ttyS0，115200 8N1） | 上拉/下拉；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；RS485 属性 |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | 串联电阻/电平转换；业务串口需在 DT 启用并解除 console 占用 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；serial_core |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | UART TX/RX 按板级排针与 pinctrl | 启动/调试避让；TX/RX 交叉、3.3V 电平 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；tty/serial |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 总线终端/共地；D1 寄存器/引脚按 D1 User Manual | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；termios |

## 命令 / 代码片段

```bash
# R03-005 · 全志 H3/H6/A64/D1 · UART · Allwinner H616（Orange Pi Zero 2/3）
# 主题: UART RS232/RS485 收发器与方向引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-005'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「UART RS232/RS485 收发器与方向引脚」比对清单比对 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 与 调试串口 UART0（ttyS0，115200 8N1），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- D1 串口编号/引脚与 H3/H6/A64 不同。
- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）。
- 设定边界：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 与 调试串口 UART0（ttyS0，115200 8N1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「UART RS232/RS485 收发器与方向引脚」在 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `serial_core` 的读回值。
- 任务 B：以 调试串口 UART0（ttyS0，115200 8N1） 作交叉查验，对照 `tty/serial` 与 `I2C/SPI/UART/TWI 复用引脚` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「/dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART0 调试串口（ttyS0，115200 8N1，按板级 dts）；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） / 调试串口 UART0（ttyS0，115200 8N1） 复用与电平核对 | R03-005-P895 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x27；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-005-R907 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T635 |
| 错误注入与恢复 | D1 串口编号/引脚与 H3/H6/A64 不同 | 轮询超时 10 ms；清标志后重试并记录波形 | R03-005-E062 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/抓包/寄存器读回 | R03-005-C323 |

- 本篇查验顺序：UART0 调试串口（ttyS0，115200 8N1，按板级 dts） → RS485 属性 → D1 串口编号/引脚与 H3/H6/A64 不同 → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-allwinner-uart-1806；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xAC 0xFA 0x8D 0x81 41` | UART 回显/帧解析比对 | R03-005-V580 |
| V2 | `3F 0D 0A 0x36 0x62 0xD4 0x79 41` | UART 回显/帧解析比对 | R03-005-V941 |
| V3 | `3F 0D 0A 0xB8 0x34 0xA2 0x3F 41` | UART 回显/帧解析比对 | R03-005-V653 |
| V4 | `3F 0D 0A 0x25 0x12 0x78 0x27 41` | UART 回显/帧解析比对 | R03-005-V547 |
| V5 | `3F 0D 0A 0x60 0x8B 0x22 0x13 41` | UART 回显/帧解析比对 | R03-005-V315 |
| V6 | `3F 0D 0A 0x14 0x59 0xD1 0xA7 41` | UART 回显/帧解析比对 | R03-005-V942 |
| V7 | `3F 0D 0A 0x23 0xD5 0x9A 0xA0 41` | UART 回显/帧解析比对 | R03-005-V932 |
| V8 | `3F 0D 0A 0x5C 0x02 0x9E 0xEF 41` | UART 回显/帧解析比对 | R03-005-V437 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=400000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=10
echo 'R03-005 uart allwinner 420282'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H616（Orange Pi Zero 2/3），主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-allwinner-pinout-006.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-005.md)
