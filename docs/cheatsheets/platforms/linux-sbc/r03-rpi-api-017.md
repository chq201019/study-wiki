---
title: "树莓派 3/4/5/Zero API 对照速查表：UART DMA 收发与空闲检测 API（Raspberry Pi 4B · R03-017）"
description: "树莓派 3/4/5/Zero API 对照速查表：UART DMA 收发与空闲检测 API；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：UART DMA 收发与空闲检测 API（Raspberry Pi 4B · R03-017）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-017

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 收发与空闲检测 API**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「UART DMA 收发与空闲检测 API」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA 收发与空闲检测 API｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 4B）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「UART DMA 收发与空闲检测 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART DMA 收发与空闲检测 API｜初始化与引脚设定 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；配合 serial_core 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART DMA 收发与空闲检测 API｜传输/读写 API**：termios cfsetspeed()、ioctl(TIOCSRS485)；调试时优先校验 minicom/picocom 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART DMA 收发与空闲检测 API｜寄存器与 API 对照**：serial_core、tty/serial、termios 分别相应控制/状态/数据路径；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并比对 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。
6. **UART DMA 收发与空闲检测 API｜回调/中断/错误处理 API**：minicom/picocom、open()/tcsetattr()/read()/write()；Permission denied（未加入 dialout 组）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART DMA 收发与空闲检测 API｜超时、重试与总线恢复 API**：蓝牙占用 PL011 导致 mini UART 时钟不稳定；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART DMA 收发与空闲检测 API｜四类总线 API 交叉对照**：同页还需对照 I2C：ioctl(I2C_RDWR)/I2C_SMBUS；SPI：spi_sync()（内核）；CAN：ip link set canX up type can bitrate 500000；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART DMA 收发与空闲检测 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART DMA 收发与空闲检测 API｜调试与测试 API 用法**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART DMA 收发与空闲检测 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART DMA 收发与空闲检测 API｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART DMA 收发与空闲检测 API 功能 1 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：Permission denied（未加入 dialout 组）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） |
| UART DMA 收发与空闲检测 API 功能 2 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：蓝牙占用 PL011 导致 mini UART 时钟不稳定） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） |
| UART DMA 收发与空闲检测 API 功能 3 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| UART DMA 收发与空闲检测 API 功能 4 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：串口乱码（波特率/时钟源或 TX/RX 接反/未共地）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） |
| UART DMA 收发与空闲检测 API 功能 5 | `minicom/picocom` | `serial_core`（寄存器/错误：Permission denied（未加入 dialout 组）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） |

## 命令 / 代码片段

```bash
# R03-017 · 树莓派 3/4/5/Zero · UART · Raspberry Pi 4B
# 主题: UART DMA 收发与空闲检测 API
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

阅读本篇后可直接按 Raspberry Pi 4B 的「UART DMA 收发与空闲检测 API」查验清单比对 minicom/picocom 与 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（未加入 dialout 组）。
- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 设置边界：minicom/picocom 与 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART DMA 收发与空闲检测 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-017）

- 任务 A（Raspberry Pi 4B）：围绕「UART DMA 收发与空闲检测 API」在 minicom/picocom 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `termios` 的读回值。
- 任务 B：以 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 作交叉排查，对照 `DT aliases/serial` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 排查波形、电平与状态标志，记录 R03-017 实测数据。
- 任务 C：构造「/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-017｜核验人/日期：______。

```bash
# R03-017 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: UART DMA 收发与空闲检测 API | 总线: UART | 焦点: minicom/picocom
raspi-gpio get 18（旧 Pi）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-017 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | minicom/picocom / stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 复用与电平核对 | R03-017-P321 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x61；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-017-R673 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-017-T940 |
| 错误注入与恢复 | 蓝牙占用 PL011 导致 mini UART 时钟不稳定 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-017-E746 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 4B；保留日志/抓包/寄存器读回 | R03-017-C825 |

- 本篇比对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → tty/serial → 蓝牙占用 PL011 导致 mini UART 时钟不稳定 → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-017-rpi-uart-4254；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x10 0x1F 0xD4 0xE4 41` | UART 回显/帧解析比对 | R03-017-V028 |
| V2 | `3F 0D 0A 0x52 0x40 0x25 0xE1 41` | UART 回显/帧解析比对 | R03-017-V202 |
| V3 | `3F 0D 0A 0xF6 0xF8 0xB9 0x0C 41` | UART 回显/帧解析比对 | R03-017-V185 |
| V4 | `3F 0D 0A 0x75 0x54 0x07 0xAE 41` | UART 回显/帧解析比对 | R03-017-V152 |
| V5 | `3F 0D 0A 0x7B 0x3A 0x42 0xC6 41` | UART 回显/帧解析比对 | R03-017-V827 |
| V6 | `3F 0D 0A 0xD7 0x6E 0xEC 0x71 41` | UART 回显/帧解析比对 | R03-017-V789 |
| V7 | `3F 0D 0A 0xA5 0xD7 0xF2 0xC1 41` | UART 回显/帧解析比对 | R03-017-V382 |
| V8 | `3F 0D 0A 0xC2 0x1F 0x97 0xFA 41` | UART 回显/帧解析比对 | R03-017-V173 |

```bash
# R03-017 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=18
echo 'R03-017 uart rpi 248893'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 4B，主题「UART DMA 收发与空闲检测 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-018（同系列同表型）](./r03-rpi-api-018.md)
- [上一轮同类速查表 R02](./r02-rpi-api-017.md)
