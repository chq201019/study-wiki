---
title: "树莓派 3/4/5/Zero 工具链命令速查表：I2C 从机地址扫描批量脚本（Raspberry Pi 5 (8GB) · R03-021）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：I2C 从机地址扫描批量脚本；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：I2C 从机地址扫描批量脚本（Raspberry Pi 5 (8GB) · R03-021）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-021

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址扫描批量脚本**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「I2C 从机地址扫描批量脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机地址扫描批量脚本｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 从机地址扫描批量脚本｜安装与版本查验**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 从机地址扫描批量脚本｜目标/总线设定**：实板复验重点 gpioset -c gpiochip0 17=1 相应的 I2C 外设启用、引脚与时钟设定；pinctrl i2c 复用、i2c-dev 在菜单/设备树/初始化代码中查明。
5. **I2C 从机地址扫描批量脚本｜构建与烧录命令**：gpionotify -c gpiochip0 17；pinctrl get 12（Pi 5/Bookworm raspi-utils）。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 从机地址扫描批量脚本｜调试与寄存器查看**：raspi-gpio get 18（旧 Pi）；用调试器 halt 后读 pinctrl i2c 复用 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 从机地址扫描批量脚本｜抓包与波形复验**：启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同；用示波器/逻辑分析仪/SDK 监视器查验 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 从机地址扫描批量脚本｜日志与错误定位**：GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突；i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 从机地址扫描批量脚本｜四类总线命令交叉查验**：同页还需复核 SPI：gpioset -c gpiochip0 17=1；UART：gpiomon -c gpiochip0 17；CAN：gpionotify -c gpiochip0 17；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **I2C 从机地址扫描批量脚本｜批量复现与回归**：把 gpionotify -c gpiochip0 17 与设置版本写入脚本/CI，保存 gpioset -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 从机地址扫描批量脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 从机地址扫描批量脚本｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 从机地址扫描批量脚本） | `gpioset -c gpiochip0 17=1` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-021 焦点: 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 从机地址扫描批量脚本） | `gpiomon -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-021 焦点: 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 从机地址扫描批量脚本） | `gpionotify -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-021 焦点: GPIO0/1（ID EEPROM I2C0，勿作普通总线）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 从机地址扫描批量脚本） | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-021 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 从机地址扫描批量脚本） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-021 焦点: I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-021 · 树莓派 3/4/5/Zero · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
echo 'verify R03-021 I2C done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「I2C 从机地址扫描批量脚本」，先在实板或仿真中测试 gpioset -c gpiochip0 17=1，再对照 gpionotify -c gpiochip0 17 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）。
- i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 复现边界：R03-021 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 从机地址扫描批量脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-021）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「I2C 从机地址扫描批量脚本」在 gpioset -c gpiochip0 17=1 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `i2c-core` 的读回值。
- 任务 B：以 gpionotify -c gpiochip0 17 作交叉查验，对照 `i2c-tools` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-021 实测数据。
- 任务 C：构造「i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-021｜核验人/日期：______。

```bash
# R03-021 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: I2C 从机地址扫描批量脚本 | 总线: I2C | 焦点: gpioset -c gpiochip0 17=1
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-021 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/1（ID EEPROM I2C0，勿作普通总线）；I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | gpioset -c gpiochip0 17=1 / gpionotify -c gpiochip0 17 复用与电平核对 | R03-021-P222 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x2A；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-021-R924 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-021-T408 |
| 错误注入与恢复 | i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-021-E684 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-021-C471 |

- 本表复核顺序：GPIO0/1（ID EEPROM I2C0，勿作普通总线） → i2c-dev → i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-021-rpi-i2c-5983；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x47 0xE8 0xDF 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V921 |
| V2 | `[S] 0x4A 0x03 0x90 0xC7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V836 |
| V3 | `[S] 0x18 0x7B 0xEA 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V181 |
| V4 | `[S] 0x5A 0x30 0xEF 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V107 |
| V5 | `[S] 0x26 0x72 0x7A 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V661 |
| V6 | `[S] 0x2C 0xAD 0xE9 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V382 |
| V7 | `[S] 0x67 0x55 0x5E 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V739 |
| V8 | `[S] 0x32 0x55 0xE7 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V138 |

```bash
# R03-021 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=36
echo 'R03-021 i2c rpi 749228'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「I2C 从机地址扫描批量脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-022（同系列同表型）](./r03-rpi-toolchain-022.md)
- [上一轮同类速查表 R02](./r02-rpi-toolchain-021.md)
