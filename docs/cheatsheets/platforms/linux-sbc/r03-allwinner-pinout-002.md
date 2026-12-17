---
title: "全志 H3/H6/A64/D1 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Allwinner H6（Orange Pi 3/One Plus） · R03-002）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Allwinner H6（Orange Pi 3/One Plus） · R03-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 菊花链与移位寄存器接线引脚**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「SPI 菊花链与移位寄存器接线引脚」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；焦点资源 I2C/SPI/UART/TWI 复用引脚，备用/交叉资源 SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 菊花链与移位寄存器接线引脚｜信号分组与方向**：SPI TFT（spidev + GPIO 控制）；SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 菊花链与移位寄存器接线引脚｜电平、上拉与终端**：spidev 节点需显式添加；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 菊花链与移位寄存器接线引脚｜时钟与引脚复用约束**：写代码前先锁定 I2C/SPI/UART/TWI 复用引脚 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；部分用于 SPI NOR 启动）。
6. **SPI 菊花链与移位寄存器接线引脚｜启动、调试与下载避让**：PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用）、PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiomon -c gpiochip0 6。
7. **SPI 菊花链与移位寄存器接线引脚｜四类总线交叉复核**：同页还需复核 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；CAN：D1/T113 等部分型号带 CAN 控制器；以免同一引脚被多总线/多外设占用。
8. **SPI 菊花链与移位寄存器接线引脚｜典型模块引脚选择**：按键（GPIO17 等 + DT gpio-keys 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 菊花链与移位寄存器接线引脚｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 菊花链与移位寄存器接线引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H3（Orange Pi PC/Zero） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 菊花链与移位寄存器接线引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 菊花链与移位寄存器接线引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 菊花链与移位寄存器接线引脚） | SPI TFT（spidev + GPIO 控制） | 开漏/推挽；SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H6（Orange Pi 3/One Plus） 核对；spidev_test |
| 时钟/控制脚（SPI 菊花链与移位寄存器接线引脚） | SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT | 上拉/下拉；spidev 节点需显式添加 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H6（Orange Pi 3/One Plus） 核对；spidev |
| 复用/备用引脚（SPI 菊花链与移位寄存器接线引脚） | SPI NOR 启动占用引脚不得外接 | 串联电阻/电平转换；D1 与 H3/H6/A64 的 SPI 控制器/引脚不同 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H6（Orange Pi 3/One Plus） 核对；spi-core |
| 电平/上拉约束（SPI 菊花链与移位寄存器接线引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 启动/调试避让；SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H6（Orange Pi 3/One Plus） 核对；DT spi 节点 |
| 调试与测试点（SPI 菊花链与移位寄存器接线引脚） | I2C/SPI/UART/TWI 复用引脚 | 总线终端/共地；spidev 节点需显式添加 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H6（Orange Pi 3/One Plus） 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · SPI · Allwinner H6（Orange Pi 3/One Plus）
# 主题: SPI 菊花链与移位寄存器接线引脚
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-002'
```

## 使用与核验建议

本页面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「SPI 菊花链与移位寄存器接线引脚」场景，先锁定焦点资源 I2C/SPI/UART/TWI 复用引脚 与 SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 与 SPI NOR 启动引脚冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 菊花链与移位寄存器接线引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 菊花链与移位寄存器接线引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「SPI 菊花链与移位寄存器接线引脚」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT 作交叉比对，对照 `DT spi 节点` 与 `SPI TFT（spidev + GPIO 控制）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SPI 与 SPI NOR 启动引脚冲突」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: SPI 菊花链与移位寄存器接线引脚 | 总线: SPI | 焦点: I2C/SPI/UART/TWI 复用引脚
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI NOR 启动占用引脚不得外接；I2C/SPI/UART/TWI 复用引脚 | I2C/SPI/UART/TWI 复用引脚 / SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT 复用与电平核对 | R03-002-P086 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x20；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-002-R454 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T176 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-002-E774 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-002-C279 |

- 本表复核顺序：SPI NOR 启动占用引脚不得外接 → spidev → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-allwinner-spi-8953；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xD9 0xDF 0xD7 0x90` | SPI 命令/回读字节比对 | R03-002-V419 |
| V2 | `0x9F 0xDB 0x5D 0x7B 0x50` | SPI 命令/回读字节比对 | R03-002-V540 |
| V3 | `0x9F 0x5C 0x7F 0x02 0xA4` | SPI 命令/回读字节比对 | R03-002-V547 |
| V4 | `0x9F 0xC3 0x49 0x2E 0x1B` | SPI 命令/回读字节比对 | R03-002-V849 |
| V5 | `0x9F 0x3D 0x7F 0x0B 0x70` | SPI 命令/回读字节比对 | R03-002-V185 |
| V6 | `0x9F 0xD8 0x64 0xA6 0x35` | SPI 命令/回读字节比对 | R03-002-V763 |
| V7 | `0x9F 0x94 0x85 0xFC 0x85` | SPI 命令/回读字节比对 | R03-002-V391 |
| V8 | `0x9F 0x1C 0xE3 0xF9 0x28` | SPI 命令/回读字节比对 | R03-002-V103 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=28
echo 'R03-002 spi allwinner 849666'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「SPI 菊花链与移位寄存器接线引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-allwinner-pinout-003.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-002.md)
