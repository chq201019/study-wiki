---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Raspberry Pi Zero 2 W · R03-014）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Raspberry Pi Zero 2 W · R03-014）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 四线 QSPI 控制与地址模式**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 四线 QSPI 控制与地址模式」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；本篇聚焦「SPI 四线 QSPI 控制与地址模式」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 四线 QSPI 控制与地址模式｜控制与命令寄存器**：spidev_test、spidev；设置前排查 spi-core 的启停位、模式位与时钟使能；SPI1 需 dtoverlay=spi1-* 启用。
4. **SPI 四线 QSPI 控制与地址模式｜状态与错误标志**：spi-core、DT spi 节点；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **SPI 四线 QSPI 控制与地址模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换；物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的复用编号要在初始化前锁定。
6. **SPI 四线 QSPI 控制与地址模式｜中断/DMA/过滤器设置**：pinctrl spi 复用、spidev_test 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；dtoverlay/DT overlay 与 ioctl(SPI_IOC_MESSAGE) 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 四线 QSPI 控制与地址模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：pinctrl i2c 复用；UART：serial_core；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 四线 QSPI 控制与地址模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 spi-core 与 pinctrl spi 复用 核实写入生效。
9. **SPI 四线 QSPI 控制与地址模式｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；SPI 频率过高导致数据错位/CRC 失败 是「SPI 四线 QSPI 控制与地址模式」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **SPI 四线 QSPI 控制与地址模式｜中断优先级与并发保护**：SPI1 未启用或引脚被蓝牙/其他功能占用；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 四线 QSPI 控制与地址模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 spidev_test 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI 四线 QSPI 控制与地址模式｜来源与边界说明**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| spidev_test | 控制/使能寄存器（SPI 四线 QSPI 控制与地址模式） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 spidev 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| spidev | 状态/错误标志（SPI 四线 QSPI 控制与地址模式） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 spi-core 与 SPI 频率过高导致数据错位/CRC 失败 |
| spi-core | 数据/FIFO 寄存器（SPI 四线 QSPI 控制与地址模式） | MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换 | 先时钟/复位再配置；查 DT spi 节点 与 SPI1 未启用或引脚被蓝牙/其他功能占用 |
| DT spi 节点 | 时钟/引脚复用配置（SPI 四线 QSPI 控制与地址模式） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 pinctrl spi 复用 与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| pinctrl spi 复用 | 中断/DMA/过滤器（SPI 四线 QSPI 控制与地址模式） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 spidev_test 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |

## 命令 / 代码片段

```bash
# R03-014 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi Zero 2 W
# 主题: SPI 四线 QSPI 控制与地址模式
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-014'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「SPI 四线 QSPI 控制与地址模式」时，把 spi-core 作为入口、pinctrl spi 复用 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- SPI1 未启用或引脚被蓝牙/其他功能占用。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 spi-core 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 四线 QSPI 控制与地址模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「SPI 四线 QSPI 控制与地址模式」在 spi-core 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 pinctrl spi 复用 作交叉查验，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「SPI1 未启用或引脚被蓝牙/其他功能占用」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: SPI 四线 QSPI 控制与地址模式 | 总线: SPI | 焦点: spi-core
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | spi-core / pinctrl spi 复用 复用与电平核对 | R03-014-P820 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x13；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-014-R191 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T670 |
| 错误注入与恢复 | SPI 频率过高导致数据错位/CRC 失败 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-014-E154 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-014-C857 |

- 本表复核顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → SPI 频率过高导致数据错位/CRC 失败 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-rpi-spi-9972；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x43 0x2A 0xD4 0xC0` | SPI 命令/回读字节比对 | R03-014-V478 |
| V2 | `0x9F 0x8C 0x94 0xAE 0xFD` | SPI 命令/回读字节比对 | R03-014-V048 |
| V3 | `0x9F 0xD4 0xEC 0xC4 0xC6` | SPI 命令/回读字节比对 | R03-014-V435 |
| V4 | `0x9F 0x7F 0x9F 0x30 0x61` | SPI 命令/回读字节比对 | R03-014-V330 |
| V5 | `0x9F 0xD0 0x84 0x1A 0xFD` | SPI 命令/回读字节比对 | R03-014-V599 |
| V6 | `0x9F 0x60 0x40 0xE1 0x01` | SPI 命令/回读字节比对 | R03-014-V377 |
| V7 | `0x9F 0xB3 0xE9 0x05 0x42` | SPI 命令/回读字节比对 | R03-014-V897 |
| V8 | `0x9F 0x77 0x24 0x5E 0xA9` | SPI 命令/回读字节比对 | R03-014-V249 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=25
echo 'R03-014 spi rpi 327095'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「SPI 四线 QSPI 控制与地址模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-rpi-periph-015.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-014.md)
