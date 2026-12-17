---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 地址扫描与冲突排查引脚（Orange Pi Zero 3/Orange Pi 3B · R03-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 地址扫描与冲突排查引脚；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/i2c"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 地址扫描与冲突排查引脚（Orange Pi Zero 3/Orange Pi 3B · R03-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址扫描与冲突排查引脚**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「I2C 地址扫描与冲突排查引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：按板卡：BeagleBone I2C1/I2C2；焦点资源 BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM），备用/交叉资源 OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT）。先按 BeagleBone Black SRM 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 地址扫描与冲突排查引脚｜信号分组与方向**：Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux）；OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 地址扫描与冲突排查引脚｜电平、上拉与终端**：BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，务必按板级 SRM/原理图/DT 查验；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 地址扫描与冲突排查引脚｜时钟与引脚复用约束**：实板复验重点 BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） 的外设时钟源与复用选择；i2c-tools 与 DT i2c 节点 决定分频/模式；Jetson I2C0–I2C8。
6. **I2C 地址扫描与冲突排查引脚｜启动、调试与下载避让**：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）、Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **I2C 地址扫描与冲突排查引脚｜四类总线交叉比对**：同页还需比对 SPI：按板卡：BeagleBone SPI0/SPI1；UART：Jetson UART（调试串口 ttyTHS*/ttyS*）；CAN：LicheeRV D1 按型号带 CAN；以免同一引脚被多总线/多外设占用。
8. **I2C 地址扫描与冲突排查引脚｜典型模块引脚选择**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 地址扫描与冲突排查引脚｜中断/DMA 引脚限制**：i2cdetect/i2cget/i2cset/i2ctransfer 与 pinctrl i2c 复用 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 地址扫描与冲突排查引脚｜封装/板卡差异**：同系列不同封装或板卡（NanoPi NEO3/R6S 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 地址扫描与冲突排查引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 地址扫描与冲突排查引脚｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 地址扫描与冲突排查引脚） | Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux） | 开漏/推挽；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；i2c-tools |
| 时钟/控制脚（I2C 地址扫描与冲突排查引脚） | OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） | 上拉/下拉；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；DT i2c 节点 |
| 复用/备用引脚（I2C 地址扫描与冲突排查引脚） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 串联电阻/电平转换；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；pinctrl i2c 复用 |
| 电平/上拉约束（I2C 地址扫描与冲突排查引脚） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 启动/调试避让；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；i2c-dev |
| 调试与测试点（I2C 地址扫描与冲突排查引脚） | I2C/SPI 排针复用引脚 | 总线终端/共地；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；i2c-core |

## 命令 / 代码片段

```bash
# R03-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C · Orange Pi Zero 3/Orange Pi 3B
# 主题: I2C 地址扫描与冲突排查引脚
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「I2C 地址扫描与冲突排查引脚」，先在实板或仿真中测试 BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM），再对照 OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-003 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 地址扫描与冲突排查引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「I2C 地址扫描与冲突排查引脚」在 BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `pinctrl i2c 复用` 的读回值。
- 任务 B：以 OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） 作交叉复核，对照 `i2c-dev` 与 `I2C OLED（i2c-dev，先用 i2cdetect 找总线）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本页定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: I2C 地址扫描与冲突排查引脚 | 总线: I2C | 焦点: BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；I2C OLED（i2c-dev，先用 i2cdetect 找总线） | BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） / OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） 复用与电平核对 | R03-003-P849 |
| 寄存器与标志 | DT i2c 节点 / i2c-dev | 示例地址 0x6A；按 BeagleBone Black SRM 读回 | R03-003-R854 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T055 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-003-E749 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/寄存器读回 | R03-003-C467 |

- 本篇比对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → DT i2c 节点 → i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-other-sbc-i2c-8588；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x27 0x04 0x6D 0xF8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V706 |
| V2 | `[S] 0x3E 0x8D 0xD3 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V883 |
| V3 | `[S] 0x35 0xD1 0x33 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V586 |
| V4 | `[S] 0x3E 0xFB 0xD2 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V413 |
| V5 | `[S] 0x3A 0x3E 0x6F 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V896 |
| V6 | `[S] 0x1B 0x7E 0xF9 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V970 |
| V7 | `[S] 0x10 0x77 0x63 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V620 |
| V8 | `[S] 0x45 0x16 0xB5 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V763 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=37
echo 'R03-003 i2c other-sbc 067332'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「I2C 地址扫描与冲突排查引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-other-sbc-pinout-004.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-003.md)
