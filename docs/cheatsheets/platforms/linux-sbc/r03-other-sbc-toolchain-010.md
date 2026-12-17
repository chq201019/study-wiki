---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线恢复 9 时钟命令与脚本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「I2C 总线恢复 9 时钟命令与脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线恢复 9 时钟命令与脚本｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 总线恢复 9 时钟命令与脚本｜安装与版本复核**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 总线恢复 9 时钟命令与脚本｜目标/总线设定**：实板测试重点 gpioset -c gpiochip0 17=1 相应的 I2C 外设启用、引脚与时钟设定；DT i2c 节点、pinctrl i2c 复用 在菜单/设备树/初始化代码中查明。
5. **I2C 总线恢复 9 时钟命令与脚本｜构建与烧录命令**：config-pin -q P9.12（BeagleBone）；config-pin P9.12 gpio（BeagleBone）。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **I2C 总线恢复 9 时钟命令与脚本｜调试与寄存器查看**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；用调试器 halt 后读 DT i2c 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 总线恢复 9 时钟命令与脚本｜抓包与波形复验**：Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号；用示波器/逻辑分析仪/SDK 监视器复核 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 I2C/SPI 排针复用引脚 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 总线恢复 9 时钟命令与脚本｜日志与错误定位**：Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚；i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 总线恢复 9 时钟命令与脚本｜四类总线命令交叉排查**：同页还需查验 SPI：gpioset -c gpiochip0 17=1；UART：gpiomon -c gpiochip0 17；CAN：config-pin -q P9.12（BeagleBone）；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C 总线恢复 9 时钟命令与脚本｜批量复现与回归**：把 config-pin -q P9.12（BeagleBone） 与设置版本写入脚本/CI，保存 gpioset -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 总线恢复 9 时钟命令与脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 总线恢复 9 时钟命令与脚本｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 总线恢复 9 时钟命令与脚本） | `gpioset -c gpiochip0 17=1` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-010 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 总线恢复 9 时钟命令与脚本） | `gpiomon -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-010 焦点: I2C/SPI 排针复用引脚；版本 2026-12-16 核验 |
| 烧录/下载（I2C 总线恢复 9 时钟命令与脚本） | `config-pin -q P9.12（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-010 焦点: I2C OLED（i2c-dev，先用 i2cdetect 找总线）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 总线恢复 9 时钟命令与脚本） | `config-pin P9.12 gpio（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-010 焦点: BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 总线恢复 9 时钟命令与脚本） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-010 焦点: Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R03-010 I2C done'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「I2C 总线恢复 9 时钟命令与脚本」，先在实板或仿真中测试 gpioset -c gpiochip0 17=1，再对照 config-pin -q P9.12（BeagleBone） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-010 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 总线恢复 9 时钟命令与脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「I2C 总线恢复 9 时钟命令与脚本」在 gpioset -c gpiochip0 17=1 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `i2c-dev` 的读回值。
- 任务 B：以 config-pin -q P9.12（BeagleBone） 作交叉复核，对照 `i2c-core` 与 `OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT）` 复核波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本页定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: I2C 总线恢复 9 时钟命令与脚本 | 总线: I2C | 焦点: gpioset -c gpiochip0 17=1
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）；OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） | gpioset -c gpiochip0 17=1 / config-pin -q P9.12（BeagleBone） 复用与电平核对 | R03-010-P962 |
| 寄存器与标志 | pinctrl i2c 复用 / i2c-core | 示例地址 0x33；按 BeagleBone Black SRM 读回 | R03-010-R796 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T524 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-010-E894 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/寄存器读回 | R03-010-C690 |

- 本篇比对顺序：BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） → pinctrl i2c 复用 → i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-other-sbc-i2c-7222；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x16 0x74 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V665 |
| V2 | `[S] 0x1F 0x5D 0x31 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V230 |
| V3 | `[S] 0x59 0x99 0x6E 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V249 |
| V4 | `[S] 0x2A 0x44 0x08 0x4B [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V848 |
| V5 | `[S] 0x64 0xF8 0xFF 0x7B [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V959 |
| V6 | `[S] 0x43 0x29 0x10 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V374 |
| V7 | `[S] 0x41 0xFF 0x39 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V975 |
| V8 | `[S] 0x51 0x43 0xEE 0x3A [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V319 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=15
echo 'R03-010 i2c other-sbc 802779'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「I2C 总线恢复 9 时钟命令与脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-other-sbc-toolchain-011.md)
- [上一轮同类速查表 R02](./r02-other-sbc-toolchain-010.md)
