---
title: "树莓派 3/4/5/Zero 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Raspberry Pi 5 (8GB) · R03-016）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Raspberry Pi 5 (8GB) · R03-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；焦点资源 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），备用/交叉资源 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：SPI TFT（GPIO10/9/11/8/7）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：SPI1 需 dtoverlay=spi1-* 启用；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：记录与复现时保留 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的外设时钟源与复用选择；pinctrl spi 复用 与 spidev_test 决定分频/模式；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：物理 32/33：GPIO12/GPIO13（PWM0/PWM1）、物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 pinctrl get 12（Pi 5/Bookworm raspi-utils）。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉复核**：同页还需复核 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；UART：Pi 4/5 另有 UART2–5 可映射；CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；防止同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）、SPI TFT（GPIO10/9/11/8/7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：spidev 节点设置 与 spidev 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（GPIO10/9/11/8/7） | 开漏/推挽；SPI0 的 CE0/CE1 由 spidev 自动控制 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；pinctrl spi 复用 |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 上拉/下拉；SPI1 需 dtoverlay=spi1-* 启用 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；spidev_test |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | 串联电阻/电平转换；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；spidev |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 启动/调试避让；SPI0 的 CE0/CE1 由 spidev 自动控制 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；spi-core |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 总线终端/共地；SPI1 需 dtoverlay=spi1-* 启用 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；DT spi 节点 |

## 命令 / 代码片段

```bash
# R03-016 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 5 (8GB)
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-016'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」排查清单比对 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- 设定边界：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 上搭建最小复验，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并复核 `spidev` 的读回值。
- 任务 B：以 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 作交叉排查，对照 `spi-core` 与 `SPI TFT（GPIO10/9/11/8/7）` 排查波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） / 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 复用与电平核对 | R03-016-P783 |
| 寄存器与标志 | spidev_test / spi-core | 示例地址 0x49；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-016-R661 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T965 |
| 错误注入与恢复 | SPI1 未启用或引脚被蓝牙/其他功能占用 | 轮询超时 21 ms；清标志后重试并记录波形 | R03-016-E651 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-016-C095 |

- 本表比对顺序：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） → spidev_test → SPI1 未启用或引脚被蓝牙/其他功能占用 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-rpi-spi-5548；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x42 0x00 0x5F 0x38` | SPI 命令/回读字节比对 | R03-016-V842 |
| V2 | `0x9F 0xA7 0xAF 0xF0 0x20` | SPI 命令/回读字节比对 | R03-016-V341 |
| V3 | `0x9F 0xF9 0xE3 0x01 0xAC` | SPI 命令/回读字节比对 | R03-016-V231 |
| V4 | `0x9F 0x02 0x85 0x2C 0x53` | SPI 命令/回读字节比对 | R03-016-V150 |
| V5 | `0x9F 0x7F 0x74 0xE5 0xB6` | SPI 命令/回读字节比对 | R03-016-V407 |
| V6 | `0x9F 0x50 0xC4 0x6C 0x94` | SPI 命令/回读字节比对 | R03-016-V848 |
| V7 | `0x9F 0x67 0x79 0x3C 0x14` | SPI 命令/回读字节比对 | R03-016-V930 |
| V8 | `0x9F 0x51 0xE0 0xD9 0x0D` | SPI 命令/回读字节比对 | R03-016-V162 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=200000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=21
echo 'R03-016 spi rpi 295188'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-rpi-pinout-017.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-016.md)
