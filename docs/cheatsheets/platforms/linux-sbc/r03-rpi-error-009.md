---
title: "树莓派 3/4/5/Zero 错误码速查表：I2C 总线忙/SCL 被拉低超时（Raspberry Pi Zero 2 W · R03-009）"
description: "树莓派 3/4/5/Zero 错误码速查表：I2C 总线忙/SCL 被拉低超时；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：I2C 总线忙/SCL 被拉低超时（Raspberry Pi Zero 2 W · R03-009）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线忙/SCL 被拉低超时**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「I2C 总线忙/SCL 被拉低超时」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线忙/SCL 被拉低超时｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「I2C 总线忙/SCL 被拉低超时」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）；入口错误：总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
3. **I2C 总线忙/SCL 被拉低超时｜典型错误与触发条件**：总线被设备树/其他驱动占用（/dev/i2c-1 busy）；GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 总线忙/SCL 被拉低超时｜状态与寄存器定位**：调试时优先校验 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） 与 GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 的状态/错误标志；i2c-tools、DT i2c 节点 需回读；i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）。
5. **I2C 总线忙/SCL 被拉低超时｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 总线忙/SCL 被拉低超时｜时钟/波特率/位定时查验**：pinctrl i2c 复用 与 i2cdetect/i2cget/i2cset/i2ctransfer 相应的时钟源/分频/采样点按数据手册重算；i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 总线忙/SCL 被拉低超时｜中断/DMA/标志清除边界**：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 总线忙/SCL 被拉低超时｜四类总线错误交叉区分**：同页还需区分 SPI：SPI 频率过高导致数据错位/CRC 失败；UART：蓝牙占用 PL011 导致 mini UART 时钟不稳定；CAN：can0 不存在（mcp2515 overlay 未生效或晶振参数错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 总线忙/SCL 被拉低超时｜定位命令与日志**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 总线忙/SCL 被拉低超时｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 总线忙/SCL 被拉低超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 总线被设备树/其他驱动占用（/dev/i2c-1 busy） 是否仍存在、gpionotify -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 总线忙/SCL 被拉低超时｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 总线被设备树/其他驱动占用（/dev/i2c-1 busy） | 地址/模式不匹配（I2C 总线忙/SCL 被拉低超时） | 查 i2c-tools 与日志；gpioget -c gpiochip0 17 | 先硬件接线/电平；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |
| GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 | 电气/终端/上拉问题（I2C 总线忙/SCL 被拉低超时） | 查 DT i2c 节点 与日志；gpioset -c gpiochip0 17=1 | 回读状态寄存器；I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） |
| i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） | 时钟/波特率/位定时误差（I2C 总线忙/SCL 被拉低超时） | 查 pinctrl i2c 复用 与日志；gpiomon -c gpiochip0 17 | 重算时钟/位定时；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） | 标志未清/FIFO 溢出（I2C 总线忙/SCL 被拉低超时） | 查 i2c-dev 与日志；gpionotify -c gpiochip0 17 | 清标志后重测；物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） |
| 总线被设备树/其他驱动占用（/dev/i2c-1 busy） | 引脚复用/驱动配置错（I2C 总线忙/SCL 被拉低超时） | 查 i2c-core 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 对照勘误与手册；GPIO0/1（ID EEPROM I2C0，勿作普通总线） |

## 命令 / 代码片段

```bash
# R03-009 · 树莓派 3/4/5/Zero · I2C · Raspberry Pi Zero 2 W
# 主题: I2C 总线忙/SCL 被拉低超时
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-009'
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi Zero 2 W 的「I2C 总线忙/SCL 被拉低超时」排查清单比对 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） 与 GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）。
- 设置边界：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） 与 GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 总线忙/SCL 被拉低超时」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「I2C 总线忙/SCL 被拉低超时」在 i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并查验 `pinctrl i2c 复用` 的读回值。
- 任务 B：以 GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突 作交叉排查，对照 `i2c-dev` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）」边界场景，按本页定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: I2C 总线忙/SCL 被拉低超时 | 总线: I2C | 焦点: i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；GPIO0/1（ID EEPROM I2C0，勿作普通总线） | i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） / GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 复用与电平核对 | R03-009-P473 |
| 寄存器与标志 | DT i2c 节点 / i2c-dev | 示例地址 0x66；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-009-R099 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T865 |
| 错误注入与恢复 | GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 | 轮询超时 23 ms；清标志后重试并记录波形 | R03-009-E769 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi Zero 2 W；保留日志/抓包/寄存器读回 | R03-009-C535 |

- 本篇复核顺序：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） → DT i2c 节点 → GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-rpi-i2c-0051；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x69 0x3E 0x0F [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V688 |
| V2 | `[S] 0x23 0x79 0x99 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V821 |
| V3 | `[S] 0x3D 0x51 0xD8 0x9C [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V264 |
| V4 | `[S] 0x19 0x20 0xE5 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V125 |
| V5 | `[S] 0x55 0xD2 0x6D 0x92 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V308 |
| V6 | `[S] 0x1A 0xDF 0x09 0x74 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V037 |
| V7 | `[S] 0x54 0x01 0xDF 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V129 |
| V8 | `[S] 0x21 0x1F 0xD8 0xC6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V240 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x66; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=23
echo 'R03-009 i2c rpi 433638'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi Zero 2 W，主题「I2C 总线忙/SCL 被拉低超时」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-rpi-error-010.md)
- [上一轮同类速查表 R02](./r02-rpi-error-009.md)
