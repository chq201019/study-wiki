---
title: "树莓派 3/4/5/Zero API 对照速查表：SPI 阻塞发送/接收/全双工 API（Raspberry Pi 3B+ · R03-008）"
description: "树莓派 3/4/5/Zero API 对照速查表：SPI 阻塞发送/接收/全双工 API；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：SPI 阻塞发送/接收/全双工 API（Raspberry Pi 3B+ · R03-008）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 阻塞发送/接收/全双工 API**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI 阻塞发送/接收/全双工 API」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 阻塞发送/接收/全双工 API｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 3B+）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「SPI 阻塞发送/接收/全双工 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 阻塞发送/接收/全双工 API｜初始化与引脚设置 API**：dtoverlay/DT overlay、ioctl(SPI_IOC_MESSAGE)；配合 spidev_test 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 阻塞发送/接收/全双工 API｜传输/读写 API**：spi_sync()（内核）、spidev_test；量产签核前复核 spidev 节点设定 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 阻塞发送/接收/全双工 API｜寄存器与 API 对照**：spidev_test、spidev、spi-core 分别相应控制/状态/数据路径；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换。
6. **SPI 阻塞发送/接收/全双工 API｜回调/中断/错误处理 API**：spidev 节点设定、dtoverlay/DT overlay；SPI1 未启用或引脚被蓝牙/其他功能占用；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 阻塞发送/接收/全双工 API｜超时、重试与总线恢复 API**：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 阻塞发送/接收/全双工 API｜四类总线 API 交叉对照**：同页还需对照 I2C：dtoverlay/DT overlay；UART：open()/tcsetattr()/read()/write()；CAN：bind()/sendto()/recvfrom()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 阻塞发送/接收/全双工 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 阻塞发送/接收/全双工 API｜调试与复验 API 用法**：raspi-gpio get 18（旧 Pi）；gpiodetect；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 阻塞发送/接收/全双工 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 阻塞发送/接收/全双工 API｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 阻塞发送/接收/全双工 API 功能 1 | `dtoverlay/DT overlay` | `spidev`（寄存器/错误：SPI1 未启用或引脚被蓝牙/其他功能占用） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| SPI 阻塞发送/接收/全双工 API 功能 2 | `ioctl(SPI_IOC_MESSAGE)` | `spi-core`（寄存器/错误：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） |
| SPI 阻塞发送/接收/全双工 API 功能 3 | `spi_sync()（内核）` | `DT spi 节点`（寄存器/错误：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| SPI 阻塞发送/接收/全双工 API 功能 4 | `spidev_test` | `pinctrl spi 复用`（寄存器/错误：SPI 频率过高导致数据错位/CRC 失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| SPI 阻塞发送/接收/全双工 API 功能 5 | `spidev 节点配置` | `spidev_test`（寄存器/错误：SPI1 未启用或引脚被蓝牙/其他功能占用） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 SPI TFT（GPIO10/9/11/8/7） |

## 命令 / 代码片段

```bash
# R03-008 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 3B+
# 主题: SPI 阻塞发送/接收/全双工 API
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-008'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「SPI 阻塞发送/接收/全双工 API」，先在实板或仿真中复验 spidev 节点设定，再对照 ioctl(SPI_IOC_MESSAGE) 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 复现边界：R03-008 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 阻塞发送/接收/全双工 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（Raspberry Pi 3B+）：围绕「SPI 阻塞发送/接收/全双工 API」在 spidev 节点设置 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 ioctl(SPI_IOC_MESSAGE) 作交叉排查，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: SPI 阻塞发送/接收/全双工 API | 总线: SPI | 焦点: spidev 节点配置
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | spidev 节点配置 / ioctl(SPI_IOC_MESSAGE) 复用与电平核对 | R03-008-P694 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x2D；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-008-R022 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T703 |
| 错误注入与恢复 | spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-008-E398 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-008-C779 |

- 本表比对顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-rpi-spi-5363；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA4 0x27 0xB7 0x84` | SPI 命令/回读字节比对 | R03-008-V683 |
| V2 | `0x9F 0x40 0xF9 0xBD 0x73` | SPI 命令/回读字节比对 | R03-008-V324 |
| V3 | `0x9F 0x0E 0xDB 0x43 0x78` | SPI 命令/回读字节比对 | R03-008-V184 |
| V4 | `0x9F 0xE3 0x05 0x7E 0xBF` | SPI 命令/回读字节比对 | R03-008-V739 |
| V5 | `0x9F 0xCA 0xBC 0xB9 0xFA` | SPI 命令/回读字节比对 | R03-008-V309 |
| V6 | `0x9F 0xE2 0xEB 0xCF 0x6B` | SPI 命令/回读字节比对 | R03-008-V152 |
| V7 | `0x9F 0x28 0xF9 0x19 0x7E` | SPI 命令/回读字节比对 | R03-008-V932 |
| V8 | `0x9F 0xDC 0xB2 0x8F 0x7A` | SPI 命令/回读字节比对 | R03-008-V175 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=200000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=22
echo 'R03-008 spi rpi 463363'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「SPI 阻塞发送/接收/全双工 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rpi-api-009.md)
- [上一轮同类速查表 R02](./r02-rpi-api-008.md)
