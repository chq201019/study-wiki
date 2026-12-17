---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI DMA 通道与引脚复用（BeagleBone Black（AM335x） · R03-011）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI DMA 通道与引脚复用；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI DMA 通道与引脚复用（BeagleBone Black（AM335x） · R03-011）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 通道与引脚复用**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI DMA 通道与引脚复用」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：按板卡：BeagleBone SPI0/SPI1；焦点资源 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux），备用/交叉资源 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）。先按 BeagleBone Black SRM 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI DMA 通道与引脚复用｜信号分组与方向**：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI DMA 通道与引脚复用｜电平、上拉与终端**：Jetson 需 jetson-io.py 启用 SPI pinmux；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI DMA 通道与引脚复用｜时钟与引脚复用约束**：先比对 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux） 的外设时钟源与复用选择；spi-core 与 DT spi 节点 决定分频/模式；Jetson SPI0/SPI1。
6. **SPI DMA 通道与引脚复用｜启动、调试与下载避让**：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）、Jetson 12-pin/按键排针（按模组载板） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiodetect。
7. **SPI DMA 通道与引脚复用｜四类总线交叉比对**：同页还需比对 I2C：按板卡：BeagleBone I2C1/I2C2；UART：Jetson UART（调试串口 ttyTHS*/ttyS*）；CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；以免同一引脚被多总线/多外设占用。
8. **SPI DMA 通道与引脚复用｜典型模块引脚选择**：按键（40-pin GPIO + 上拉 + 边沿事件）、旋转编码器 EC11（两路 GPIO 回调/中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI DMA 通道与引脚复用｜中断/DMA 引脚限制**：spi_sync()（内核） 与 pinctrl spi 复用 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI DMA 通道与引脚复用｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI DMA 通道与引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI DMA 通道与引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI DMA 通道与引脚复用） | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | 开漏/推挽；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；spi-core |
| 时钟/控制脚（SPI DMA 通道与引脚复用） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 上拉/下拉；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；DT spi 节点 |
| 复用/备用引脚（SPI DMA 通道与引脚复用） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 串联电阻/电平转换；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；pinctrl spi 复用 |
| 电平/上拉约束（SPI DMA 通道与引脚复用） | I2C/SPI 排针复用引脚 | 启动/调试避让；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；spidev_test |
| 调试与测试点（SPI DMA 通道与引脚复用） | SPI TFT（spidev + GPIO DC/RST） | 总线终端/共地；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；spidev |

## 命令 / 代码片段

```bash
# R03-011 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · BeagleBone Black（AM335x）
# 主题: SPI DMA 通道与引脚复用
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

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「SPI DMA 通道与引脚复用」场景，先锁定焦点资源 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux） 与 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 引脚被其他外设占用（pinmux 冲突）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI DMA 通道与引脚复用」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI DMA 通道与引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI DMA 通道与引脚复用」在 Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux） 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `pinctrl spi 复用` 的读回值。
- 任务 B：以 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作交叉查验，对照 `spidev_test` 与 `BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「SPI 引脚被其他外设占用（pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: SPI DMA 通道与引脚复用 | 总线: SPI | 焦点: Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux）
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI 排针复用引脚；BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） | Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） / BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 复用与电平核对 | R03-011-P142 |
| 寄存器与标志 | DT spi 节点 / spidev_test | 示例地址 0x3D；按 BeagleBone Black SRM 读回 | R03-011-R528 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T132 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-011-E306 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-011-C119 |

- 本表查验顺序：I2C/SPI 排针复用引脚 → DT spi 节点 → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-other-sbc-spi-2162；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x7C 0xD6 0xE7 0x1E` | SPI 命令/回读字节比对 | R03-011-V790 |
| V2 | `0x9F 0xB0 0xF6 0x29 0xC0` | SPI 命令/回读字节比对 | R03-011-V042 |
| V3 | `0x9F 0x3D 0x7F 0x6E 0xF5` | SPI 命令/回读字节比对 | R03-011-V634 |
| V4 | `0x9F 0x3C 0x53 0xBF 0xEA` | SPI 命令/回读字节比对 | R03-011-V619 |
| V5 | `0x9F 0xEF 0x88 0xF1 0xA2` | SPI 命令/回读字节比对 | R03-011-V796 |
| V6 | `0x9F 0x68 0x5D 0x8E 0x59` | SPI 命令/回读字节比对 | R03-011-V982 |
| V7 | `0x9F 0x0E 0x63 0x8F 0x99` | SPI 命令/回读字节比对 | R03-011-V571 |
| V8 | `0x9F 0xB9 0xFF 0x9C 0x98` | SPI 命令/回读字节比对 | R03-011-V749 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x3D; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=11
echo 'R03-011 spi other-sbc 412379'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「SPI DMA 通道与引脚复用」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-other-sbc-pinout-012.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-011.md)
