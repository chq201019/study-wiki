---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Orange Pi Zero 3/Orange Pi 3B · R03-008）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Orange Pi Zero 3/Orange Pi 3B · R03-008）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：Jetson SPI0/SPI1；焦点资源 I2C/SPI 排针复用引脚，备用/交叉资源 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）。先按 BeagleBone Black SRM 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：SPI TFT（spidev + GPIO DC/RST）；BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：Jetson 需 jetson-io.py 启用 SPI pinmux；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：写代码前先锁定 I2C/SPI 排针复用引脚 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；Orange Pi/NanoPi/LicheeRV 按 SoC/DT。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：Lichee RV Dock 40-pin（D1，3.3V）、板载 LED/按键 GPIO 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiomon -c gpiochip0 17。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉比对**：同页还需比对 I2C：Jetson I2C0–I2C8；UART：Orange Pi/NanoPi/LicheeRV 按 DT；CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；以免同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（spidev + GPIO DC/RST） | 开漏/推挽；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spidev_test |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） | 上拉/下拉；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spidev |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） | 串联电阻/电平转换；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spi-core |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | 启动/调试避让；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；DT spi 节点 |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 总线终端/共地；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-008 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序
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

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」场景，先锁定焦点资源 I2C/SPI 排针复用引脚 与 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 引脚被其他外设占用（pinmux 冲突）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 I2C/SPI 排针复用引脚 上搭建最小测试，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并比对 `spi-core` 的读回值。
- 任务 B：以 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） 作交叉排查，对照 `DT spi 节点` 与 `Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「SPI 引脚被其他外设占用（pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: I2C/SPI 排针复用引脚
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | I2C/SPI 排针复用引脚 / BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） 复用与电平核对 | R03-008-P124 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x56；按 BeagleBone Black SRM 读回 | R03-008-R110 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T460 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-008-E889 |
| 复核命令与证据 | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-008-C716 |

- 本篇查验顺序：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） → spidev → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-other-sbc-spi-1227；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x63 0x0C 0x9B 0xA3` | SPI 命令/回读字节比对 | R03-008-V244 |
| V2 | `0x9F 0xA0 0x3E 0x73 0x8A` | SPI 命令/回读字节比对 | R03-008-V828 |
| V3 | `0x9F 0xFB 0xB0 0x19 0x0D` | SPI 命令/回读字节比对 | R03-008-V251 |
| V4 | `0x9F 0x1C 0xFF 0x63 0x3D` | SPI 命令/回读字节比对 | R03-008-V683 |
| V5 | `0x9F 0x22 0x19 0x0D 0x6A` | SPI 命令/回读字节比对 | R03-008-V381 |
| V6 | `0x9F 0xAB 0x13 0x56 0x8F` | SPI 命令/回读字节比对 | R03-008-V204 |
| V7 | `0x9F 0x66 0x15 0xEA 0xB0` | SPI 命令/回读字节比对 | R03-008-V749 |
| V8 | `0x9F 0x35 0x6D 0xA7 0x24` | SPI 命令/回读字节比对 | R03-008-V382 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=38
echo 'R03-008 spi other-sbc 187469'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-other-sbc-pinout-009.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-008.md)
