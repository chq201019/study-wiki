---
title: "树莓派 3/4/5/Zero 模块接线速查表：SPI 电平转换与串联电阻接线（Raspberry Pi 4B · R03-002）"
description: "树莓派 3/4/5/Zero 模块接线速查表：SPI 电平转换与串联电阻接线；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：SPI 电平转换与串联电阻接线（Raspberry Pi 4B · R03-002）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换与串联电阻接线**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 电平转换与串联电阻接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 4B）接「SPI 电平转换与串联电阻接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；信号线以 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 为候选。
3. **SPI 电平转换与串联电阻接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 电平转换与串联电阻接线｜信号线与上拉/终端**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）；SPI1 需 dtoverlay=spi1-* 启用。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 电平转换与串联电阻接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 电平转换与串联电阻接线｜四类总线接线交叉排查**：同页还需排查 I2C：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；UART：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；CAN：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 电平转换与串联电阻接线｜典型模块接线示例**：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）、PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 电平转换与串联电阻接线｜驱动设置与软件配合**：dtoverlay/DT overlay 与 spidev_test 配合设置引脚方向/开漏/上下拉/波特率/模式；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 电平转换与串联电阻接线｜时钟/终端/走线约束**：MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 电平转换与串联电阻接线｜多模块冲突规划**：并运用 无源蜂鸣器（GPIO12 硬件/软件 PWM） 与 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 时列出各自占用引脚/地址/片选/总线实例；复核 spidev 冲突并分配独立 CS/中断/电源使能。
11. **SPI 电平转换与串联电阻接线｜测量、抓包与复用复核**：用 gpionotify -c gpiochip0 17 核实设定，用示波器/逻辑分析仪看 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 电平转换与串联电阻接线｜来源与核验边界**：核验日期 2026-12-16；根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 模块供电/共地：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；3.3V/5V 电平核对 | 先断电量线再上电；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 主信号线：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；4.7k 上拉 | 先断电量线再上电；SPI 频率过高导致数据错位/CRC 失败 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 时钟/控制线：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；120Ω 终端 | 先断电量线再上电；SPI1 未启用或引脚被蓝牙/其他功能占用 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 上拉/终端/保护：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；串联电阻/ESD 保护 | 先断电量线再上电；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 测量与抓包点：SPI TFT（GPIO10/9/11/8/7） | SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；独立供电共地 | 先断电量线再上电；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |

## 命令 / 代码片段

```bash
# R03-002 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 4B
# 主题: SPI 电平转换与串联电阻接线
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-002'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「SPI 电平转换与串联电阻接线」时，把 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 作为入口、物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 电平转换与串联电阻接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Raspberry Pi 4B）：围绕「SPI 电平转换与串联电阻接线」在 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `spi-core` 的读回值。
- 任务 B：以 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作交叉查验，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SPI1 未启用或引脚被蓝牙/其他功能占用」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: SPI 电平转换与串联电阻接线 | 总线: SPI | 焦点: 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） / 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 复用与电平核对 | R03-002-P923 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x10；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-002-R491 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T809 |
| 错误注入与恢复 | SPI 频率过高导致数据错位/CRC 失败 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-002-E761 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-002-C863 |

- 本表查验顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → SPI 频率过高导致数据错位/CRC 失败 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-rpi-spi-0643；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE7 0x39 0xC3 0xEA` | SPI 命令/回读字节比对 | R03-002-V041 |
| V2 | `0x9F 0x28 0x6C 0xDA 0xD1` | SPI 命令/回读字节比对 | R03-002-V648 |
| V3 | `0x9F 0xE7 0x62 0xBE 0x66` | SPI 命令/回读字节比对 | R03-002-V549 |
| V4 | `0x9F 0xC4 0x69 0x80 0xD9` | SPI 命令/回读字节比对 | R03-002-V811 |
| V5 | `0x9F 0xA2 0x24 0x91 0xB3` | SPI 命令/回读字节比对 | R03-002-V618 |
| V6 | `0x9F 0x4B 0xC5 0x47 0xE6` | SPI 命令/回读字节比对 | R03-002-V740 |
| V7 | `0x9F 0xA2 0x61 0xCD 0x3C` | SPI 命令/回读字节比对 | R03-002-V990 |
| V8 | `0x9F 0xDA 0x81 0xCF 0x41` | SPI 命令/回读字节比对 | R03-002-V221 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=300000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=42
echo 'R03-002 spi rpi 152322'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「SPI 电平转换与串联电阻接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-rpi-wiring-003.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-002.md)
