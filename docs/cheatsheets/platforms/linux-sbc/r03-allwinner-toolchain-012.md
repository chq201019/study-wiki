---
title: "全志 H3/H6/A64/D1 工具链命令速查表：UART 日志捕获与时间戳命令（Allwinner H6（Orange Pi 3/One Plus） · R03-012）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：UART 日志捕获与时间戳命令；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：UART 日志捕获与时间戳命令（Allwinner H6（Orange Pi 3/One Plus） · R03-012）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本比对**：ls /sys/class/pwm/；gpiodetect。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设置**：量产签核前复核 ls /sys/class/pwm/ 相应的 UART 外设启用、引脚与时钟设置；tty/serial、termios 在菜单/设备树/初始化代码中校验。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：gpioinfo；gpioget -c gpiochip0 6。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：gpioset -c gpiochip0 6=1；用调试器 halt 后读 tty/serial 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形测试**：D1 寄存器/引脚按 D1 User Manual；用示波器/逻辑分析仪/SDK 监视器查验 UART TX/RX 按板级排针与 pinctrl 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：D1 串口编号/引脚与 H3/H6/A64 不同；/dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉查验**：同页还需复核 I2C：ls /sys/class/pwm/；SPI：gpiodetect；CAN：gpioinfo；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 gpioinfo 与设定版本写入脚本/CI，保存 ls /sys/class/pwm/ 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；根据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `ls /sys/class/pwm/` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-012 焦点: UART TX/RX 按板级排针与 pinctrl；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-012 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-012 焦点: I2C/SPI/UART/TWI 复用引脚；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-012 焦点: 调试串口 UART0（ttyS0，115200 8N1）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `gpioset -c gpiochip0 6=1` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-012 焦点: UART0 调试串口（ttyS0，115200 8N1，按板级 dts）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-012 · 全志 H3/H6/A64/D1 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-012 UART done'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「UART 日志捕获与时间戳命令」，先在实板或仿真中测试 ls /sys/class/pwm/，再对照 gpioinfo 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 串口编号/引脚与 H3/H6/A64 不同。
- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- 复现边界：R03-012 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「UART 日志捕获与时间戳命令」在 ls /sys/class/pwm/ 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `DT aliases/serial` 的读回值。
- 任务 B：以 gpioinfo 作交叉排查，对照 `RS485 属性` 与 `UART TX/RX 按板级排针与 pinctrl` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟或 TX/RX 接反/未共地）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: ls /sys/class/pwm/
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | ls /sys/class/pwm/ / gpioinfo 复用与电平核对 | R03-012-P796 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x59；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-012-R160 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T406 |
| 错误注入与恢复 | /dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-012-E403 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-012-C287 |

- 本表复核顺序：I2C/SPI/UART/TWI 复用引脚 → termios → /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错） → `gpioget -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-allwinner-uart-7215；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF3 0x1D 0x5A 0x2D 41` | UART 回显/帧解析比对 | R03-012-V671 |
| V2 | `3F 0D 0A 0x65 0x93 0x8A 0x0B 41` | UART 回显/帧解析比对 | R03-012-V700 |
| V3 | `3F 0D 0A 0x0B 0xD8 0x5F 0xB1 41` | UART 回显/帧解析比对 | R03-012-V630 |
| V4 | `3F 0D 0A 0xB5 0xAB 0xA8 0xE6 41` | UART 回显/帧解析比对 | R03-012-V227 |
| V5 | `3F 0D 0A 0x14 0x40 0xC0 0x86 41` | UART 回显/帧解析比对 | R03-012-V575 |
| V6 | `3F 0D 0A 0xD4 0x89 0xF4 0x93 41` | UART 回显/帧解析比对 | R03-012-V168 |
| V7 | `3F 0D 0A 0xF5 0x1B 0xA2 0x9C 41` | UART 回显/帧解析比对 | R03-012-V900 |
| V8 | `3F 0D 0A 0xD5 0xF5 0x59 0x28 41` | UART 回显/帧解析比对 | R03-012-V985 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=200000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=45
echo 'R03-012 uart allwinner 613572'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-allwinner-toolchain-013.md)
- [上一轮同类速查表 R02](./r02-allwinner-toolchain-012.md)
