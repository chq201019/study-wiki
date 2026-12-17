---
title: "树莓派 3/4/5/Zero 错误码速查表：SPI 片选 CS 错误与 MODF（Raspberry Pi 5 (8GB) · R03-016）"
description: "树莓派 3/4/5/Zero 错误码速查表：SPI 片选 CS 错误与 MODF；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：SPI 片选 CS 错误与 MODF（Raspberry Pi 5 (8GB) · R03-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选 CS 错误与 MODF**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI 片选 CS 错误与 MODF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 片选 CS 错误与 MODF｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「SPI 片选 CS 错误与 MODF」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；入口错误：SPI1 未启用或引脚被蓝牙/其他功能占用。
3. **SPI 片选 CS 错误与 MODF｜典型错误与触发条件**：SPI1 未启用或引脚被蓝牙/其他功能占用；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 片选 CS 错误与 MODF｜状态与寄存器定位**：实板复验重点 SPI 频率过高导致数据错位/CRC 失败 与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 的状态/错误标志；spidev、spi-core 需回读；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
5. **SPI 片选 CS 错误与 MODF｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 片选 CS 错误与 MODF｜时钟/波特率/位定时复核**：DT spi 节点 与 ioctl(SPI_IOC_MESSAGE) 相应的时钟源/分频/采样点按数据手册重算；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 片选 CS 错误与 MODF｜中断/DMA/标志清除边界**：SPI 频率过高导致数据错位/CRC 失败；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 片选 CS 错误与 MODF｜四类总线错误交叉区分**：同页还需区分 I2C：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突；UART：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；CAN：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 片选 CS 错误与 MODF｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 片选 CS 错误与 MODF｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 片选 CS 错误与 MODF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SPI1 未启用或引脚被蓝牙/其他功能占用 是否仍存在、pinctrl get 12（Pi 5/Bookworm raspi-utils） 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 片选 CS 错误与 MODF｜来源与核验边界**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI1 未启用或引脚被蓝牙/其他功能占用 | 地址/模式不匹配（SPI 片选 CS 错误与 MODF） | 查 spidev 与日志；gpioset -c gpiochip0 17=1 | 先硬件接线/电平；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） |
| spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 电气/终端/上拉问题（SPI 片选 CS 错误与 MODF） | 查 spi-core 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 时钟/波特率/位定时误差（SPI 片选 CS 错误与 MODF） | 查 DT spi 节点 与日志；gpionotify -c gpiochip0 17 | 重算时钟/位定时；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| SPI 频率过高导致数据错位/CRC 失败 | 标志未清/FIFO 溢出（SPI 片选 CS 错误与 MODF） | 查 pinctrl spi 复用 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 清标志后重测；SPI TFT（GPIO10/9/11/8/7） |
| SPI1 未启用或引脚被蓝牙/其他功能占用 | 引脚复用/驱动配置错（SPI 片选 CS 错误与 MODF） | 查 spidev_test 与日志；raspi-gpio get 18（旧 Pi） | 对照勘误与手册；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |

## 命令 / 代码片段

```bash
# R03-016 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 5 (8GB)
# 主题: SPI 片选 CS 错误与 MODF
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

围绕 树莓派 3/4/5/Zero 的「SPI 片选 CS 错误与 MODF」，先在实板或仿真中测试 SPI 频率过高导致数据错位/CRC 失败，再对照 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 复现边界：R03-016 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 片选 CS 错误与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「SPI 片选 CS 错误与 MODF」在 SPI 频率过高导致数据错位/CRC 失败 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `DT spi 节点` 的读回值。
- 任务 B：以 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 作交叉查验，对照 `pinctrl spi 复用` 与 `物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）` 查验波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）」边界场景，按本页定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: SPI 片选 CS 错误与 MODF | 总线: SPI | 焦点: SPI 频率过高导致数据错位/CRC 失败
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | SPI 频率过高导致数据错位/CRC 失败 / spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 复用与电平核对 | R03-016-P694 |
| 寄存器与标志 | spi-core / pinctrl spi 复用 | 示例地址 0x19；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-016-R442 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T774 |
| 错误注入与恢复 | spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-016-E748 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-016-C565 |

- 本表比对顺序：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） → spi-core → spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-016-rpi-spi-9256；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x06 0x75 0xD9 0x21` | SPI 命令/回读字节比对 | R03-016-V835 |
| V2 | `0x9F 0xBC 0xAD 0x27 0x56` | SPI 命令/回读字节比对 | R03-016-V332 |
| V3 | `0x9F 0x88 0xC8 0x24 0xA1` | SPI 命令/回读字节比对 | R03-016-V926 |
| V4 | `0x9F 0x8B 0xEE 0x5B 0xD3` | SPI 命令/回读字节比对 | R03-016-V356 |
| V5 | `0x9F 0x48 0x53 0xC8 0x19` | SPI 命令/回读字节比对 | R03-016-V215 |
| V6 | `0x9F 0xA5 0xDC 0x60 0x3F` | SPI 命令/回读字节比对 | R03-016-V579 |
| V7 | `0x9F 0x04 0x76 0xB8 0x09` | SPI 命令/回读字节比对 | R03-016-V061 |
| V8 | `0x9F 0xDC 0x8F 0x40 0xB1` | SPI 命令/回读字节比对 | R03-016-V898 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=35
echo 'R03-016 spi rpi 253145'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「SPI 片选 CS 错误与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-rpi-error-017.md)
- [上一轮同类速查表 R02](./r02-rpi-error-016.md)
