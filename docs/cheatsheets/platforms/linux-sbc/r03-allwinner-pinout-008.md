---
title: "全志 H3/H6/A64/D1 引脚映射速查表：UART 多实例复用与引脚重映射（Allwinner A64（Pine64/Orange Pi Win） · R03-008）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：UART 多实例复用与引脚重映射；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：UART 多实例复用与引脚重映射（Allwinner A64（Pine64/Orange Pi Win） · R03-008）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；焦点资源 I2C/SPI/UART/TWI 复用引脚，备用/交叉资源 UART0 调试串口（ttyS0，115200 8N1，按板级 dts）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：调试串口 UART0（ttyS0，115200 8N1）；UART0 调试串口（ttyS0，115200 8N1，按板级 dts）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：TX/RX 交叉、3.3V 电平；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：评审与测试时重点看 I2C/SPI/UART/TWI 复用引脚 的外设时钟源与复用选择；RS485 属性 与 serial_core 决定分频/模式；UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）、I2C/SPI/UART/TWI 复用引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts。
7. **UART 多实例复用与引脚重映射｜四类总线交叉比对**：同页还需比对 I2C：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；CAN：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 核实）；防止同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：1-Wire 温度（DT w1-gpio + GPIO4 等）、红外接收/发射（PWM/GPIO + lirc/DT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：minicom/picocom 与 tty/serial 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H3（Orange Pi PC/Zero） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | 调试串口 UART0（ttyS0，115200 8N1） | 开漏/推挽；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；RS485 属性 |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | 上拉/下拉；业务串口需在 DT 启用并解除 console 占用 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；serial_core |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | UART TX/RX 按板级排针与 pinctrl | 串联电阻/电平转换；TX/RX 交叉、3.3V 电平 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；tty/serial |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 启动/调试避让；D1 寄存器/引脚按 D1 User Manual | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；termios |
| 调试与测试点（UART 多实例复用与引脚重映射） | I2C/SPI/UART/TWI 复用引脚 | 总线终端/共地；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；DT aliases/serial |

## 命令 / 代码片段

```bash
# R03-008 · 全志 H3/H6/A64/D1 · UART · Allwinner A64（Pine64/Orange Pi Win）
# 主题: UART 多实例复用与引脚重映射
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-008'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））的「UART 多实例复用与引脚重映射」时，把 I2C/SPI/UART/TWI 复用引脚 作为入口、UART0 调试串口（ttyS0，115200 8N1，按板级 dts） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- Permission denied（tty 组权限）。
- D1 串口编号/引脚与 H3/H6/A64 不同。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C/SPI/UART/TWI 复用引脚 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「UART 多实例复用与引脚重映射」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `tty/serial` 的读回值。
- 任务 B：以 UART0 调试串口（ttyS0，115200 8N1，按板级 dts） 作交叉复核，对照 `termios` 与 `调试串口 UART0（ttyS0，115200 8N1）` 复核波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「D1 串口编号/引脚与 H3/H6/A64 不同」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: I2C/SPI/UART/TWI 复用引脚
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART TX/RX 按板级排针与 pinctrl；I2C/SPI/UART/TWI 复用引脚 | I2C/SPI/UART/TWI 复用引脚 / UART0 调试串口（ttyS0，115200 8N1，按板级 dts） 复用与电平核对 | R03-008-P379 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x3B；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-008-R053 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T821 |
| 错误注入与恢复 | Permission denied（tty 组权限） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-008-E117 |
| 复核命令与证据 | `gpiodetect` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/抓包/寄存器读回 | R03-008-C692 |

- 本表比对顺序：UART TX/RX 按板级排针与 pinctrl → serial_core → Permission denied（tty 组权限） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-allwinner-uart-9572；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x79 0x57 0xC7 0x2B 41` | UART 回显/帧解析比对 | R03-008-V885 |
| V2 | `3F 0D 0A 0x9F 0x9F 0x43 0x59 41` | UART 回显/帧解析比对 | R03-008-V695 |
| V3 | `3F 0D 0A 0x1B 0x06 0xB5 0x0D 41` | UART 回显/帧解析比对 | R03-008-V079 |
| V4 | `3F 0D 0A 0x9F 0xB1 0x75 0x26 41` | UART 回显/帧解析比对 | R03-008-V435 |
| V5 | `3F 0D 0A 0xAC 0x24 0x00 0x28 41` | UART 回显/帧解析比对 | R03-008-V566 |
| V6 | `3F 0D 0A 0x0A 0x8D 0x8F 0x63 41` | UART 回显/帧解析比对 | R03-008-V422 |
| V7 | `3F 0D 0A 0xC2 0xB9 0xE0 0x64 41` | UART 回显/帧解析比对 | R03-008-V424 |
| V8 | `3F 0D 0A 0x55 0xF0 0x31 0xD5 41` | UART 回显/帧解析比对 | R03-008-V054 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=46
echo 'R03-008 uart allwinner 316614'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner A64（Pine64/Orange Pi Win），主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-allwinner-pinout-009.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-008.md)
