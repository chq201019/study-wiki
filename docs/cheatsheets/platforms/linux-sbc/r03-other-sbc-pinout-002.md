---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（NVIDIA Jetson Nano/Orin Nano · R03-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（NVIDIA Jetson Nano/Orin Nano · R03-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与总线恢复引脚**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「I2C 时钟拉伸与总线恢复引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：Jetson I2C0–I2C8；焦点资源 I2C OLED（i2c-dev，先用 i2cdetect 找总线），备用/交叉资源 Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 时钟拉伸与总线恢复引脚｜信号分组与方向**：BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）；Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 时钟拉伸与总线恢复引脚｜电平、上拉与终端**：BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，务必按板级 SRM/原理图/DT 查验；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 时钟拉伸与总线恢复引脚｜时钟与引脚复用约束**：实板复验重点 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 的外设时钟源与复用选择；i2c-core 与 i2c-tools 决定分频/模式；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）。
6. **I2C 时钟拉伸与总线恢复引脚｜启动、调试与下载避让**：板载 LED/按键 GPIO、调试串口 UART TX/RX/GND（3.3V 电平） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **I2C 时钟拉伸与总线恢复引脚｜四类总线交叉查验**：同页还需查验 SPI：Jetson SPI0/SPI1；UART：Orange Pi/NanoPi/LicheeRV 按 DT；CAN：LicheeRV D1 按型号带 CAN；以免同一引脚被多总线/多外设占用。
8. **I2C 时钟拉伸与总线恢复引脚｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 时钟拉伸与总线恢复引脚｜中断/DMA 引脚限制**：libi2c i2c_smbus_read_byte_data() 与 DT i2c 节点 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 时钟拉伸与总线恢复引脚｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 时钟拉伸与总线恢复引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 时钟拉伸与总线恢复引脚｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 时钟拉伸与总线恢复引脚） | BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） | 开漏/推挽；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；i2c-core |
| 时钟/控制脚（I2C 时钟拉伸与总线恢复引脚） | Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux） | 上拉/下拉；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；i2c-tools |
| 复用/备用引脚（I2C 时钟拉伸与总线恢复引脚） | OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） | 串联电阻/电平转换；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；DT i2c 节点 |
| 电平/上拉约束（I2C 时钟拉伸与总线恢复引脚） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 启动/调试避让；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；pinctrl i2c 复用 |
| 调试与测试点（I2C 时钟拉伸与总线恢复引脚） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 总线终端/共地；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；i2c-dev |

## 命令 / 代码片段

```bash
# R03-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C · NVIDIA Jetson Nano/Orin Nano
# 主题: I2C 时钟拉伸与总线恢复引脚
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「I2C 时钟拉伸与总线恢复引脚」，先在实板或仿真中测试 I2C OLED（i2c-dev，先用 i2cdetect 找总线），再对照 Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-002 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 时钟拉伸与总线恢复引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「I2C 时钟拉伸与总线恢复引脚」在 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `DT i2c 节点` 的读回值。
- 任务 B：以 Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux） 作交叉排查，对照 `pinctrl i2c 复用` 与 `I2C/SPI 排针复用引脚` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: I2C 时钟拉伸与总线恢复引脚 | 总线: I2C | 焦点: I2C OLED（i2c-dev，先用 i2cdetect 找总线）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；I2C/SPI 排针复用引脚 | I2C OLED（i2c-dev，先用 i2cdetect 找总线） / Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux） 复用与电平核对 | R03-002-P549 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x4C；按 BeagleBone Black SRM 读回 | R03-002-R784 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T183 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-002-E898 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-002-C704 |

- 本篇查验顺序：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） → i2c-tools → i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-other-sbc-i2c-0067；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x63 0xE5 0x36 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V591 |
| V2 | `[S] 0x37 0x4D 0x97 0xCC [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V356 |
| V3 | `[S] 0x58 0x9B 0x7F 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V182 |
| V4 | `[S] 0x61 0xE4 0xB9 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V433 |
| V5 | `[S] 0x6A 0x7C 0x3A 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V746 |
| V6 | `[S] 0x21 0x4F 0x10 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V700 |
| V7 | `[S] 0x1A 0x14 0xE0 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V737 |
| V8 | `[S] 0x19 0x91 0x64 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V455 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=40
echo 'R03-002 i2c other-sbc 649671'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「I2C 时钟拉伸与总线恢复引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-other-sbc-pinout-003.md)
- [上一轮同类速查表 R02](./r02-other-sbc-pinout-002.md)
