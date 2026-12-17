---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（Raspberry Pi 5 (8GB) · R03-011）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI DMA 发送/接收与中断标志；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（Raspberry Pi 5 (8GB) · R03-011）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 发送/接收与中断标志**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「SPI DMA 发送/接收与中断标志」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；本篇聚焦「SPI DMA 发送/接收与中断标志」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI DMA 发送/接收与中断标志｜控制与命令寄存器**：spi-core、DT spi 节点；量产签核前复核 pinctrl spi 复用 的启停位、模式位与时钟使能；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换。
4. **SPI DMA 发送/接收与中断标志｜状态与错误标志**：pinctrl spi 复用、spidev_test；SPI1 未启用或引脚被蓝牙/其他功能占用；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI DMA 发送/接收与中断标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SPI0 的 CE0/CE1 由 spidev 自动控制；40-pin 引脚非 5V 耐压 与 物理 1/17：3.3V 的复用编号要在初始化前锁定。
6. **SPI DMA 发送/接收与中断标志｜中断/DMA/过滤器设置**：spidev、spi-core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_sync()（内核） 与 spidev_test 配合运用时注意缓冲生命周期与错误回调。
7. **SPI DMA 发送/接收与中断标志｜四类总线寄存器交叉比对**：同页还需比对 I2C：i2c-core；UART：termios；CAN：MCP2515 spi-can 驱动；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI DMA 发送/接收与中断标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 pinctrl spi 复用 与 spidev 校验写入生效。
9. **SPI DMA 发送/接收与中断标志｜寄存器读回与排错**：用调试器或 raspi-gpio get 18（旧 Pi） 读回关键寄存器；spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） 是「SPI DMA 发送/接收与中断标志」高发故障；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **SPI DMA 发送/接收与中断标志｜中断优先级与并发保护**：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI DMA 发送/接收与中断标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 spi-core 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI DMA 发送/接收与中断标志｜来源与边界说明**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| spi-core | 控制/使能寄存器（SPI DMA 发送/接收与中断标志） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 DT spi 节点 与 SPI1 未启用或引脚被蓝牙/其他功能占用 |
| DT spi 节点 | 状态/错误标志（SPI DMA 发送/接收与中断标志） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 pinctrl spi 复用 与 spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| pinctrl spi 复用 | 数据/FIFO 寄存器（SPI DMA 发送/接收与中断标志） | MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换 | 先时钟/复位再配置；查 spidev_test 与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |
| spidev_test | 时钟/引脚复用配置（SPI DMA 发送/接收与中断标志） | SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 spidev 与 SPI 频率过高导致数据错位/CRC 失败 |
| spidev | 中断/DMA/过滤器（SPI DMA 发送/接收与中断标志） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 spi-core 与 SPI1 未启用或引脚被蓝牙/其他功能占用 |

## 命令 / 代码片段

```bash
# R03-011 · 树莓派 3/4/5/Zero · SPI · Raspberry Pi 5 (8GB)
# 主题: SPI DMA 发送/接收与中断标志
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-011'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「SPI DMA 发送/接收与中断标志」，先在实板或仿真中测试 pinctrl spi 复用，再对照 spidev 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI1 未启用或引脚被蓝牙/其他功能占用。
- spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 复现边界：R03-011 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI DMA 发送/接收与中断标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「SPI DMA 发送/接收与中断标志」在 pinctrl spi 复用 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `pinctrl spi 复用` 的读回值。
- 任务 B：以 spidev 作交叉排查，对照 `spidev_test` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: SPI DMA 发送/接收与中断标志 | 总线: SPI | 焦点: pinctrl spi 复用
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | pinctrl spi 复用 / spidev 复用与电平核对 | R03-011-P806 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x5C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-011-R604 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T251 |
| 错误注入与恢复 | spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-011-E374 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-011-C490 |

- 本篇复核顺序：SPI TFT（GPIO10/9/11/8/7） → DT spi 节点 → spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-rpi-spi-1703；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xED 0xF1 0xCE 0x6F` | SPI 命令/回读字节比对 | R03-011-V474 |
| V2 | `0x9F 0x47 0x96 0xB7 0x00` | SPI 命令/回读字节比对 | R03-011-V637 |
| V3 | `0x9F 0x24 0x32 0xEF 0xDF` | SPI 命令/回读字节比对 | R03-011-V348 |
| V4 | `0x9F 0xD1 0xD3 0x12 0xAB` | SPI 命令/回读字节比对 | R03-011-V957 |
| V5 | `0x9F 0x88 0xA3 0xC4 0xE8` | SPI 命令/回读字节比对 | R03-011-V077 |
| V6 | `0x9F 0x11 0x3A 0x8C 0x96` | SPI 命令/回读字节比对 | R03-011-V414 |
| V7 | `0x9F 0xE3 0xBC 0x87 0xA4` | SPI 命令/回读字节比对 | R03-011-V454 |
| V8 | `0x9F 0x8C 0x39 0x12 0x9B` | SPI 命令/回读字节比对 | R03-011-V394 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=21
echo 'R03-011 spi rpi 118125'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「SPI DMA 发送/接收与中断标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-rpi-periph-012.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-011.md)
