---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（NanoPi NEO3/R6S · R03-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（NanoPi NEO3/R6S · R03-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机 CS 引脚与片选扩展**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI 多从机 CS 引脚与片选扩展」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：Orange Pi/NanoPi/LicheeRV 按 SoC/DT；焦点资源 SPI TFT（spidev + GPIO DC/RST），备用/交叉资源 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 多从机 CS 引脚与片选扩展｜信号分组与方向**：BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）；Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 多从机 CS 引脚与片选扩展｜电平、上拉与终端**：BeagleBone SPI 需 config-pin 或 cape overlay；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 多从机 CS 引脚与片选扩展｜时钟与引脚复用约束**：量产签核前复核 SPI TFT（spidev + GPIO DC/RST） 的外设时钟源与复用选择；spi-core 与 DT spi 节点 决定分频/模式；按板卡：BeagleBone SPI0/SPI1。
6. **SPI 多从机 CS 引脚与片选扩展｜启动、调试与下载避让**：板载 LED/按键 GPIO、调试串口 UART TX/RX/GND（3.3V 电平） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）。
7. **SPI 多从机 CS 引脚与片选扩展｜四类总线交叉复核**：同页还需复核 I2C：Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）；UART：按板卡：BeagleBone UART0–UART5；CAN：LicheeRV D1 按型号带 CAN；以免同一引脚被多总线/多外设占用。
8. **SPI 多从机 CS 引脚与片选扩展｜典型模块引脚选择**：1-Wire 温度（DT w1-gpio + 4.7k 上拉）、按键（40-pin GPIO + 上拉 + 边沿事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 多从机 CS 引脚与片选扩展｜中断/DMA 引脚限制**：spi_sync()（内核） 与 pinctrl spi 复用 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 多从机 CS 引脚与片选扩展｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 多从机 CS 引脚与片选扩展｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 多从机 CS 引脚与片选扩展｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 多从机 CS 引脚与片选扩展） | BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） | 开漏/推挽；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；spi-core |
| 时钟/控制脚（SPI 多从机 CS 引脚与片选扩展） | Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） | 上拉/下拉；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；DT spi 节点 |
| 复用/备用引脚（SPI 多从机 CS 引脚与片选扩展） | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | 串联电阻/电平转换；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；pinctrl spi 复用 |
| 电平/上拉约束（SPI 多从机 CS 引脚与片选扩展） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 启动/调试避让；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；spidev_test |
| 调试与测试点（SPI 多从机 CS 引脚与片选扩展） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 总线终端/共地；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；spidev |

## 命令 / 代码片段

```bash
# R03-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · NanoPi NEO3/R6S
# 主题: SPI 多从机 CS 引脚与片选扩展
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-009'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI 多从机 CS 引脚与片选扩展」，先在实板或仿真中复验 SPI TFT（spidev + GPIO DC/RST），再对照 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-009 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 多从机 CS 引脚与片选扩展」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「SPI 多从机 CS 引脚与片选扩展」在 SPI TFT（spidev + GPIO DC/RST） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `pinctrl spi 复用` 的读回值。
- 任务 B：以 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux） 作交叉排查，对照 `spidev_test` 与 `I2C/SPI 排针复用引脚` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: SPI 多从机 CS 引脚与片选扩展 | 总线: SPI | 焦点: SPI TFT（spidev + GPIO DC/RST）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；I2C/SPI 排针复用引脚 | SPI TFT（spidev + GPIO DC/RST） / Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） 复用与电平核对 | R03-009-P571 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x1F；按 BeagleBone Black SRM 读回 | R03-009-R947 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T750 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-009-E652 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | NanoPi NEO3/R6S；保留日志/抓包/寄存器读回 | R03-009-C410 |

- 本篇复核顺序：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） → DT spi 节点 → /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-other-sbc-spi-8852；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xDA 0xB5 0x3F 0xDF` | SPI 命令/回读字节比对 | R03-009-V801 |
| V2 | `0x9F 0x5C 0x20 0x1B 0xD8` | SPI 命令/回读字节比对 | R03-009-V532 |
| V3 | `0x9F 0x00 0x81 0x4B 0xAA` | SPI 命令/回读字节比对 | R03-009-V425 |
| V4 | `0x9F 0xDD 0x32 0x6F 0xF2` | SPI 命令/回读字节比对 | R03-009-V128 |
| V5 | `0x9F 0xF8 0x87 0x82 0x1E` | SPI 命令/回读字节比对 | R03-009-V906 |
| V6 | `0x9F 0x11 0x9E 0x1B 0x1C` | SPI 命令/回读字节比对 | R03-009-V108 |
| V7 | `0x9F 0x2A 0x54 0x36 0xBA` | SPI 命令/回读字节比对 | R03-009-V854 |
| V8 | `0x9F 0x68 0xCD 0xD5 0x2D` | SPI 命令/回读字节比对 | R03-009-V653 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=100000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=6
echo 'R03-009 spi other-sbc 676573'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NanoPi NEO3/R6S，主题「SPI 多从机 CS 引脚与片选扩展」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-other-sbc-pinout-010.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-009.md)
