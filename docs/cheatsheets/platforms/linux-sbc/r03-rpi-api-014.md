---
title: "树莓派 3/4/5/Zero API 对照速查表：SPI 不同 SDK 版本 API 差异（Raspberry Pi Zero 2 W · R03-014）"
description: "树莓派 3/4/5/Zero API 对照速查表：SPI 不同 SDK 版本 API 差异；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：SPI 不同 SDK 版本 API 差异（Raspberry Pi Zero 2 W · R03-014）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 不同 SDK 版本 API 差异**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「SPI 不同 SDK 版本 API 差异」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 不同 SDK 版本 API 差异｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本表聚焦「SPI 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 不同 SDK 版本 API 差异｜初始化与引脚设定 API**：spidev_test、spidev 节点设定；配合 DT spi 节点 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 不同 SDK 版本 API 差异｜传输/读写 API**：dtoverlay/DT overlay、ioctl(SPI_IOC_MESSAGE)；写代码前先锁定 spi_sync()（内核） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 不同 SDK 版本 API 差异｜寄存器与 API 对照**：DT spi 节点、pinctrl spi 复用、spidev_test 分别相应控制/状态/数据路径；SPI1 需 dtoverlay=spi1-* 启用。
6. **SPI 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：spi_sync()（内核）、spidev_test；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：i2cdetect/i2cget/i2cset/i2ctransfer；UART：ioctl(TIOCSRS485)；CAN：ip -details -statistics link show can0；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 不同 SDK 版本 API 差异｜调试与测试 API 用法**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **SPI 不同 SDK 版本 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 不同 SDK 版本 API 差异 功能 1 | `spidev_test` | `pinctrl spi 复用`（寄存器/错误：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| SPI 不同 SDK 版本 API 差异 功能 2 | `spidev 节点配置` | `spidev_test`（寄存器/错误：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 SPI TFT（GPIO10/9/11/8/7） |
| SPI 不同 SDK 版本 API 差异 功能 3 | `dtoverlay/DT overlay` | `spidev`（寄存器/错误：SPI 频率过高导致数据错位/CRC 失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| SPI 不同 SDK 版本 API 差异 功能 4 | `ioctl(SPI_IOC_MESSAGE)` | `spi-core`（寄存器/错误：SPI1 未启用或引脚被蓝牙/其他功能占用） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） |
| SPI 不同 SDK 版本 API 差异 功能 5 | `spi_sync()（内核）` | `DT spi 节点`（寄存器/错误：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |

## 命令 / 代码片段

```bash
# R03-014 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi Zero 2 W
# 主题: SPI 不同 SDK 版本 API 差异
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

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「SPI 不同 SDK 版本 API 差异」场景，先锁定焦点资源 spi_sync()（内核） 与 spidev 节点设置，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 不同 SDK 版本 API 差异」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「SPI 不同 SDK 版本 API 差异」在 spi_sync()（内核） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `spidev_test` 的读回值。
- 任务 B：以 spidev 节点设定 作交叉查验，对照 `spidev` 与 `物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）` 查验波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「SPI 频率过高导致数据错位/CRC 失败」边界场景，按本页定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: SPI 不同 SDK 版本 API 差异 | 总线: SPI | 焦点: spi_sync()（内核）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | spi_sync()（内核） / spidev 节点配置 复用与电平核对 | R03-014-P718 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x5F；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-014-R754 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T602 |
| 错误注入与恢复 | SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-014-E599 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-014-C382 |

- 本篇查验顺序：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） → pinctrl spi 复用 → SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-rpi-spi-6522；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC7 0xFF 0x0D 0xEF` | SPI 命令/回读字节比对 | R03-014-V316 |
| V2 | `0x9F 0xBA 0x9D 0x84 0x57` | SPI 命令/回读字节比对 | R03-014-V547 |
| V3 | `0x9F 0x4F 0xF1 0x09 0xDF` | SPI 命令/回读字节比对 | R03-014-V520 |
| V4 | `0x9F 0x5C 0x9D 0xB5 0x6A` | SPI 命令/回读字节比对 | R03-014-V094 |
| V5 | `0x9F 0xF6 0x5D 0xED 0x17` | SPI 命令/回读字节比对 | R03-014-V397 |
| V6 | `0x9F 0x1E 0xE4 0xEB 0x47` | SPI 命令/回读字节比对 | R03-014-V703 |
| V7 | `0x9F 0x10 0xA0 0x58 0x2B` | SPI 命令/回读字节比对 | R03-014-V317 |
| V8 | `0x9F 0xD8 0x6D 0x85 0xB8` | SPI 命令/回读字节比对 | R03-014-V075 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=13
echo 'R03-014 spi rpi 467656'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「SPI 不同 SDK 版本 API 差异」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-rpi-api-015.md)
- [上一轮同类速查表 R02](./r02-rpi-api-014.md)
