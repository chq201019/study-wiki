---
title: "全志 H3/H6/A64/D1 引脚映射速查表：SPI 串联电阻与电平转换引脚（Allwinner H3（Orange Pi PC/Zero） · R03-001）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：SPI 串联电阻与电平转换引脚；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：SPI 串联电阻与电平转换引脚（Allwinner H3（Orange Pi PC/Zero） · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 串联电阻与电平转换引脚**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「SPI 串联电阻与电平转换引脚」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：部分用于 SPI NOR 启动）；焦点资源 SPI NOR 启动占用引脚不得外接，备用/交叉资源 I2C/SPI/UART/TWI 复用引脚。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 串联电阻与电平转换引脚｜信号分组与方向**：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；I2C/SPI/UART/TWI 复用引脚。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 串联电阻与电平转换引脚｜电平、上拉与终端**：spidev 节点需显式添加；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 串联电阻与电平转换引脚｜时钟与引脚复用约束**：量产签核前复核 SPI NOR 启动占用引脚不得外接 的外设时钟源与复用选择；DT spi 节点 与 pinctrl spi 复用 决定分频/模式；SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT。
6. **SPI 串联电阻与电平转换引脚｜启动、调试与下载避让**：PA0–PA31（H3/H6/A64/D1 通用/外设复用）、PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **SPI 串联电阻与电平转换引脚｜四类总线交叉比对**：同页还需比对 I2C：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0；CAN：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）；防止同一引脚被多总线/多外设占用。
8. **SPI 串联电阻与电平转换引脚｜典型模块引脚选择**：舵机 SG90（50 Hz PWM，外部 5V 供电共地）、无源蜂鸣器（PWM 通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 串联电阻与电平转换引脚｜中断/DMA 引脚限制**：spidev_test 与 spidev_test 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 串联电阻与电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 串联电阻与电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 串联电阻与电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；根据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 串联电阻与电平转换引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 开漏/推挽；SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；DT spi 节点 |
| 时钟/控制脚（SPI 串联电阻与电平转换引脚） | I2C/SPI/UART/TWI 复用引脚 | 上拉/下拉；spidev 节点需显式添加 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；pinctrl spi 复用 |
| 复用/备用引脚（SPI 串联电阻与电平转换引脚） | SPI TFT（spidev + GPIO 控制） | 串联电阻/电平转换；D1 与 H3/H6/A64 的 SPI 控制器/引脚不同 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；spidev_test |
| 电平/上拉约束（SPI 串联电阻与电平转换引脚） | SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT | 启动/调试避让；SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；spidev |
| 调试与测试点（SPI 串联电阻与电平转换引脚） | SPI NOR 启动占用引脚不得外接 | 总线终端/共地；spidev 节点需显式添加 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；spi-core |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · SPI · Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI 串联电阻与电平转换引脚
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-001'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「SPI 串联电阻与电平转换引脚」，先在实板或仿真中复验 SPI NOR 启动占用引脚不得外接，再对照 I2C/SPI/UART/TWI 复用引脚 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 主线与 BSP 设备树引脚/节点不一致。
- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-001 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 串联电阻与电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI 串联电阻与电平转换引脚」在 SPI NOR 启动占用引脚不得外接 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `spidev_test` 的读回值。
- 任务 B：以 I2C/SPI/UART/TWI 复用引脚 作交叉复核，对照 `spidev` 与 `PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI 串联电阻与电平转换引脚 | 总线: SPI | 焦点: SPI NOR 启动占用引脚不得外接
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO 控制）；SPI NOR 启动占用引脚不得外接 | SPI NOR 启动占用引脚不得外接 / I2C/SPI/UART/TWI 复用引脚 复用与电平核对 | R03-001-P604 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x5B；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R532 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T505 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-001-E558 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-001-C886 |

- 本篇查验顺序：SPI TFT（spidev + GPIO 控制） → pinctrl spi 复用 → /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） → `gpioget -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-allwinner-spi-5074；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x26 0xB4 0x70 0xDC` | SPI 命令/回读字节比对 | R03-001-V029 |
| V2 | `0x9F 0xF0 0xE3 0x6E 0x6F` | SPI 命令/回读字节比对 | R03-001-V637 |
| V3 | `0x9F 0xF1 0x31 0xAD 0x59` | SPI 命令/回读字节比对 | R03-001-V468 |
| V4 | `0x9F 0x9A 0x08 0x53 0x68` | SPI 命令/回读字节比对 | R03-001-V431 |
| V5 | `0x9F 0xDA 0xC5 0xBA 0x01` | SPI 命令/回读字节比对 | R03-001-V938 |
| V6 | `0x9F 0x34 0x20 0x33 0xEE` | SPI 命令/回读字节比对 | R03-001-V026 |
| V7 | `0x9F 0x40 0xB5 0xC1 0xC0` | SPI 命令/回读字节比对 | R03-001-V715 |
| V8 | `0x9F 0x68 0xE5 0x04 0xAC` | SPI 命令/回读字节比对 | R03-001-V235 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=200000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=14
echo 'R03-001 spi allwinner 606999'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI 串联电阻与电平转换引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-pinout-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-pinout-001.md)
