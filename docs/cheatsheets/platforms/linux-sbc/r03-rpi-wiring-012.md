---
title: "树莓派 3/4/5/Zero 模块接线速查表：UART 隔离串口与浪涌保护（Raspberry Pi 4B · R03-012）"
description: "树莓派 3/4/5/Zero 模块接线速查表：UART 隔离串口与浪涌保护；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：UART 隔离串口与浪涌保护（Raspberry Pi 4B · R03-012）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离串口与浪涌保护**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART 隔离串口与浪涌保护」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 4B）接「UART 隔离串口与浪涌保护」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；Pi 4/5 另有 UART2–5 可映射；信号线以 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 与 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 为候选。
3. **UART 隔离串口与浪涌保护｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART 隔离串口与浪涌保护｜信号线与上拉/终端**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；TX/RX 交叉并共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 隔离串口与浪涌保护｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 隔离串口与浪涌保护｜四类总线接线交叉查验**：同页还需查验 I2C：GPIO0/1（ID EEPROM I2C0，勿作普通总线）；SPI：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；CAN：SPI TFT（GPIO10/9/11/8/7）；以免同一排针/跳帽并占用或电平冲突。
7. **UART 隔离串口与浪涌保护｜典型模块接线示例**：低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿）、旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 隔离串口与浪涌保护｜驱动设置与软件配合**：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 与 tty/serial 配合设置引脚方向/开漏/上下拉/波特率/模式；蓝牙占用 PL011 导致 mini UART 时钟不稳定 出现时先断线量电平，再查寄存器与日志。
9. **UART 隔离串口与浪涌保护｜时钟/终端/走线约束**：UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并查验 /dev/ttyAMA0 与 /dev/ttyS0 相应关系；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 隔离串口与浪涌保护｜多模块冲突规划**：并运用 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 与 舵机 SG90（GPIO18 硬件 PWM 50 Hz） 时列出各自占用引脚/地址/片选/总线实例；比对 termios 冲突并分配独立 CS/中断/电源使能。
11. **UART 隔离串口与浪涌保护｜测量、抓包与复用复核**：用 raspi-gpio get 18（旧 Pi） 校验设置，用示波器/逻辑分析仪看 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 隔离串口与浪涌保护｜来源与核验边界**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 模块供电/共地：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | UART0（GPIO14/15，40-pin 8/10，需启用）；3.3V/5V 电平核对 | 先断电量线再上电；蓝牙占用 PL011 导致 mini UART 时钟不稳定 |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 主信号线：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | Pi 4/5 另有 UART2–5 可映射；4.7k 上拉 | 先断电量线再上电；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 时钟/控制线：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | UART0（GPIO14/15，40-pin 8/10，需启用）；120Ω 终端 | 先断电量线再上电；串口乱码（波特率/时钟源或 TX/RX 接反/未共地） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 上拉/终端/保护：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | Pi 4/5 另有 UART2–5 可映射；串联电阻/ESD 保护 | 先断电量线再上电；Permission denied（未加入 dialout 组） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 测量与抓包点：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | UART0（GPIO14/15，40-pin 8/10，需启用）；独立供电共地 | 先断电量线再上电；蓝牙占用 PL011 导致 mini UART 时钟不稳定 |

## 命令 / 代码片段

```bash
# R03-012 · 树莓派 3/4/5/Zero · UART · Raspberry Pi 4B
# 主题: UART 隔离串口与浪涌保护
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「UART 隔离串口与浪涌保护」，先在实板或仿真中复验 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用），再对照 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- 复现边界：R03-012 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 隔离串口与浪涌保护」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Raspberry Pi 4B）：围绕「UART 隔离串口与浪涌保护」在 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `DT aliases/serial` 的读回值。
- 任务 B：以 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 作交叉查验，对照 `RS485 属性` 与 `物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟源或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: UART 隔离串口与浪涌保护 | 总线: UART | 焦点: 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） / 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） 复用与电平核对 | R03-012-P026 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x10；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-012-R503 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T590 |
| 错误注入与恢复 | /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-012-E816 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-012-C931 |

- 本表比对顺序：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） → termios → /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rpi-uart-1676；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1F 0xED 0xE7 0x63 41` | UART 回显/帧解析比对 | R03-012-V223 |
| V2 | `3F 0D 0A 0x66 0x78 0xF8 0x20 41` | UART 回显/帧解析比对 | R03-012-V138 |
| V3 | `3F 0D 0A 0x6B 0x13 0x29 0xEE 41` | UART 回显/帧解析比对 | R03-012-V376 |
| V4 | `3F 0D 0A 0xD0 0x34 0xBD 0x6F 41` | UART 回显/帧解析比对 | R03-012-V648 |
| V5 | `3F 0D 0A 0x4D 0xEB 0xF7 0x90 41` | UART 回显/帧解析比对 | R03-012-V167 |
| V6 | `3F 0D 0A 0x4D 0x55 0xB2 0x59 41` | UART 回显/帧解析比对 | R03-012-V359 |
| V7 | `3F 0D 0A 0xEC 0x4D 0xCC 0x50 41` | UART 回显/帧解析比对 | R03-012-V671 |
| V8 | `3F 0D 0A 0xE1 0x78 0x13 0x40 41` | UART 回显/帧解析比对 | R03-012-V682 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=300000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=41
echo 'R03-012 uart rpi 305111'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「UART 隔离串口与浪涌保护」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-rpi-wiring-013.md)
- [上一轮同类速查表 R02](./r02-rpi-wiring-012.md)
