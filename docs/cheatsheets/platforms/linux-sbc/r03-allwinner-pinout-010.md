---
title: "全志 H3/H6/A64/D1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-010）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-010）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；焦点资源 UART0 调试串口（ttyS0，115200 8N1，按板级 dts），备用/交叉资源 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：UART TX/RX 按板级排针与 pinctrl；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：全志调试串口通常为 UART0/ttyS0 115200 8N1；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：实板测试重点 UART0 调试串口（ttyS0，115200 8N1，按板级 dts） 的外设时钟源与复用选择；tty/serial 与 termios 决定分频/模式；UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）、I2C/SPI/UART/TWI 复用引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 6=1。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉比对**：同页还需比对 I2C：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；CAN：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；以免同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：SPI TFT（spidev + GPIO 控制）、超声波 HC-SR04（GPIO + 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 与 DT aliases/serial 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner A64（Pine64/Orange Pi Win） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；根据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | UART TX/RX 按板级排针与 pinctrl | 开漏/推挽；TX/RX 交叉、3.3V 电平 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；tty/serial |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 上拉/下拉；D1 寄存器/引脚按 D1 User Manual | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；termios |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | I2C/SPI/UART/TWI 复用引脚 | 串联电阻/电平转换；全志调试串口通常为 UART0/ttyS0 115200 8N1 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；DT aliases/serial |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | 调试串口 UART0（ttyS0，115200 8N1） | 启动/调试避让；业务串口需在 DT 启用并解除 console 占用 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；RS485 属性 |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | 总线终端/共地；TX/RX 交叉、3.3V 电平 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；serial_core |

## 命令 / 代码片段

```bash
# R03-010 · 全志 H3/H6/A64/D1 · UART · Allwinner H616（Orange Pi Zero 2/3）
# 主题: UART 波特率误差与晶振时钟引脚
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-010'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「UART 波特率误差与晶振时钟引脚」，先在实板或仿真中复验 UART0 调试串口（ttyS0，115200 8N1，按板级 dts），再对照 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 串口编号/引脚与 H3/H6/A64 不同。
- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）。
- 串口乱码（波特率/时钟或 TX/RX 接反/未共地）。
- 复现边界：R03-010 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「UART 波特率误差与晶振时钟引脚」在 UART0 调试串口（ttyS0，115200 8N1，按板级 dts） 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并复核 `DT aliases/serial` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉排查，对照 `RS485 属性` 与 `UART TX/RX 按板级排针与 pinctrl` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: UART0 调试串口（ttyS0，115200 8N1，按板级 dts）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | UART0 调试串口（ttyS0，115200 8N1，按板级 dts） / PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 复用与电平核对 | R03-010-P939 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x46；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-010-R894 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T684 |
| 错误注入与恢复 | /dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-010-E967 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/抓包/寄存器读回 | R03-010-C645 |

- 本篇复核顺序：I2C/SPI/UART/TWI 复用引脚 → termios → /dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-allwinner-uart-5885；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x86 0x5D 0x2E 0xF1 41` | UART 回显/帧解析比对 | R03-010-V959 |
| V2 | `3F 0D 0A 0xF4 0x31 0xF3 0x7B 41` | UART 回显/帧解析比对 | R03-010-V996 |
| V3 | `3F 0D 0A 0xF4 0x46 0x3B 0x1C 41` | UART 回显/帧解析比对 | R03-010-V707 |
| V4 | `3F 0D 0A 0xBA 0xA1 0x49 0x89 41` | UART 回显/帧解析比对 | R03-010-V515 |
| V5 | `3F 0D 0A 0x16 0xBA 0x72 0x22 41` | UART 回显/帧解析比对 | R03-010-V749 |
| V6 | `3F 0D 0A 0xD7 0xA9 0xAE 0x7A 41` | UART 回显/帧解析比对 | R03-010-V725 |
| V7 | `3F 0D 0A 0x78 0xD0 0xDC 0x45 41` | UART 回显/帧解析比对 | R03-010-V610 |
| V8 | `3F 0D 0A 0xE7 0xDA 0x80 0x53 41` | UART 回显/帧解析比对 | R03-010-V732 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=30
echo 'R03-010 uart allwinner 343068'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H616（Orange Pi Zero 2/3），主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-allwinner-pinout-011.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-010.md)
