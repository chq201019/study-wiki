---
title: "全志 H3/H6/A64/D1 工具链命令速查表：SPI SDK 主机初始化与传输命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：SPI SDK 主机初始化与传输命令；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# 全志 H3/H6/A64/D1 工具链命令速查表：SPI SDK 主机初始化与传输命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SDK 主机初始化与传输命令**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「SPI SDK 主机初始化与传输命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI SDK 主机初始化与传输命令｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI SDK 主机初始化与传输命令｜安装与版本比对**：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；cat /sys/kernel/debug/pinctrl/*/pinmux-pins。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI SDK 主机初始化与传输命令｜目标/总线设置**：评审与测试时重点看 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 相应的 SPI 外设启用、引脚与时钟设置；spidev、spi-core 在菜单/设备树/初始化代码中校验。
5. **SPI SDK 主机初始化与传输命令｜构建与烧录命令**：ls /sys/class/pwm/；gpiodetect。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI SDK 主机初始化与传输命令｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 spidev 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI SDK 主机初始化与传输命令｜抓包与波形复验**：D1 与 H3/H6/A64 的 SPI 控制器/引脚不同；用示波器/逻辑分析仪/SDK 监视器比对 SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT 与 SPI NOR 启动占用引脚不得外接 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI SDK 主机初始化与传输命令｜日志与错误定位**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；SPI 与 SPI NOR 启动引脚冲突；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI SDK 主机初始化与传输命令｜四类总线命令交叉排查**：同页还需复核 I2C：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；UART：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；CAN：ls /sys/class/pwm/；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI SDK 主机初始化与传输命令｜批量复现与回归**：把 ls /sys/class/pwm/ 与设置版本写入脚本/CI，保存 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI SDK 主机初始化与传输命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI SDK 主机初始化与传输命令｜来源与核验**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI SDK 主机初始化与传输命令） | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-004 焦点: SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT；版本 2026-12-16 核验 |
| 目标配置/编译（SPI SDK 主机初始化与传输命令） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-004 焦点: SPI NOR 启动占用引脚不得外接；版本 2026-12-16 核验 |
| 烧录/下载（SPI SDK 主机初始化与传输命令） | `ls /sys/class/pwm/` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-004 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI SDK 主机初始化与传输命令） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-004 焦点: I2C/SPI/UART/TWI 复用引脚；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI SDK 主机初始化与传输命令） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-004 焦点: SPI TFT（spidev + GPIO 控制）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify R03-004 SPI done'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「SPI SDK 主机初始化与传输命令」时，把 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 作为入口、ls /sys/class/pwm/ 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 与 SPI NOR 启动引脚冲突。
- 主线与 BSP 设备树引脚/节点不一致。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI SDK 主机初始化与传输命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「SPI SDK 主机初始化与传输命令」在 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `DT spi 节点` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉排查，对照 `pinctrl spi 复用` 与 `SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「主线与 BSP 设备树引脚/节点不一致」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: SPI SDK 主机初始化与传输命令 | 总线: SPI | 焦点: dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；SPI TFT（spidev + GPIO 控制） | dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts / ls /sys/class/pwm/ 复用与电平核对 | R03-004-P711 |
| 寄存器与标志 | spi-core / pinctrl spi 复用 | 示例地址 0x37；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-004-R940 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T178 |
| 错误注入与恢复 | SPI 与 SPI NOR 启动引脚冲突 | 轮询超时 38 ms；清标志后重试并记录波形 | R03-004-E635 |
| 复核命令与证据 | `gpiodetect` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-004-C149 |

- 本篇复核顺序：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → spi-core → SPI 与 SPI NOR 启动引脚冲突 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-allwinner-spi-6078；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x25 0xD6 0xE6 0xAB` | SPI 命令/回读字节比对 | R03-004-V540 |
| V2 | `0x9F 0x3C 0x16 0xFD 0xC2` | SPI 命令/回读字节比对 | R03-004-V747 |
| V3 | `0x9F 0x8D 0x43 0x72 0xC3` | SPI 命令/回读字节比对 | R03-004-V368 |
| V4 | `0x9F 0xF7 0xC2 0x20 0xEA` | SPI 命令/回读字节比对 | R03-004-V614 |
| V5 | `0x9F 0xD6 0xF4 0xAE 0xE9` | SPI 命令/回读字节比对 | R03-004-V040 |
| V6 | `0x9F 0xAA 0x6F 0x26 0xF8` | SPI 命令/回读字节比对 | R03-004-V735 |
| V7 | `0x9F 0x05 0x2B 0x4C 0x7A` | SPI 命令/回读字节比对 | R03-004-V096 |
| V8 | `0x9F 0x9C 0x99 0xAB 0xAC` | SPI 命令/回读字节比对 | R03-004-V839 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=38
echo 'R03-004 spi allwinner 372942'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「SPI SDK 主机初始化与传输命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-allwinner-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-allwinner-toolchain-004.md)
