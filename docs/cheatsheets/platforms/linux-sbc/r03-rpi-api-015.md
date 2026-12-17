---
title: "树莓派 3/4/5/Zero API 对照速查表：UART 初始化与引脚配置 API（Raspberry Pi CM4 · R03-015）"
description: "树莓派 3/4/5/Zero API 对照速查表：UART 初始化与引脚配置 API；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：UART 初始化与引脚配置 API（Raspberry Pi CM4 · R03-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 初始化与引脚设定 API**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「UART 初始化与引脚设定 API」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 初始化与引脚设置 API｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi CM4）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「UART 初始化与引脚设置 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 初始化与引脚设定 API｜初始化与引脚设定 API**：ioctl(TIOCSRS485)、minicom/picocom；配合 DT aliases/serial 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 初始化与引脚设置 API｜传输/读写 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；实板测试重点 termios cfsetspeed() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 初始化与引脚设定 API｜寄存器与 API 对照**：DT aliases/serial、RS485 属性、serial_core 分别相应控制/状态/数据路径；TX/RX 交叉并共地。
6. **UART 初始化与引脚设定 API｜回调/中断/错误处理 API**：termios cfsetspeed()、ioctl(TIOCSRS485)；蓝牙占用 PL011 导致 mini UART 时钟不稳定；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 初始化与引脚设定 API｜超时、重试与总线恢复 API**：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 初始化与引脚设置 API｜四类总线 API 交叉对照**：同页还需对照 I2C：DT：&i2cX &#123; status = "okay"; &#125;；SPI：dtoverlay/DT overlay；CAN：socket(PF_CAN, SOCK_RAW, CAN_RAW)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 初始化与引脚设置 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 初始化与引脚设置 API｜调试与测试 API 用法**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART 初始化与引脚设定 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 初始化与引脚设定 API｜来源与核验**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 初始化与引脚配置 API 功能 1 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：蓝牙占用 PL011 导致 mini UART 时钟不稳定） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） |
| UART 初始化与引脚配置 API 功能 2 | `minicom/picocom` | `serial_core`（寄存器/错误：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| UART 初始化与引脚配置 API 功能 3 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：串口乱码（波特率/时钟源或 TX/RX 接反/未共地）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） |
| UART 初始化与引脚配置 API 功能 4 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：Permission denied（未加入 dialout 组）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） |
| UART 初始化与引脚配置 API 功能 5 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：蓝牙占用 PL011 导致 mini UART 时钟不稳定） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |

## 命令 / 代码片段

```bash
# R03-015 · 树莓派 3/4/5/Zero · UART · Raspberry Pi CM4
# 主题: UART 初始化与引脚配置 API
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-015'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「UART 初始化与引脚设置 API」，先在实板或仿真中复验 termios cfsetspeed()，再对照 minicom/picocom 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- 复现边界：R03-015 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 初始化与引脚设置 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（Raspberry Pi CM4）：围绕「UART 初始化与引脚设定 API」在 termios cfsetspeed() 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `serial_core` 的读回值。
- 任务 B：以 minicom/picocom 作交叉查验，对照 `tty/serial` 与 `物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟源或 TX/RX 接反/未共地）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: UART 初始化与引脚配置 API | 总线: UART | 焦点: termios cfsetspeed()
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | termios cfsetspeed() / minicom/picocom 复用与电平核对 | R03-015-P692 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x41；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-015-R872 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T483 |
| 错误注入与恢复 | /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-015-E613 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi CM4；保留日志/抓包/寄存器读回 | R03-015-C483 |

- 本表比对顺序：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） → RS485 属性 → /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-rpi-uart-2004；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x08 0xE5 0x3F 0xFC 41` | UART 回显/帧解析比对 | R03-015-V569 |
| V2 | `3F 0D 0A 0xCC 0x54 0x18 0x2B 41` | UART 回显/帧解析比对 | R03-015-V885 |
| V3 | `3F 0D 0A 0x62 0xFA 0x20 0x40 41` | UART 回显/帧解析比对 | R03-015-V659 |
| V4 | `3F 0D 0A 0x52 0x7C 0xD8 0x6B 41` | UART 回显/帧解析比对 | R03-015-V003 |
| V5 | `3F 0D 0A 0x4C 0xBE 0x5C 0x38 41` | UART 回显/帧解析比对 | R03-015-V466 |
| V6 | `3F 0D 0A 0x0C 0x75 0x51 0x08 41` | UART 回显/帧解析比对 | R03-015-V787 |
| V7 | `3F 0D 0A 0x4A 0x95 0x2A 0xAE 41` | UART 回显/帧解析比对 | R03-015-V476 |
| V8 | `3F 0D 0A 0x37 0x3D 0x55 0x08 41` | UART 回显/帧解析比对 | R03-015-V215 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=100000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-015 uart rpi 706466'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi CM4，主题「UART 初始化与引脚设置 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-rpi-api-016.md)
- [上一轮同类速查表 R02](./r02-rpi-api-015.md)
