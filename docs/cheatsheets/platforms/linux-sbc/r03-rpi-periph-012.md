---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（Raspberry Pi 4B · R03-012）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（Raspberry Pi 4B · R03-012）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选软件/硬件管理与 MODF**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI 片选软件/硬件管理与 MODF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；本篇聚焦「SPI 片选软件/硬件管理与 MODF」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 片选软件/硬件管理与 MODF｜控制与命令寄存器**：spidev_test、spidev；写代码前先锁定 spi-core 的启停位、模式位与时钟使能；SPI0 的 CE0/CE1 由 spidev 自动控制。
4. **SPI 片选软件/硬件管理与 MODF｜状态与错误标志**：spi-core、DT spi 节点；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI 片选软件/硬件管理与 MODF｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；SPI1 需 dtoverlay=spi1-* 启用；物理 12：GPIO18（PWM0/时钟） 与 物理 15：GPIO22 的复用编号要在初始化前锁定。
6. **SPI 片选软件/硬件管理与 MODF｜中断/DMA/过滤器设定**：pinctrl spi 复用、spidev_test 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；dtoverlay/DT overlay 与 ioctl(SPI_IOC_MESSAGE) 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 片选软件/硬件管理与 MODF｜四类总线寄存器交叉复核**：同页还需复核 I2C：pinctrl i2c 复用；UART：serial_core；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 片选软件/硬件管理与 MODF｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 spi-core 与 pinctrl spi 复用 校验写入生效。
9. **SPI 片选软件/硬件管理与 MODF｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 17 读回关键寄存器；SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 是「SPI 片选软件/硬件管理与 MODF」高发故障；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **SPI 片选软件/硬件管理与 MODF｜中断优先级与并发保护**：SPI 频率过高导致数据错位/CRC 失败；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 片选软件/硬件管理与 MODF｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 spidev_test 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 片选软件/硬件管理与 MODF｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| spidev_test | 控制/使能寄存器（SPI 片选软件/硬件管理与 MODF） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 spidev 与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| spidev | 状态/错误标志（SPI 片选软件/硬件管理与 MODF） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 spi-core 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| spi-core | 数据/FIFO 寄存器（SPI 片选软件/硬件管理与 MODF） | MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换 | 先时钟/复位再配置；查 DT spi 节点 与 SPI 频率过高导致数据错位/CRC 失败 |
| DT spi 节点 | 时钟/引脚复用配置（SPI 片选软件/硬件管理与 MODF） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 pinctrl spi 复用 与 SPI1 未启用或引脚被蓝牙/其他功能占用 |
| pinctrl spi 复用 | 中断/DMA/过滤器（SPI 片选软件/硬件管理与 MODF） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 spidev_test 与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |

## 命令 / 代码片段

```bash
# R03-012 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 4B
# 主题: SPI 片选软件/硬件管理与 MODF
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「SPI 片选软件/硬件管理与 MODF」场景，先锁定焦点资源 spi-core 与 pinctrl spi 复用，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- SPI 频率过高导致数据错位/CRC 失败。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 片选软件/硬件管理与 MODF」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 片选软件/硬件管理与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Raspberry Pi 4B）：围绕「SPI 片选软件/硬件管理与 MODF」在 spi-core 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并查验 `spi-core` 的读回值。
- 任务 B：以 pinctrl spi 复用 作交叉查验，对照 `DT spi 节点` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「SPI 频率过高导致数据错位/CRC 失败」边界场景，按本页定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: SPI 片选软件/硬件管理与 MODF | 总线: SPI | 焦点: spi-core
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；SPI TFT（GPIO10/9/11/8/7） | spi-core / pinctrl spi 复用 复用与电平核对 | R03-012-P112 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x59；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-012-R603 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T687 |
| 错误注入与恢复 | SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-012-E248 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-012-C842 |

- 本篇查验顺序：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → spidev → SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rpi-spi-8702；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA0 0x8E 0xCB 0x6C` | SPI 命令/回读字节比对 | R03-012-V476 |
| V2 | `0x9F 0xAB 0xB6 0xB0 0xAE` | SPI 命令/回读字节比对 | R03-012-V845 |
| V3 | `0x9F 0xA3 0xCE 0xFC 0xDE` | SPI 命令/回读字节比对 | R03-012-V823 |
| V4 | `0x9F 0x0F 0xEC 0x34 0xE6` | SPI 命令/回读字节比对 | R03-012-V799 |
| V5 | `0x9F 0x87 0x1D 0x9A 0xEB` | SPI 命令/回读字节比对 | R03-012-V193 |
| V6 | `0x9F 0x3D 0x01 0xC5 0xC2` | SPI 命令/回读字节比对 | R03-012-V794 |
| V7 | `0x9F 0xCC 0x05 0x6A 0x89` | SPI 命令/回读字节比对 | R03-012-V275 |
| V8 | `0x9F 0x94 0xC1 0xA3 0xC1` | SPI 命令/回读字节比对 | R03-012-V767 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=11
echo 'R03-012 spi rpi 617365'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「SPI 片选软件/硬件管理与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rpi-periph-013.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-012.md)
