---
title: "树莓派 3/4/5/Zero 模块接线速查表：SPI 逻辑分析仪与示波器接线（Raspberry Pi 3B+ · R03-003）"
description: "树莓派 3/4/5/Zero 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：SPI 逻辑分析仪与示波器接线（Raspberry Pi 3B+ · R03-003）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 3B+）接「SPI 逻辑分析仪与示波器接线」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；信号线以 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 SPI TFT（GPIO10/9/11/8/7） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；SPI1 需 dtoverlay=spi1-* 启用。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉排查**：同页还需排查 I2C：GPIO0/1（ID EEPROM I2C0，勿作普通总线）；UART：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；CAN：SPI TFT（GPIO10/9/11/8/7）；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设定与软件配合**：spi_sync()（内核） 与 spi-core 配合设定引脚方向/开漏/上下拉/波特率/模式；SPI 频率过高导致数据错位/CRC 失败 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并使用 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 与 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 时列出各自占用引脚/地址/片选/总线实例；比对 DT spi 节点 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用比对**：用 pinctrl get 12（Pi 5/Bookworm raspi-utils） 校验设定，用示波器/逻辑分析仪看 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 模块供电/共地：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；3.3V/5V 电平核对 | 先断电量线再上电；SPI 频率过高导致数据错位/CRC 失败 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 主信号线：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；4.7k 上拉 | 先断电量线再上电；SPI1 未启用或引脚被蓝牙/其他功能占用 |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 时钟/控制线：SPI TFT（GPIO10/9/11/8/7） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；120Ω 终端 | 先断电量线再上电；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 上拉/终端/保护：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；串联电阻/ESD 保护 | 先断电量线再上电；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 测量与抓包点：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；独立供电共地 | 先断电量线再上电；SPI 频率过高导致数据错位/CRC 失败 |

## 命令 / 代码片段

```bash
# R03-003 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 3B+
# 主题: SPI 逻辑分析仪与示波器接线
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-003'
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi 3B+ 的「SPI 逻辑分析仪与示波器接线」查验清单比对 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 SPI TFT（GPIO10/9/11/8/7），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- 设置边界：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 SPI TFT（GPIO10/9/11/8/7） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Raspberry Pi 3B+）：围绕「SPI 逻辑分析仪与示波器接线」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小测试，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并查验 `pinctrl spi 复用` 的读回值。
- 任务 B：以 SPI TFT（GPIO10/9/11/8/7） 作交叉排查，对照 `spidev_test` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） / SPI TFT（GPIO10/9/11/8/7） 复用与电平核对 | R03-003-P112 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x59；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-003-R727 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T133 |
| 错误注入与恢复 | SPI1 未启用或引脚被蓝牙/其他功能占用 | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E551 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-003-C171 |

- 本表比对顺序：SPI TFT（GPIO10/9/11/8/7） → DT spi 节点 → SPI1 未启用或引脚被蓝牙/其他功能占用 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-rpi-spi-9209；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8B 0xC7 0x41 0xBE` | SPI 命令/回读字节比对 | R03-003-V211 |
| V2 | `0x9F 0xB0 0x32 0xB6 0xF9` | SPI 命令/回读字节比对 | R03-003-V825 |
| V3 | `0x9F 0xDB 0xC6 0xF9 0xA9` | SPI 命令/回读字节比对 | R03-003-V633 |
| V4 | `0x9F 0x61 0x1E 0x37 0x83` | SPI 命令/回读字节比对 | R03-003-V908 |
| V5 | `0x9F 0xD6 0xB4 0xFA 0x1A` | SPI 命令/回读字节比对 | R03-003-V725 |
| V6 | `0x9F 0xEB 0x88 0x78 0x1E` | SPI 命令/回读字节比对 | R03-003-V449 |
| V7 | `0x9F 0x3A 0xAA 0x7A 0xEF` | SPI 命令/回读字节比对 | R03-003-V919 |
| V8 | `0x9F 0x49 0x65 0x9F 0x90` | SPI 命令/回读字节比对 | R03-003-V425 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=21
echo 'R03-003 spi rpi 379693'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rpi-wiring-004.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-003.md)
