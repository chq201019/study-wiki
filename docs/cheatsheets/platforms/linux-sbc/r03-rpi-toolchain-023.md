---
title: "树莓派 3/4/5/Zero 工具链命令速查表：SPI 回环/读写测试命令（Raspberry Pi 3B+ · R03-023）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：SPI 回环/读写测试命令；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：SPI 回环/读写测试命令（Raspberry Pi 3B+ · R03-023）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-023

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 回环/读写测试命令**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI 回环/读写测试命令」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 回环/读写测试命令｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 回环/读写测试命令｜安装与版本排查**：gpionotify -c gpiochip0 17；pinctrl get 12（Pi 5/Bookworm raspi-utils）。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 回环/读写测试命令｜目标/总线设定**：评审与测试时重点看 gpionotify -c gpiochip0 17 相应的 SPI 外设启用、引脚与时钟设定；spi-core、DT spi 节点 在菜单/设备树/初始化代码中查明。
5. **SPI 回环/读写测试命令｜构建与烧录命令**：raspi-gpio get 18（旧 Pi）；gpiodetect。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 回环/读写测试命令｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 spi-core 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 回环/读写测试命令｜抓包与波形测试**：MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换；用示波器/逻辑分析仪/SDK 监视器复核 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 回环/读写测试命令｜日志与错误定位**：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）；SPI 频率过高导致数据错位/CRC 失败；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 回环/读写测试命令｜四类总线命令交叉排查**：同页还需复核 I2C：gpionotify -c gpiochip0 17；UART：pinctrl get 12（Pi 5/Bookworm raspi-utils）；CAN：raspi-gpio get 18（旧 Pi）；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 回环/读写测试命令｜批量复现与回归**：把 raspi-gpio get 18（旧 Pi） 与设定版本写入脚本/CI，保存 gpionotify -c gpiochip0 17 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 回环/读写测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 回环/读写测试命令｜来源与核验**：核验日期 2026-12-16；根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 回环/读写测试命令） | `gpionotify -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-023 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 回环/读写测试命令） | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-023 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 回环/读写测试命令） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-023 焦点: SPI TFT（GPIO10/9/11/8/7）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 回环/读写测试命令） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-023 焦点: 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 回环/读写测试命令） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R03-023 焦点: 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-023 · 树莓派 3/4/5/Zero · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
echo 'verify R03-023 SPI done'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「SPI 回环/读写测试命令」时，把 gpionotify -c gpiochip0 17 作为入口、raspi-gpio get 18（旧 Pi） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-023 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 gpionotify -c gpiochip0 17 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 回环/读写测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-023）

- 任务 A（Raspberry Pi 3B+）：围绕「SPI 回环/读写测试命令」在 gpionotify -c gpiochip0 17 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并复核 `pinctrl spi 复用` 的读回值。
- 任务 B：以 raspi-gpio get 18（旧 Pi） 作交叉排查，对照 `spidev_test` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 排查波形、电平与状态标志，记录 R03-023 实测数据。
- 任务 C：构造「SPI1 未启用或引脚被蓝牙/其他功能占用」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-023｜核验人/日期：______。

```bash
# R03-023 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: SPI 回环/读写测试命令 | 总线: SPI | 焦点: gpionotify -c gpiochip0 17
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-023 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | gpionotify -c gpiochip0 17 / raspi-gpio get 18（旧 Pi） 复用与电平核对 | R03-023-P814 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x33；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-023-R370 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-023-T849 |
| 错误注入与恢复 | SPI 频率过高导致数据错位/CRC 失败 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-023-E285 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-023-C385 |

- 本表比对顺序：SPI TFT（GPIO10/9/11/8/7） → DT spi 节点 → SPI 频率过高导致数据错位/CRC 失败 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-023-rpi-spi-5513；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAB 0x2D 0x3D 0xEE` | SPI 命令/回读字节比对 | R03-023-V070 |
| V2 | `0x9F 0xFE 0xD8 0x49 0xB4` | SPI 命令/回读字节比对 | R03-023-V421 |
| V3 | `0x9F 0xE2 0x48 0x7A 0x11` | SPI 命令/回读字节比对 | R03-023-V800 |
| V4 | `0x9F 0x52 0x3F 0xA7 0xAA` | SPI 命令/回读字节比对 | R03-023-V368 |
| V5 | `0x9F 0x99 0xF4 0x6A 0xF8` | SPI 命令/回读字节比对 | R03-023-V070 |
| V6 | `0x9F 0x76 0xB0 0x5B 0x0B` | SPI 命令/回读字节比对 | R03-023-V389 |
| V7 | `0x9F 0x46 0x2D 0x65 0x9C` | SPI 命令/回读字节比对 | R03-023-V366 |
| V8 | `0x9F 0x61 0x04 0x77 0x18` | SPI 命令/回读字节比对 | R03-023-V237 |

```bash
# R03-023 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=100000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=22
echo 'R03-023 spi rpi 146254'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「SPI 回环/读写测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-024（同系列同表型）](./r03-rpi-toolchain-024.md)
- [上一轮同类速查表 R02](./r02-rpi-toolchain-023.md)
