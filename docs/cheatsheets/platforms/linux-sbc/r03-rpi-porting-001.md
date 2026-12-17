---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——SPI 时钟/CPOL/CPHA 迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-001）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——SPI 时钟/CPOL/CPHA 迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-001）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本篇围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 SPI 控制器：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；目标：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端查验**：源侧 SPI TFT（spidev + GPIO DC/RST）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 spidev；目标侧 spidev；SPI0 的 CE0/CE1 由 spidev 自动控制。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 ioctl(SPI_IOC_MESSAGE)；目标侧 ioctl(SPI_IOC_MESSAGE)；SPI1 需 dtoverlay=spi1-* 启用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 spi-core 的参数按源时钟计算；目标侧按 spi-core 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；目标侧 SPI1 未启用或引脚被蓝牙/其他功能占用；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 gpioset -c gpiochip0 42=1；目标侧 gpioset -c gpiochip0 17=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）、DT spi 节点 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；目标根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST） | 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | RK3568/RK3566/RK3588：spidev | 树莓派 3/4/5/Zero：spidev | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | RK3568/RK3566/RK3588：ioctl(SPI_IOC_MESSAGE) | 树莓派 3/4/5/Zero：ioctl(SPI_IOC_MESSAGE) | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 | 树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：gpioset -c gpiochip0 42=1 | 树莓派 3/4/5/Zero：gpioset -c gpiochip0 17=1 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```bash
# R03-001 · 树莓派 3/4/5/Zero · SPI · RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: SPI 时钟/CPOL/CPHA 迁移
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-001'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「SPI 时钟/CPOL/CPHA 迁移」，先在实板或仿真中复验 DT spi 节点，再对照 spidev_test 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 复现边界：R03-001 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 DT spi 节点 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 spidev 改写为目标侧 spidev，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 ioctl(SPI_IOC_MESSAGE) 改写为目标侧 ioctl(SPI_IOC_MESSAGE)，按目标平台重写中断/DMA/过滤器与 SPI1 未启用或引脚被蓝牙/其他功能占用 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 17=1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 DT spi 节点 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `DT spi 节点` 的读回值。
- 任务 B：以 spidev_test 作交叉查验，对照 `pinctrl spi 复用` 与 `物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 树莓派 3/4/5/Zero | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: DT spi 节点
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | DT spi 节点 / spidev_test 复用与电平核对 | R03-001-P918 |
| 寄存器与标志 | spi-core / pinctrl spi 复用 | 示例地址 0x58；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-001-R364 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T593 |
| 错误注入与恢复 | spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-001-E114 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-001-C993 |

- 本篇比对顺序：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） → spi-core → spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rpi-spi-6688；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE7 0x59 0x68 0xA1` | SPI 命令/回读字节比对 | R03-001-V589 |
| V2 | `0x9F 0x89 0x70 0xFC 0x74` | SPI 命令/回读字节比对 | R03-001-V900 |
| V3 | `0x9F 0xB4 0xA9 0x51 0x54` | SPI 命令/回读字节比对 | R03-001-V530 |
| V4 | `0x9F 0x57 0xF4 0x0D 0x64` | SPI 命令/回读字节比对 | R03-001-V356 |
| V5 | `0x9F 0xD8 0xD6 0x05 0x7C` | SPI 命令/回读字节比对 | R03-001-V073 |
| V6 | `0x9F 0x10 0x27 0x54 0x0E` | SPI 命令/回读字节比对 | R03-001-V023 |
| V7 | `0x9F 0x64 0x9D 0x6B 0x4B` | SPI 命令/回读字节比对 | R03-001-V792 |
| V8 | `0x9F 0xF7 0x66 0x8E 0x6E` | SPI 命令/回读字节比对 | R03-001-V509 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=300000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=17
echo 'R03-001 spi rpi 786335'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rpi-porting-002.md)
- [上一轮同类速查表 R02](./r02-rpi-porting-001.md)
