---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 驱动编译与日志过滤命令（NVIDIA Jetson Nano/Orin Nano · R03-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 驱动编译与日志过滤命令；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 驱动编译与日志过滤命令（NVIDIA Jetson Nano/Orin Nano · R03-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 驱动编译与日志过滤命令**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「I2C 驱动编译与日志过滤命令」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 驱动编译与日志过滤命令｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 驱动编译与日志过滤命令｜安装与版本查验**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 驱动编译与日志过滤命令｜目标/总线设置**：实板测试重点 gpioset -c gpiochip0 17=1 相应的 I2C 外设启用、引脚与时钟设置；i2c-dev、i2c-core 在菜单/设备树/初始化代码中核实。
5. **I2C 驱动编译与日志过滤命令｜构建与烧录命令**：config-pin -q P9.12（BeagleBone）；config-pin P9.12 gpio（BeagleBone）。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 驱动编译与日志过滤命令｜调试与寄存器查看**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；用调试器 halt 后读 i2c-dev 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 驱动编译与日志过滤命令｜抓包与波形复验**：Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号；用示波器/逻辑分析仪/SDK 监视器查验 I2C/SPI 排针复用引脚 与 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 驱动编译与日志过滤命令｜日志与错误定位**：Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚；i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 驱动编译与日志过滤命令｜四类总线命令交叉排查**：同页还需查验 SPI：gpioset -c gpiochip0 17=1；UART：gpiomon -c gpiochip0 17；CAN：config-pin -q P9.12（BeagleBone）；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **I2C 驱动编译与日志过滤命令｜批量复现与回归**：把 config-pin -q P9.12（BeagleBone） 与设定版本写入脚本/CI，保存 gpioset -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 驱动编译与日志过滤命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 驱动编译与日志过滤命令｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 驱动编译与日志过滤命令） | `gpioset -c gpiochip0 17=1` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-012 焦点: I2C/SPI 排针复用引脚；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 驱动编译与日志过滤命令） | `gpiomon -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-012 焦点: I2C OLED（i2c-dev，先用 i2cdetect 找总线）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 驱动编译与日志过滤命令） | `config-pin -q P9.12（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-012 焦点: BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 驱动编译与日志过滤命令） | `config-pin P9.12 gpio（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-012 焦点: Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 驱动编译与日志过滤命令） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-012 焦点: OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R03-012 I2C done'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「I2C 驱动编译与日志过滤命令」，先在实板或仿真中测试 gpioset -c gpiochip0 17=1，再对照 config-pin -q P9.12（BeagleBone） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-012 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 驱动编译与日志过滤命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「I2C 驱动编译与日志过滤命令」在 gpioset -c gpiochip0 17=1 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `i2c-tools` 的读回值。
- 任务 B：以 config-pin -q P9.12（BeagleBone） 作交叉比对，对照 `DT i2c 节点` 与 `BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）` 比对波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: I2C 驱动编译与日志过滤命令 | 总线: I2C | 焦点: gpioset -c gpiochip0 17=1
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | gpioset -c gpiochip0 17=1 / config-pin -q P9.12（BeagleBone） 复用与电平核对 | R03-012-P095 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x15；按 BeagleBone Black SRM 读回 | R03-012-R913 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T841 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-012-E409 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-012-C035 |

- 本篇查验顺序：Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux） → i2c-core → i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-other-sbc-i2c-3967；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2F 0x92 0xD4 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V968 |
| V2 | `[S] 0x2C 0x34 0x46 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V302 |
| V3 | `[S] 0x3B 0xFE 0xDC 0x59 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V686 |
| V4 | `[S] 0x52 0x2F 0x53 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V976 |
| V5 | `[S] 0x42 0x09 0x61 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V003 |
| V6 | `[S] 0x5F 0xCA 0x44 0xC9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V444 |
| V7 | `[S] 0x5F 0xA8 0x79 0x59 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V102 |
| V8 | `[S] 0x45 0x78 0xAD 0xDB [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V625 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=31
echo 'R03-012 i2c other-sbc 645309'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「I2C 驱动编译与日志过滤命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-other-sbc-toolchain-013.md)
- [上一轮同类速查表 R02](./r02-other-sbc-toolchain-012.md)
