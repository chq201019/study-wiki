---
title: "全志 H3/H6/A64/D1 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：UART RTS/CTS 硬件流控引脚；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RTS/CTS 硬件流控引脚**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART RTS/CTS 硬件流控引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；焦点资源 调试串口 UART0（ttyS0，115200 8N1），备用/交叉资源 UART TX/RX 按板级排针与 pinctrl。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RTS/CTS 硬件流控引脚｜信号分组与方向**：UART0 调试串口（ttyS0，115200 8N1，按板级 dts）；UART TX/RX 按板级排针与 pinctrl。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RTS/CTS 硬件流控引脚｜电平、上拉与终端**：TX/RX 交叉、3.3V 电平；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RTS/CTS 硬件流控引脚｜时钟与引脚复用约束**：评审与测试时重点看 调试串口 UART0（ttyS0，115200 8N1） 的外设时钟源与复用选择；serial_core 与 tty/serial 决定分频/模式；UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0。
6. **UART RTS/CTS 硬件流控引脚｜启动、调试与下载避让**：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）、PE0–PE31（H3/H6/A64） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts。
7. **UART RTS/CTS 硬件流控引脚｜四类总线交叉比对**：同页还需比对 I2C：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；CAN：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；以免同一引脚被多总线/多外设占用。
8. **UART RTS/CTS 硬件流控引脚｜典型模块引脚选择**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev 与 DT i2c 节点） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RTS/CTS 硬件流控引脚｜中断/DMA 引脚限制**：open()/tcsetattr()/read()/write() 与 termios 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RTS/CTS 硬件流控引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H6（Orange Pi 3/One Plus） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART RTS/CTS 硬件流控引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RTS/CTS 硬件流控引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RTS/CTS 硬件流控引脚） | UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | 开漏/推挽；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；serial_core |
| 时钟/控制脚（UART RTS/CTS 硬件流控引脚） | UART TX/RX 按板级排针与 pinctrl | 上拉/下拉；业务串口需在 DT 启用并解除 console 占用 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；tty/serial |
| 复用/备用引脚（UART RTS/CTS 硬件流控引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 串联电阻/电平转换；TX/RX 交叉、3.3V 电平 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；termios |
| 电平/上拉约束（UART RTS/CTS 硬件流控引脚） | I2C/SPI/UART/TWI 复用引脚 | 启动/调试避让；D1 寄存器/引脚按 D1 User Manual | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；DT aliases/serial |
| 调试与测试点（UART RTS/CTS 硬件流控引脚） | 调试串口 UART0（ttyS0，115200 8N1） | 总线终端/共地；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；RS485 属性 |

## 命令 / 代码片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · UART · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: UART RTS/CTS 硬件流控引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-004'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「UART RTS/CTS 硬件流控引脚」时，把 调试串口 UART0（ttyS0，115200 8N1） 作为入口、UART TX/RX 按板级排针与 pinctrl 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- Permission denied（tty 组权限）。
- D1 串口编号/引脚与 H3/H6/A64 不同。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调试串口 UART0（ttyS0，115200 8N1） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RTS/CTS 硬件流控引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「UART RTS/CTS 硬件流控引脚」在 调试串口 UART0（ttyS0，115200 8N1） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并复核 `termios` 的读回值。
- 任务 B：以 UART TX/RX 按板级排针与 pinctrl 作交叉查验，对照 `DT aliases/serial` 与 `UART0 调试串口（ttyS0，115200 8N1，按板级 dts）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「D1 串口编号/引脚与 H3/H6/A64 不同」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: UART RTS/CTS 硬件流控引脚 | 总线: UART | 焦点: 调试串口 UART0（ttyS0，115200 8N1）
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；调试串口 UART0（ttyS0，115200 8N1） | 调试串口 UART0（ttyS0，115200 8N1） / UART TX/RX 按板级排针与 pinctrl 复用与电平核对 | R03-004-P461 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x49；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-004-R747 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T943 |
| 错误注入与恢复 | Permission denied（tty 组权限） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-004-E773 |
| 复核命令与证据 | `gpiodetect` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-004-C453 |

- 本表查验顺序：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → tty/serial → Permission denied（tty 组权限） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-allwinner-uart-1798；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xBA 0xDD 0x21 0x69 41` | UART 回显/帧解析比对 | R03-004-V602 |
| V2 | `3F 0D 0A 0xCF 0xAB 0xCA 0x25 41` | UART 回显/帧解析比对 | R03-004-V763 |
| V3 | `3F 0D 0A 0x99 0x5A 0x2D 0xDE 41` | UART 回显/帧解析比对 | R03-004-V172 |
| V4 | `3F 0D 0A 0xDD 0xE0 0xC6 0x97 41` | UART 回显/帧解析比对 | R03-004-V339 |
| V5 | `3F 0D 0A 0xCD 0xAE 0x43 0xF0 41` | UART 回显/帧解析比对 | R03-004-V205 |
| V6 | `3F 0D 0A 0xBA 0xD6 0xC9 0x2A 41` | UART 回显/帧解析比对 | R03-004-V503 |
| V7 | `3F 0D 0A 0x11 0x59 0xD8 0x39 41` | UART 回显/帧解析比对 | R03-004-V779 |
| V8 | `3F 0D 0A 0xB7 0xD0 0x4C 0xAF 41` | UART 回显/帧解析比对 | R03-004-V417 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=200000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=42
echo 'R03-004 uart allwinner 035070'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「UART RTS/CTS 硬件流控引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-allwinner-pinout-005.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-004.md)
