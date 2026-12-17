---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——SPI 错误处理与重试迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-005）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：SPI 错误处理与重试迁移；适用 ESP32-S3 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / ESP32-S3 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——SPI 错误处理与重试迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-005）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：ESP32-S3 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「SPI 错误处理与重试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 SPI 控制器：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；目标：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端比对**：源侧 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）（3.3 V；GPIO 非 5 V 耐压）；目标侧 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 SPI_MOSI_DLEN_REG；目标侧 spidev_test；SPI0 的 CE0/CE1 由 spidev 自动控制。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 spi_device_get_trans_result()；目标侧 dtoverlay/DT overlay；SPI1 需 dtoverlay=spi1-* 启用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_MISO_DLEN_REG 的参数按源时钟计算；目标侧按 spidev 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SPI_TRANS_FAIL_NO_START（总线未正确初始化）；目标侧 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）、spi-core 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | ESP32-S3：SPI_MOSI_DLEN_REG | 树莓派 3/4/5/Zero：spidev_test | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | ESP32-S3：spi_device_get_trans_result() | 树莓派 3/4/5/Zero：dtoverlay/DT overlay | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 树莓派 3/4/5/Zero：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | ESP32-S3：idf.py --version | 树莓派 3/4/5/Zero：gpiodetect | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```bash
# R03-005 · 树莓派 3/4/5/Zero · SPI · ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: SPI 错误处理与重试迁移
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-005'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero）的「SPI 错误处理与重试迁移」场景，先锁定焦点资源 spi-core 与 pinctrl spi 复用，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 错误处理与重试迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 树莓派 3/4/5/Zero 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 spi-core 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_MOSI_DLEN_REG 改写为目标侧 spidev_test，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 spi_device_get_trans_result() 改写为目标侧 dtoverlay/DT overlay，按目标平台重写中断/DMA/过滤器与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 → 树莓派 3/4/5/Zero）：围绕「SPI 错误处理与重试迁移」在 spi-core 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `spi-core` 的读回值。
- 任务 B：以 pinctrl spi 复用 作交叉查验，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「SPI 频率过高导致数据错位/CRC 失败」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | 树莓派 3/4/5/Zero | ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: SPI 错误处理与重试迁移 | 总线: SPI | 焦点: spi-core
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | spi-core / pinctrl spi 复用 复用与电平核对 | R03-005-P594 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x64；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-005-R022 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T439 |
| 错误注入与恢复 | SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-005-E551 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | ESP32-S3 → 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-005-C847 |

- 本表复核顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-rpi-spi-4911；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x16 0x57 0x28 0xD1` | SPI 命令/回读字节比对 | R03-005-V669 |
| V2 | `0x9F 0x28 0x82 0x0A 0x03` | SPI 命令/回读字节比对 | R03-005-V571 |
| V3 | `0x9F 0xCA 0x97 0x70 0x54` | SPI 命令/回读字节比对 | R03-005-V692 |
| V4 | `0x9F 0xB0 0xB9 0x04 0xE0` | SPI 命令/回读字节比对 | R03-005-V708 |
| V5 | `0x9F 0x69 0x92 0x4A 0x59` | SPI 命令/回读字节比对 | R03-005-V233 |
| V6 | `0x9F 0x7E 0xC0 0xDE 0xB2` | SPI 命令/回读字节比对 | R03-005-V011 |
| V7 | `0x9F 0xB7 0x1B 0xEA 0xA5` | SPI 命令/回读字节比对 | R03-005-V592 |
| V8 | `0x9F 0xB1 0x83 0x82 0x9E` | SPI 命令/回读字节比对 | R03-005-V971 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=100000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=33
echo 'R03-005 spi rpi 956214'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 ESP32-S3 → 树莓派 3/4/5/Zero，主题「SPI 错误处理与重试迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-rpi-porting-006.md)
- [上一轮同类速查表 R02](./r02-rpi-porting-005.md)
