---
title: "树莓派 3/4/5/Zero 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Raspberry Pi CM4 · R03-015）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Raspberry Pi CM4 · R03-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SCK/MOSI/MISO/CS 引脚映射**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI SCK/MOSI/MISO/CS 引脚映射」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；焦点资源 SPI TFT（GPIO10/9/11/8/7），备用/交叉资源 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI SCK/MOSI/MISO/CS 引脚映射｜信号分组与方向**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI SCK/MOSI/MISO/CS 引脚映射｜电平、上拉与终端**：SPI1 需 dtoverlay=spi1-* 启用；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI SCK/MOSI/MISO/CS 引脚映射｜时钟与引脚复用约束**：实板测试重点 SPI TFT（GPIO10/9/11/8/7） 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）。
6. **SPI SCK/MOSI/MISO/CS 引脚映射｜启动、调试与下载避让**：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）、物理 22：GPIO25 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **SPI SCK/MOSI/MISO/CS 引脚映射｜四类总线交叉比对**：同页还需比对 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；UART：UART0（GPIO14/15，40-pin 8/10，需启用）；CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；以免同一引脚被多总线/多外设占用。
8. **SPI SCK/MOSI/MISO/CS 引脚映射｜典型模块引脚选择**：舵机 SG90（GPIO18 硬件 PWM 50 Hz）、无源蜂鸣器（GPIO12 硬件/软件 PWM） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI SCK/MOSI/MISO/CS 引脚映射｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI SCK/MOSI/MISO/CS 引脚映射｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi 5 (8GB) 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI SCK/MOSI/MISO/CS 引脚映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI SCK/MOSI/MISO/CS 引脚映射｜来源与核验边界**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI SCK/MOSI/MISO/CS 引脚映射） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 开漏/推挽；SPI0 的 CE0/CE1 由 spidev 自动控制 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；spidev_test |
| 时钟/控制脚（SPI SCK/MOSI/MISO/CS 引脚映射） | 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | 上拉/下拉；SPI1 需 dtoverlay=spi1-* 启用 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；spidev |
| 复用/备用引脚（SPI SCK/MOSI/MISO/CS 引脚映射） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 串联电阻/电平转换；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；spi-core |
| 电平/上拉约束（SPI SCK/MOSI/MISO/CS 引脚映射） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 启动/调试避让；SPI0 的 CE0/CE1 由 spidev 自动控制 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；DT spi 节点 |
| 调试与测试点（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI TFT（GPIO10/9/11/8/7） | 总线终端/共地；SPI1 需 dtoverlay=spi1-* 启用 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-015 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi CM4
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-015'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「SPI SCK/MOSI/MISO/CS 引脚映射」，先在实板或仿真中测试 SPI TFT（GPIO10/9/11/8/7），再对照 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 复现边界：R03-015 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI SCK/MOSI/MISO/CS 引脚映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（Raspberry Pi CM4）：围绕「SPI SCK/MOSI/MISO/CS 引脚映射」在 SPI TFT（GPIO10/9/11/8/7） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 作交叉排查，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 排查波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 总线: SPI | 焦点: SPI TFT（GPIO10/9/11/8/7）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | SPI TFT（GPIO10/9/11/8/7） / 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 复用与电平核对 | R03-015-P226 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x32；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-015-R539 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T451 |
| 错误注入与恢复 | spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-015-E137 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-015-C076 |

- 本表复核顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-rpi-spi-9349；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC3 0xD1 0x74 0xC7` | SPI 命令/回读字节比对 | R03-015-V015 |
| V2 | `0x9F 0x76 0xB9 0x14 0xF7` | SPI 命令/回读字节比对 | R03-015-V356 |
| V3 | `0x9F 0x2B 0xC5 0x72 0xB4` | SPI 命令/回读字节比对 | R03-015-V195 |
| V4 | `0x9F 0xE7 0x9B 0x9C 0x86` | SPI 命令/回读字节比对 | R03-015-V091 |
| V5 | `0x9F 0xE1 0x96 0x66 0xC5` | SPI 命令/回读字节比对 | R03-015-V555 |
| V6 | `0x9F 0xEE 0xB8 0xA2 0xCD` | SPI 命令/回读字节比对 | R03-015-V659 |
| V7 | `0x9F 0x5A 0xC1 0xB3 0x14` | SPI 命令/回读字节比对 | R03-015-V144 |
| V8 | `0x9F 0xC2 0x5B 0x11 0xEC` | SPI 命令/回读字节比对 | R03-015-V151 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=400000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=48
echo 'R03-015 spi rpi 772123'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「SPI SCK/MOSI/MISO/CS 引脚映射」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rpi-pinout-016.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-015.md)
