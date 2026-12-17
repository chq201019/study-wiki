---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI Flash/存储启动占用引脚避让（NVIDIA Jetson Nano/Orin Nano · R03-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI Flash/存储启动占用引脚避让（NVIDIA Jetson Nano/Orin Nano · R03-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：Orange Pi/NanoPi/LicheeRV 按 SoC/DT；焦点资源 I2C/SPI 排针复用引脚，备用/交叉资源 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：SPI TFT（spidev + GPIO DC/RST）；BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：3.3V 电平，注意板级复用冲突；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：调试时优先核实 I2C/SPI 排针复用引脚 的外设时钟源与复用选择；spidev_test 与 spidev 决定分频/模式；按板卡：BeagleBone SPI0/SPI1。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：Lichee RV Dock 40-pin（D1，3.3V）、板载 LED/按键 GPIO 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉比对**：同页还需比对 I2C：Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）；UART：按板卡：BeagleBone UART0–UART5；CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；防止同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：PWM 调光 LED（板级 PWM 通道）、舵机 SG90（50 Hz PWM，外接 5V 共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 spi-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（BeagleBone Black（AM335x） 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | SPI TFT（spidev + GPIO DC/RST） | 开漏/推挽；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；spidev_test |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） | 上拉/下拉；Jetson 需 jetson-io.py 启用 SPI pinmux | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；spidev |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux） | 串联电阻/电平转换；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；spi-core |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） | 启动/调试避让；3.3V 电平，注意板级复用冲突 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；DT spi 节点 |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 总线终端/共地；BeagleBone SPI 需 config-pin 或 cape overlay | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；pinctrl spi 复用 |

## 命令 / 代码片段

```bash
# R03-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · SPI · NVIDIA Jetson Nano/Orin Nano
# 主题: SPI Flash/存储启动占用引脚避让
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

阅读本篇后可直接按 NVIDIA Jetson Nano/Orin Nano 的「SPI Flash/存储启动占用引脚避让」查验清单查验 I2C/SPI 排针复用引脚 与 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 引脚被其他外设占用（pinmux 冲突）。
- SPI 时钟过高或走线过长导致 CRC/数据错。
- /dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）。
- 设定边界：I2C/SPI 排针复用引脚 与 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「SPI Flash/存储启动占用引脚避让」在 I2C/SPI 排针复用引脚 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `spi-core` 的读回值。
- 任务 B：以 BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） 作交叉排查，对照 `DT spi 节点` 与 `Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: I2C/SPI 排针复用引脚
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | I2C/SPI 排针复用引脚 / BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin） 复用与电平核对 | R03-012-P348 |
| 寄存器与标志 | spidev / DT spi 节点 | 示例地址 0x42；按 BeagleBone Black SRM 读回 | R03-012-R482 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T855 |
| 错误注入与恢复 | SPI 时钟过高或走线过长导致 CRC/数据错 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-012-E794 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-012-C227 |

- 本表查验顺序：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT） → spidev → SPI 时钟过高或走线过长导致 CRC/数据错 → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-other-sbc-spi-8256；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2C 0xE8 0x3B 0x10` | SPI 命令/回读字节比对 | R03-012-V110 |
| V2 | `0x9F 0x0F 0x44 0x1F 0x2D` | SPI 命令/回读字节比对 | R03-012-V570 |
| V3 | `0x9F 0x01 0xCD 0x82 0x03` | SPI 命令/回读字节比对 | R03-012-V313 |
| V4 | `0x9F 0x08 0x4B 0xDA 0x3C` | SPI 命令/回读字节比对 | R03-012-V132 |
| V5 | `0x9F 0x06 0x99 0x72 0xF0` | SPI 命令/回读字节比对 | R03-012-V318 |
| V6 | `0x9F 0xA7 0xFA 0x15 0x0B` | SPI 命令/回读字节比对 | R03-012-V007 |
| V7 | `0x9F 0x9F 0xD6 0xF7 0x03` | SPI 命令/回读字节比对 | R03-012-V275 |
| V8 | `0x9F 0x53 0xDA 0x40 0x0B` | SPI 命令/回读字节比对 | R03-012-V031 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=42
echo 'R03-012 spi other-sbc 823937'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-other-sbc-pinout-013.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-012.md)
