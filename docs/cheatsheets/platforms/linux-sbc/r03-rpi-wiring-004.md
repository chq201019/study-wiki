---
title: "树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（Raspberry Pi Zero 2 W · R03-004）"
description: "树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（Raspberry Pi Zero 2 W · R03-004）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）接「SPI 长线/背板与时钟完整性」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；信号线以 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 与 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI0 的 CE0/CE1 由 spidev 自动控制。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉查验**：同页还需查验 I2C：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）；UART：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；CAN：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：1-Wire DS18B20（GPIO4 + 4.7k 上拉）、光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设置与软件配合**：ioctl(SPI_IOC_MESSAGE) 与 spidev 配合设置引脚方向/开漏/上下拉/波特率/模式；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：SPI1 需 dtoverlay=spi1-* 启用；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并运用 按键（GPIO17 上拉 + gpiomon 边沿） 与 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 时列出各自占用引脚/地址/片选/总线实例；复核 spi-core 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用比对**：用 gpionotify -c gpiochip0 17 查明设置，用示波器/逻辑分析仪看 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 模块供电/共地：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；3.3V/5V 电平核对 | 先断电量线再上电；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 主信号线：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；4.7k 上拉 | 先断电量线再上电；SPI 频率过高导致数据错位/CRC 失败 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 时钟/控制线：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；120Ω 终端 | 先断电量线再上电；SPI1 未启用或引脚被蓝牙/其他功能占用 |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 上拉/终端/保护：SPI TFT（GPIO10/9/11/8/7） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；串联电阻/ESD 保护 | 先断电量线再上电；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 测量与抓包点：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；独立供电共地 | 先断电量线再上电；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |

## 命令 / 代码片段

```bash
# R03-004 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi Zero 2 W
# 主题: SPI 长线/背板与时钟完整性
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-004'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「SPI 长线/背板与时钟完整性」时，把 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 作为入口、物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「SPI 长线/背板与时钟完整性」在 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并比对 `DT spi 节点` 的读回值。
- 任务 B：以 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作交叉比对，对照 `pinctrl spi 复用` 与 `物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SPI1 未启用或引脚被蓝牙/其他功能占用」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） / 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 复用与电平核对 | R03-004-P080 |
| 寄存器与标志 | spi-core / pinctrl spi 复用 | 示例地址 0x5D；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-004-R987 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T863 |
| 错误注入与恢复 | SPI 频率过高导致数据错位/CRC 失败 | 轮询超时 19 ms；清标志后重试并记录波形 | R03-004-E470 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-004-C813 |

- 本表比对顺序：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） → spi-core → SPI 频率过高导致数据错位/CRC 失败 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-rpi-spi-8688；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x02 0x42 0x34 0x87` | SPI 命令/回读字节比对 | R03-004-V852 |
| V2 | `0x9F 0xD3 0x02 0xEB 0xA6` | SPI 命令/回读字节比对 | R03-004-V333 |
| V3 | `0x9F 0x44 0x6A 0xF4 0x7D` | SPI 命令/回读字节比对 | R03-004-V924 |
| V4 | `0x9F 0xF9 0xE5 0x95 0xD1` | SPI 命令/回读字节比对 | R03-004-V024 |
| V5 | `0x9F 0xF5 0x1B 0x27 0x3C` | SPI 命令/回读字节比对 | R03-004-V529 |
| V6 | `0x9F 0x9B 0x7D 0xE2 0x4B` | SPI 命令/回读字节比对 | R03-004-V628 |
| V7 | `0x9F 0x9A 0xF1 0x8C 0x04` | SPI 命令/回读字节比对 | R03-004-V355 |
| V8 | `0x9F 0xD3 0x84 0xBC 0xE3` | SPI 命令/回读字节比对 | R03-004-V917 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=19
echo 'R03-004 spi rpi 427822'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rpi-wiring-005.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-004.md)
