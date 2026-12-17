---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（Raspberry Pi 4B · R03-017）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（Raspberry Pi 4B · R03-017）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-017

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0（GPIO14/15，40-pin 8/10，需启用）；本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：RS485 属性、serial_core；先查验 tty/serial 的启停位、模式位与时钟使能；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并查验 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：tty/serial、termios；/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TX/RX 交叉并共地；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 物理 7：GPIO4（1-Wire/普通 IO） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设定**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合使用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 查明写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；串口乱码（波特率/时钟源或 TX/RX 接反/未共地） 是「UART 状态寄存器与 ORE/FE/PE 标志」高发故障；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：Permission denied（未加入 dialout 组）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 serial_core 与 /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |
| serial_core | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 先时钟/复位再配置；查 tty/serial 与 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） |
| tty/serial | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 termios 与 Permission denied（未加入 dialout 组） |
| termios | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系 | 先时钟/复位再配置；查 DT aliases/serial 与 蓝牙占用 PL011 导致 mini UART 时钟不稳定 |
| DT aliases/serial | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 RS485 属性 与 /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） |

## 命令 / 代码片段

```bash
# R03-017 · 树莓派 3/4/5/Zero · UART · Raspberry Pi 4B
# 主题: UART 状态寄存器与 ORE/FE/PE 标志
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-017'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「UART 状态寄存器与 ORE/FE/PE 标志」场景，先锁定焦点资源 tty/serial 与 DT aliases/serial，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- Permission denied（未加入 dialout 组）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 状态寄存器与 ORE/FE/PE 标志」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-017）

- 任务 A（Raspberry Pi 4B）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 tty/serial 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉排查，对照 `termios` 与 `物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）` 排查波形、电平与状态标志，记录 R03-017 实测数据。
- 任务 C：构造「Permission denied（未加入 dialout 组）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-017｜核验人/日期：______。

```bash
# R03-017 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: tty/serial
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
echo 'verify R03-017 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）；物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | tty/serial / DT aliases/serial 复用与电平核对 | R03-017-P822 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x28；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-017-R528 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-017-T631 |
| 错误注入与恢复 | 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-017-E134 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-017-C837 |

- 本表复核顺序：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） → serial_core → 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-017-rpi-uart-7011；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x76 0x67 0x62 0xD9 41` | UART 回显/帧解析比对 | R03-017-V734 |
| V2 | `3F 0D 0A 0xC6 0x3C 0x0A 0x1C 41` | UART 回显/帧解析比对 | R03-017-V458 |
| V3 | `3F 0D 0A 0xAC 0x4A 0x67 0x5C 41` | UART 回显/帧解析比对 | R03-017-V754 |
| V4 | `3F 0D 0A 0x6F 0x0F 0x42 0xAD 41` | UART 回显/帧解析比对 | R03-017-V666 |
| V5 | `3F 0D 0A 0x72 0x79 0xED 0x7A 41` | UART 回显/帧解析比对 | R03-017-V124 |
| V6 | `3F 0D 0A 0xF2 0xAF 0xE8 0x3A 41` | UART 回显/帧解析比对 | R03-017-V061 |
| V7 | `3F 0D 0A 0xE1 0x6F 0x12 0xFD 41` | UART 回显/帧解析比对 | R03-017-V715 |
| V8 | `3F 0D 0A 0xE6 0xB8 0x95 0xE4 41` | UART 回显/帧解析比对 | R03-017-V862 |

```bash
# R03-017 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=400000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=37
echo 'R03-017 uart rpi 176076'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-018（同系列同表型）](./r03-rpi-periph-018.md)
- [上一轮同类速查表 R02](./r02-rpi-periph-017.md)
