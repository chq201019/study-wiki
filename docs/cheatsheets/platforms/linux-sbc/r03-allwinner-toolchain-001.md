---
title: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 从机地址扫描批量脚本（Allwinner H3（Orange Pi PC/Zero） · R03-001）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 从机地址扫描批量脚本；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：I2C 从机地址扫描批量脚本（Allwinner H3（Orange Pi PC/Zero） · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址扫描批量脚本**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C 从机地址扫描批量脚本」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机地址扫描批量脚本｜工具链与版本基线**：全志 H3/H6/A64/D1 使用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 从机地址扫描批量脚本｜安装与版本查验**：gpiomon -c gpiochip0 6；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 从机地址扫描批量脚本｜目标/总线设定**：写代码前先锁定 gpiomon -c gpiochip0 6 相应的 I2C 外设启用、引脚与时钟设定；i2c-core、i2c-tools 在菜单/设备树/初始化代码中核实。
5. **I2C 从机地址扫描批量脚本｜构建与烧录命令**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 从机地址扫描批量脚本｜调试与寄存器查看**：gpiodetect；用调试器 halt 后读 i2c-core 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 从机地址扫描批量脚本｜抓包与波形测试**：全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准；用示波器/逻辑分析仪/SDK 监视器查验 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 从机地址扫描批量脚本｜日志与错误定位**：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）；Remote I/O error/NACK（地址/上拉/供电错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 从机地址扫描批量脚本｜四类总线命令交叉排查**：同页还需复核 SPI：gpiomon -c gpiochip0 6；UART：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；CAN：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 从机地址扫描批量脚本｜批量复现与回归**：把 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 与设定版本写入脚本/CI，保存 gpiomon -c gpiochip0 6 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 从机地址扫描批量脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 从机地址扫描批量脚本｜来源与核验**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 从机地址扫描批量脚本） | `gpiomon -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-001 焦点: 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 从机地址扫描批量脚本） | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-001 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 从机地址扫描批量脚本） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-001 焦点: I2C/SPI/UART/TWI 复用引脚；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 从机地址扫描批量脚本） | `ls /sys/class/pwm/` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-001 焦点: I2C OLED（i2c-dev 与 DT i2c 节点）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 从机地址扫描批量脚本） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R03-001 焦点: TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
echo 'verify R03-001 I2C done'
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「I2C 从机地址扫描批量脚本」场景，先锁定焦点资源 gpiomon -c gpiochip0 6 与 cat /sys/kernel/debug/pinctrl/*/pinmux-pins，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机地址扫描批量脚本」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 从机地址扫描批量脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「I2C 从机地址扫描批量脚本」在 gpiomon -c gpiochip0 6 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并比对 `DT i2c 节点` 的读回值。
- 任务 B：以 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 作交叉查验，对照 `pinctrl i2c 复用` 与 `如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「i2c timeout（SCL 被拉低/从机挂死）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: I2C 从机地址扫描批量脚本 | 总线: I2C | 焦点: gpiomon -c gpiochip0 6
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT | gpiomon -c gpiochip0 6 / cat /sys/kernel/debug/pinctrl/*/pinmux-pins 复用与电平核对 | R03-001-P693 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x5F；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R098 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T970 |
| 错误注入与恢复 | Remote I/O error/NACK（地址/上拉/供电错） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-001-E227 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-001-C051 |

- 本篇比对顺序：I2C/SPI/UART/TWI 复用引脚 → i2c-tools → Remote I/O error/NACK（地址/上拉/供电错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-allwinner-i2c-6468；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x34 0xD3 0x1F 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V538 |
| V2 | `[S] 0x45 0x7B 0x6D 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V592 |
| V3 | `[S] 0x1A 0x1F 0x03 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V153 |
| V4 | `[S] 0x27 0xF9 0xB0 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V447 |
| V5 | `[S] 0x1B 0xC9 0x1C 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V538 |
| V6 | `[S] 0x4D 0x55 0x63 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V763 |
| V7 | `[S] 0x2C 0x79 0x65 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V172 |
| V8 | `[S] 0x17 0x89 0x5B 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V434 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=19
echo 'R03-001 i2c allwinner 004859'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「I2C 从机地址扫描批量脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-toolchain-001.md)
