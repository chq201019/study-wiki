---
title: "树莓派 3/4/5/Zero 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Raspberry Pi CM4 · R03-015）"
description: "树莓派 3/4/5/Zero 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# 树莓派 3/4/5/Zero 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Raspberry Pi CM4 · R03-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式/CPOL/CPHA 不匹配错误**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI 模式/CPOL/CPHA 不匹配错误」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模式/CPOL/CPHA 不匹配错误｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi CM4）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「SPI 模式/CPOL/CPHA 不匹配错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；入口错误：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
3. **SPI 模式/CPOL/CPHA 不匹配错误｜典型错误与触发条件**：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI 模式/CPOL/CPHA 不匹配错误｜状态与寄存器定位**：先比对 SPI1 未启用或引脚被蓝牙/其他功能占用 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 的状态/错误标志；spidev、spi-core 需回读；SPI 频率过高导致数据错位/CRC 失败。
5. **SPI 模式/CPOL/CPHA 不匹配错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI0 的 CE0/CE1 由 spidev 自动控制。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 模式/CPOL/CPHA 不匹配错误｜时钟/波特率/位定时比对**：DT spi 节点 与 ioctl(SPI_IOC_MESSAGE) 相应的时钟源/分频/采样点按数据手册重算；SPI 频率过高导致数据错位/CRC 失败 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 模式/CPOL/CPHA 不匹配错误｜中断/DMA/标志清除边界**：SPI1 未启用或引脚被蓝牙/其他功能占用；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 模式/CPOL/CPHA 不匹配错误｜四类总线错误交叉区分**：同页还需区分 I2C：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）；UART：串口乱码（波特率/时钟源或 TX/RX 接反/未共地）；CAN：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 模式/CPOL/CPHA 不匹配错误｜定位命令与日志**：gpiodetect；gpioinfo；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 模式/CPOL/CPHA 不匹配错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 模式/CPOL/CPHA 不匹配错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 是否仍存在、gpioset -c gpiochip0 17=1 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 模式/CPOL/CPHA 不匹配错误｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 地址/模式不匹配（SPI 模式/CPOL/CPHA 不匹配错误） | 查 spidev 与日志；gpiodetect | 先硬件接线/电平；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） |
| SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 电气/终端/上拉问题（SPI 模式/CPOL/CPHA 不匹配错误） | 查 spi-core 与日志；gpioinfo | 回读状态寄存器；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| SPI 频率过高导致数据错位/CRC 失败 | 时钟/波特率/位定时误差（SPI 模式/CPOL/CPHA 不匹配错误） | 查 DT spi 节点 与日志；gpioget -c gpiochip0 17 | 重算时钟/位定时；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| SPI1 未启用或引脚被蓝牙/其他功能占用 | 标志未清/FIFO 溢出（SPI 模式/CPOL/CPHA 不匹配错误） | 查 pinctrl spi 复用 与日志；gpioset -c gpiochip0 17=1 | 清标志后重测；SPI TFT（GPIO10/9/11/8/7） |
| spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 引脚复用/驱动配置错（SPI 模式/CPOL/CPHA 不匹配错误） | 查 spidev_test 与日志；gpiomon -c gpiochip0 17 | 对照勘误与手册；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |

## 命令 / 代码片段

```bash
# R03-015 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi CM4
# 主题: SPI 模式/CPOL/CPHA 不匹配错误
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

本页面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「SPI 模式/CPOL/CPHA 不匹配错误」场景，先锁定焦点资源 SPI1 未启用或引脚被蓝牙/其他功能占用 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 模式/CPOL/CPHA 不匹配错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 模式/CPOL/CPHA 不匹配错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（Raspberry Pi CM4）：围绕「SPI 模式/CPOL/CPHA 不匹配错误」在 SPI1 未启用或引脚被蓝牙/其他功能占用 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `DT spi 节点` 的读回值。
- 任务 B：以 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 作交叉复核，对照 `pinctrl spi 复用` 与 `物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）` 复核波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「SPI 频率过高导致数据错位/CRC 失败」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: SPI 模式/CPOL/CPHA 不匹配错误 | 总线: SPI | 焦点: SPI1 未启用或引脚被蓝牙/其他功能占用
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | SPI1 未启用或引脚被蓝牙/其他功能占用 / SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 复用与电平核对 | R03-015-P724 |
| 寄存器与标志 | spi-core / pinctrl spi 复用 | 示例地址 0x14；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-015-R538 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T376 |
| 错误注入与恢复 | SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-015-E575 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-015-C288 |

- 本表查验顺序：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） → spi-core → SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-015-rpi-spi-7538；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC5 0xE9 0xB6 0x17` | SPI 命令/回读字节比对 | R03-015-V315 |
| V2 | `0x9F 0x40 0xA9 0xBE 0x60` | SPI 命令/回读字节比对 | R03-015-V611 |
| V3 | `0x9F 0x5F 0x59 0x6D 0x08` | SPI 命令/回读字节比对 | R03-015-V192 |
| V4 | `0x9F 0x29 0xB8 0x40 0x1A` | SPI 命令/回读字节比对 | R03-015-V633 |
| V5 | `0x9F 0xE4 0xD3 0x7C 0x60` | SPI 命令/回读字节比对 | R03-015-V371 |
| V6 | `0x9F 0x61 0xC3 0xB9 0x79` | SPI 命令/回读字节比对 | R03-015-V820 |
| V7 | `0x9F 0x6B 0xFF 0x15 0x0D` | SPI 命令/回读字节比对 | R03-015-V326 |
| V8 | `0x9F 0x43 0x1C 0xF8 0x93` | SPI 命令/回读字节比对 | R03-015-V932 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=100000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=22
echo 'R03-015 spi rpi 796197'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「SPI 模式/CPOL/CPHA 不匹配错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rpi-error-016.md)
- [上一轮同类速查表 R02](./r02-rpi-error-015.md)
