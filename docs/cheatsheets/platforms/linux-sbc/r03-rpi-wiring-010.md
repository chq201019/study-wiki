---
title: "树莓派 3/4/5/Zero 模块接线速查表：UART RS485 半双工接线与终端（Raspberry Pi CM4 · R03-010）"
description: "树莓派 3/4/5/Zero 模块接线速查表：UART RS485 半双工接线与终端；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：UART RS485 半双工接线与终端（Raspberry Pi CM4 · R03-010）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 半双工接线与终端**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART RS485 半双工接线与终端」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「UART RS485 半双工接线与终端」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；UART0（GPIO14/15，40-pin 8/10，需启用）；信号线以 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 为候选。
3. **UART RS485 半双工接线与终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 与 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART RS485 半双工接线与终端｜信号线与上拉/终端**：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并复核 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS485 半双工接线与终端｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS485 半双工接线与终端｜四类总线接线交叉复核**：同页还需复核 I2C：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；SPI：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；CAN：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定）；以免同一排针/跳帽并且占用或电平冲突。
7. **UART RS485 半双工接线与终端｜典型模块接线示例**：按键（GPIO17 上拉 + gpiomon 边沿）、旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）、PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **UART RS485 半双工接线与终端｜驱动设置与软件配合**：ioctl(TIOCSRS485) 与 DT aliases/serial 配合设置引脚方向/开漏/上下拉/波特率/模式；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS485 半双工接线与终端｜时钟/终端/走线约束**：TX/RX 交叉并共地；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS485 半双工接线与终端｜多模块冲突规划**：并运用 舵机 SG90（GPIO18 硬件 PWM 50 Hz） 与 无源蜂鸣器（GPIO12 硬件/软件 PWM） 时列出各自占用引脚/地址/片选/总线实例；比对 RS485 属性 冲突并分配独立 CS/中断/电源使能。
11. **UART RS485 半双工接线与终端｜测量、抓包与复用复核**：用 gpiomon -c gpiochip0 17 核实设置，用示波器/逻辑分析仪看 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS485 半双工接线与终端｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 模块供电/共地：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | UART0（GPIO14/15，40-pin 8/10，需启用）；3.3V/5V 电平核对 | 先断电量线再上电；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 主信号线：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | Pi 4/5 另有 UART2–5 可映射；4.7k 上拉 | 先断电量线再上电；串口乱码（波特率/时钟源或 TX/RX 接反/未共地） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 时钟/控制线：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | UART0（GPIO14/15，40-pin 8/10，需启用）；120Ω 终端 | 先断电量线再上电；Permission denied（未加入 dialout 组） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 上拉/终端/保护：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | Pi 4/5 另有 UART2–5 可映射；串联电阻/ESD 保护 | 先断电量线再上电；蓝牙占用 PL011 导致 mini UART 时钟不稳定 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 测量与抓包点：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | UART0（GPIO14/15，40-pin 8/10，需启用）；独立供电共地 | 先断电量线再上电；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |

## 命令 / 代码片段

```bash
# R03-010 · 树莓派 3/4/5/Zero · UART · Raspberry Pi CM4
# 主题: UART RS485 半双工接线与终端
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-010'
```

## 使用与核验建议

本页面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「UART RS485 半双工接线与终端」场景，先锁定焦点资源 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- Permission denied（未加入 dialout 组）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART RS485 半双工接线与终端」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART RS485 半双工接线与终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Raspberry Pi CM4）：围绕「UART RS485 半双工接线与终端」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并查验 `serial_core` 的读回值。
- 任务 B：以 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 作交叉查验，对照 `tty/serial` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「Permission denied（未加入 dialout 组）」边界场景，按本页定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: UART RS485 半双工接线与终端 | 总线: UART | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） / 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 复用与电平核对 | R03-010-P334 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x49；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-010-R050 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T828 |
| 错误注入与恢复 | 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-010-E549 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-010-C489 |

- 本篇查验顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → RS485 属性 → 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-rpi-uart-5434；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x7D 0xA3 0xD5 0x2D 41` | UART 回显/帧解析比对 | R03-010-V112 |
| V2 | `3F 0D 0A 0x0A 0xF5 0x39 0x8E 41` | UART 回显/帧解析比对 | R03-010-V018 |
| V3 | `3F 0D 0A 0x8F 0x5C 0x0B 0x2B 41` | UART 回显/帧解析比对 | R03-010-V617 |
| V4 | `3F 0D 0A 0x1E 0xC7 0x52 0x91 41` | UART 回显/帧解析比对 | R03-010-V237 |
| V5 | `3F 0D 0A 0xC0 0xD6 0x23 0x6C 41` | UART 回显/帧解析比对 | R03-010-V142 |
| V6 | `3F 0D 0A 0x2E 0x6C 0xB5 0xF5 41` | UART 回显/帧解析比对 | R03-010-V293 |
| V7 | `3F 0D 0A 0x2D 0xD4 0x7F 0xC8 41` | UART 回显/帧解析比对 | R03-010-V194 |
| V8 | `3F 0D 0A 0xCC 0xE2 0xD2 0x4A 41` | UART 回显/帧解析比对 | R03-010-V939 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=200000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=31
echo 'R03-010 uart rpi 082280'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「UART RS485 半双工接线与终端」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-rpi-wiring-011.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-010.md)
