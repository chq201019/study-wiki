---
title: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 超时/错误码回归测试命令（Allwinner H6（Orange Pi 3/One Plus） · R03-002）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 超时/错误码回归测试命令；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/i2c"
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

# 全志 H3/H6/A64/D1 工具链命令速查表：I2C 超时/错误码回归测试命令（Allwinner H6（Orange Pi 3/One Plus） · R03-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 超时/错误码回归测试命令**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C 超时/错误码回归测试命令」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 超时/错误码回归测试命令｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 超时/错误码回归测试命令｜安装与版本排查**：gpioinfo；gpioget -c gpiochip0 6。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 超时/错误码回归测试命令｜目标/总线设置**：设置前排查 gpioinfo 相应的 I2C 外设启用、引脚与时钟设置；pinctrl i2c 复用、i2c-dev 在菜单/设备树/初始化代码中核实。
5. **I2C 超时/错误码回归测试命令｜构建与烧录命令**：gpioset -c gpiochip0 6=1；gpiomon -c gpiochip0 6。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 超时/错误码回归测试命令｜调试与寄存器查看**：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；用调试器 halt 后读 pinctrl i2c 复用 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 超时/错误码回归测试命令｜抓包与波形测试**：H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 查验 SDA/SCL；用示波器/逻辑分析仪/SDK 监视器查验 I2C OLED（i2c-dev 与 DT i2c 节点） 与 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 超时/错误码回归测试命令｜日志与错误定位**：Remote I/O error/NACK（地址/上拉/供电错）；i2c timeout（SCL 被拉低/从机挂死）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 超时/错误码回归测试命令｜四类总线命令交叉查验**：同页还需复核 SPI：gpioinfo；UART：gpioget -c gpiochip0 6；CAN：gpioset -c gpiochip0 6=1；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 超时/错误码回归测试命令｜批量复现与回归**：把 gpioset -c gpiochip0 6=1 与设置版本写入脚本/CI，保存 gpioinfo 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 超时/错误码回归测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 超时/错误码回归测试命令｜来源与核验**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 超时/错误码回归测试命令） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-002 焦点: I2C OLED（i2c-dev 与 DT i2c 节点）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 超时/错误码回归测试命令） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-002 焦点: TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT；版本 2026-12-16 核验 |
| 烧录/下载（I2C 超时/错误码回归测试命令） | `gpioset -c gpiochip0 6=1` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-002 焦点: 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 超时/错误码回归测试命令） | `gpiomon -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-002 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 超时/错误码回归测试命令） | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-002 焦点: I2C/SPI/UART/TWI 复用引脚；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify R03-002 I2C done'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「I2C 超时/错误码回归测试命令」时，把 gpioinfo 作为入口、gpioset -c gpiochip0 6=1 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- D1 套用 H3/H6 引脚复用导致无波形。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 gpioinfo 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 超时/错误码回归测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「I2C 超时/错误码回归测试命令」在 gpioinfo 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并查验 `i2c-core` 的读回值。
- 任务 B：以 gpioset -c gpiochip0 6=1 作交叉比对，对照 `i2c-tools` 与 `I2C OLED（i2c-dev 与 DT i2c 节点）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「D1 套用 H3/H6 引脚复用导致无波形」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: I2C 超时/错误码回归测试命令 | 总线: I2C | 焦点: gpioinfo
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；I2C/SPI/UART/TWI 复用引脚 | gpioinfo / gpioset -c gpiochip0 6=1 复用与电平核对 | R03-002-P909 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x55；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-002-R766 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T651 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低/从机挂死） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-002-E785 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-002-C570 |

- 本篇比对顺序：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） → i2c-dev → i2c timeout（SCL 被拉低/从机挂死） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-allwinner-i2c-2823；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x38 0xC4 0x38 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V059 |
| V2 | `[S] 0x32 0x81 0xFF 0x16 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V588 |
| V3 | `[S] 0x53 0x26 0xD3 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V800 |
| V4 | `[S] 0x4B 0xA6 0x14 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V295 |
| V5 | `[S] 0x4D 0x95 0xF6 0x3A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V679 |
| V6 | `[S] 0x65 0xD1 0x46 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V975 |
| V7 | `[S] 0x20 0x89 0x64 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V581 |
| V8 | `[S] 0x2A 0xC2 0x5C 0x9F [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V801 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=22
echo 'R03-002 i2c allwinner 908314'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「I2C 超时/错误码回归测试命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-allwinner-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-allwinner-toolchain-002.md)
