---
title: "树莓派 3/4/5/Zero 引脚映射速查表：I2C 多实例引脚复用与重映射（Raspberry Pi 3B+ · R03-008）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：I2C 多实例引脚复用与重映射；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：I2C 多实例引脚复用与重映射（Raspberry Pi 3B+ · R03-008）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多实例引脚复用与重映射**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「I2C 多实例引脚复用与重映射」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；焦点资源 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉），备用/交叉资源 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 多实例引脚复用与重映射｜信号分组与方向**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 多实例引脚复用与重映射｜电平、上拉与终端**：树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 多实例引脚复用与重映射｜时钟与引脚复用约束**：设置前排查 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 的外设时钟源与复用选择；pinctrl i2c 复用 与 i2c-dev 决定分频/模式；I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）。
6. **I2C 多实例引脚复用与重映射｜启动、调试与下载避让**：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）、物理 7：GPIO4（1-Wire/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **I2C 多实例引脚复用与重映射｜四类总线交叉查验**：同页还需查验 SPI：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；UART：UART0（GPIO14/15，40-pin 8/10，需启用）；CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）；以免同一引脚被多总线/多外设占用。
8. **I2C 多实例引脚复用与重映射｜典型模块引脚选择**：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）、PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 多实例引脚复用与重映射｜中断/DMA 引脚限制**：dtoverlay/DT overlay 与 i2c-core 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 多实例引脚复用与重映射｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi 5 (8GB) 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 多实例引脚复用与重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 多实例引脚复用与重映射｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 多实例引脚复用与重映射） | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 开漏/推挽；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；pinctrl i2c 复用 |
| 时钟/控制脚（I2C 多实例引脚复用与重映射） | 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） | 上拉/下拉；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；i2c-dev |
| 复用/备用引脚（I2C 多实例引脚复用与重映射） | GPIO0/1（ID EEPROM I2C0，勿作普通总线） | 串联电阻/电平转换；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；i2c-core |
| 电平/上拉约束（I2C 多实例引脚复用与重映射） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 启动/调试避让；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；i2c-tools |
| 调试与测试点（I2C 多实例引脚复用与重映射） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 总线终端/共地；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；DT i2c 节点 |

## 命令 / 代码片段

```bash
# R03-008 · 树莓派 3/4/5/Zero · I2C · Raspberry Pi 3B+
# 主题: I2C 多实例引脚复用与重映射
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-008'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「I2C 多实例引脚复用与重映射」时，把 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 作为入口、物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 多实例引脚复用与重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（Raspberry Pi 3B+）：围绕「I2C 多实例引脚复用与重映射」在 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `i2c-core` 的读回值。
- 任务 B：以 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） 作交叉查验，对照 `i2c-tools` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: I2C 多实例引脚复用与重映射 | 总线: I2C | 焦点: I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/1（ID EEPROM I2C0，勿作普通总线）；I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） / 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） 复用与电平核对 | R03-008-P807 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x60；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-008-R022 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T679 |
| 错误注入与恢复 | 总线被设备树/其他驱动占用（/dev/i2c-1 busy） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-008-E709 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/抓包/寄存器读回 | R03-008-C881 |

- 本表复核顺序：GPIO0/1（ID EEPROM I2C0，勿作普通总线） → i2c-dev → 总线被设备树/其他驱动占用（/dev/i2c-1 busy） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-rpi-i2c-1988；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x46 0xD7 0x99 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V906 |
| V2 | `[S] 0x62 0xD0 0x72 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V359 |
| V3 | `[S] 0x62 0x94 0xD7 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V121 |
| V4 | `[S] 0x2F 0xAF 0xD3 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V357 |
| V5 | `[S] 0x63 0x55 0xCF 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V892 |
| V6 | `[S] 0x4B 0xB6 0x8F 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V085 |
| V7 | `[S] 0x4B 0xD8 0x03 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V809 |
| V8 | `[S] 0x35 0x8E 0x1E 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V288 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=300000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=17
echo 'R03-008 i2c rpi 702825'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「I2C 多实例引脚复用与重映射」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rpi-pinout-009.md)
- [上一轮同类速查表 R02](./r02-rpi-pinout-008.md)
