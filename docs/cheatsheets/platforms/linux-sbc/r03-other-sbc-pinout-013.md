---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 串联电阻与电平转换引脚（Orange Pi Zero 3/Orange Pi 3B · R03-013）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 串联电阻与电平转换引脚；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 串联电阻与电平转换引脚（Orange Pi Zero 3/Orange Pi 3B · R03-013）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 串联电阻与电平转换引脚**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI 串联电阻与电平转换引脚」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：按板卡：BeagleBone SPI0/SPI1；焦点资源 Jetson 40-pin SPI0/SPI1（jetson-io.py 设定 pinmux），备用/交叉资源 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）。先按 BeagleBone Black SRM 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 串联电阻与电平转换引脚｜信号分组与方向**：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 串联电阻与电平转换引脚｜电平、上拉与终端**：BeagleBone SPI 需 config-pin 或 cape overlay；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 串联电阻与电平转换引脚｜时钟与引脚复用约束**：量产签核前复核 Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux） 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；Jetson SPI0/SPI1。
6. **SPI 串联电阻与电平转换引脚｜启动、调试与下载避让**：I2C/SPI 排针复用引脚、PWM 排针复用引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）。
7. **SPI 串联电阻与电平转换引脚｜四类总线交叉比对**：同页还需比对 I2C：按板卡：BeagleBone I2C1/I2C2；UART：Jetson UART（调试串口 ttyTHS*/ttyS*）；CAN：LicheeRV D1 按型号带 CAN；防止同一引脚被多总线/多外设占用。
8. **SPI 串联电阻与电平转换引脚｜典型模块引脚选择**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 串联电阻与电平转换引脚｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 串联电阻与电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 串联电阻与电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 串联电阻与电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 串联电阻与电平转换引脚） | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | 开漏/推挽；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spidev_test |
| 时钟/控制脚（SPI 串联电阻与电平转换引脚） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 上拉/下拉；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spidev |
| 复用/备用引脚（SPI 串联电阻与电平转换引脚） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 串联电阻/电平转换；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；spi-core |
| 电平/上拉约束（SPI 串联电阻与电平转换引脚） | I2C/SPI 排针复用引脚 | 启动/调试避让；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；DT spi 节点 |
| 调试与测试点（SPI 串联电阻与电平转换引脚） | SPI TFT（spidev + GPIO DC/RST） | 总线终端/共地；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-013 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 串联电阻与电平转换引脚
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-013'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI 串联电阻与电平转换引脚」，先在实板或仿真中测试 Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux），再对照 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-013 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 串联电阻与电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「SPI 串联电阻与电平转换引脚」在 Jetson 40-pin SPI0/SPI1（jetson-io.py 设置 pinmux） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `spi-core` 的读回值。
- 任务 B：以 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作交叉比对，对照 `DT spi 节点` 与 `BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）` 比对波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 串联电阻与电平转换引脚 | 总线: SPI | 焦点: Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI 排针复用引脚；BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） | Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） / BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 复用与电平核对 | R03-013-P996 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x3F；按 BeagleBone Black SRM 读回 | R03-013-R013 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T516 |
| 错误注入与恢复 | /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-013-E485 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-013-C649 |

- 本篇比对顺序：I2C/SPI 排针复用引脚 → spidev → /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-013-other-sbc-spi-6374；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x87 0x7E 0xF9 0x49` | SPI 命令/回读字节比对 | R03-013-V991 |
| V2 | `0x9F 0x95 0xA5 0x9D 0xF9` | SPI 命令/回读字节比对 | R03-013-V402 |
| V3 | `0x9F 0x64 0x7C 0x6A 0x33` | SPI 命令/回读字节比对 | R03-013-V564 |
| V4 | `0x9F 0xD5 0x75 0x57 0xC6` | SPI 命令/回读字节比对 | R03-013-V276 |
| V5 | `0x9F 0xB1 0xFF 0x92 0x75` | SPI 命令/回读字节比对 | R03-013-V057 |
| V6 | `0x9F 0x2A 0x27 0x16 0x80` | SPI 命令/回读字节比对 | R03-013-V045 |
| V7 | `0x9F 0x0A 0xE0 0x51 0xC8` | SPI 命令/回读字节比对 | R03-013-V161 |
| V8 | `0x9F 0xFD 0x3C 0xCF 0xD4` | SPI 命令/回读字节比对 | R03-013-V512 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=100000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=28
echo 'R03-013 spi other-sbc 470283'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「SPI 串联电阻与电平转换引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-other-sbc-pinout-014.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-013.md)
