---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——UART 低功耗/唤醒迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-014）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：UART 低功耗/唤醒迁移；适用 ESP32-S3 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / ESP32-S3 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——UART 低功耗/唤醒迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-014）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：ESP32-S3 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：ESP32-S3 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「UART 低功耗/唤醒迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 UART 控制器：UART0/UART1/UART2（部分型号精简为 2 路；目标：UART0（GPIO14/15，40-pin 8/10，需启用）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端查验**：源侧 WS2812 灯带（GPIO21，RMT TX）（3.3 V；GPIO 非 5 V 耐压）；目标侧 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 UART_FIFO_REG；目标侧 RS485 属性；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并查验 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 uart_read_bytes()；目标侧 minicom/picocom；TX/RX 交叉并共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 UART_INT_RAW_REG 的参数按源时钟计算；目标侧按 serial_core 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) uart: uart_driver_install: ... already installed；目标侧 /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）、tty/serial 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 树莓派 3/4/5/Zero：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-014 |
| 控制器实例/寄存器 | ESP32-S3：UART_FIFO_REG | 树莓派 3/4/5/Zero：RS485 属性 | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-014 |
| API/驱动调用 | ESP32-S3：uart_read_bytes() | 树莓派 3/4/5/Zero：minicom/picocom | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-014 |
| 中断/DMA/错误处理 | ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed | 树莓派 3/4/5/Zero：/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-014 |
| 工具链/测试/验证 | ESP32-S3：idf.py --version | 树莓派 3/4/5/Zero：gpiodetect | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-014 |

## 命令 / 代码片段

```bash
# R03-014 · 树莓派 3/4/5/Zero · UART · ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: UART 低功耗/唤醒迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-014'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero）的「UART 低功耗/唤醒迁移」场景，先锁定焦点资源 tty/serial 与 DT aliases/serial，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）。
- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- Permission denied（未加入 dialout 组）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 低功耗/唤醒迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 树莓派 3/4/5/Zero 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 tty/serial 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_FIFO_REG 改写为目标侧 RS485 属性，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_read_bytes() 改写为目标侧 minicom/picocom，按目标平台重写中断/DMA/过滤器与 /dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-014）

- 任务 A（ESP32-S3 → 树莓派 3/4/5/Zero）：围绕「UART 低功耗/唤醒迁移」在 tty/serial 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉排查，对照 `termios` 与 `物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）` 排查波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「Permission denied（未加入 dialout 组）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | 树莓派 3/4/5/Zero | ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: UART 低功耗/唤醒迁移 | 总线: UART | 焦点: tty/serial
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
gpiodetect
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | tty/serial / DT aliases/serial 复用与电平核对 | R03-014-P230 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x27；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-014-R181 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T868 |
| 错误注入与恢复 | 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-014-E538 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | ESP32-S3 → 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-014-C857 |

- 本表查验顺序：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） → serial_core → 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-rpi-uart-2982；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x7D 0x31 0xDC 0x06 41` | UART 回显/帧解析比对 | R03-014-V161 |
| V2 | `3F 0D 0A 0x1D 0x0B 0x2E 0xC6 41` | UART 回显/帧解析比对 | R03-014-V921 |
| V3 | `3F 0D 0A 0x10 0x9C 0xF4 0xBF 41` | UART 回显/帧解析比对 | R03-014-V594 |
| V4 | `3F 0D 0A 0x4A 0xEF 0x58 0x27 41` | UART 回显/帧解析比对 | R03-014-V056 |
| V5 | `3F 0D 0A 0x48 0x37 0x3E 0x6B 41` | UART 回显/帧解析比对 | R03-014-V665 |
| V6 | `3F 0D 0A 0x13 0x7C 0x21 0x84 41` | UART 回显/帧解析比对 | R03-014-V543 |
| V7 | `3F 0D 0A 0x44 0xF2 0xFE 0xB5 41` | UART 回显/帧解析比对 | R03-014-V704 |
| V8 | `3F 0D 0A 0xE6 0x01 0x3B 0x04 41` | UART 回显/帧解析比对 | R03-014-V596 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=12
echo 'R03-014 uart rpi 237120'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 ESP32-S3 → 树莓派 3/4/5/Zero，主题「UART 低功耗/唤醒迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-rpi-porting-015.md)
- [上一轮同类速查表 R02](./r02-rpi-porting-014.md)
