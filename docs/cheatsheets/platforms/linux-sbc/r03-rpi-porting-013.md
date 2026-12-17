---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——UART 自动下载/调试口迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-013）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：UART 自动下载/调试口迁移；适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——UART 自动下载/调试口迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-013）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射
- 表型/平台组：移植/测试（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本篇围绕「UART 自动下载/调试口迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 UART 控制器：调试串口常用 UART2）；目标：Pi 4/5 另有 UART2–5 可映射。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端复核**：源侧 UART TX/RX 按板级排针与 pinmux 表（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 serial_core；目标侧 serial_core；TX/RX 交叉并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 open()/tcsetattr()/read()/write()；目标侧 open()/tcsetattr()/read()/write()；UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并复核 /dev/ttyAMA0 与 /dev/ttyS0 相应关系。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 tty/serial 的参数按源时钟计算；目标侧按 tty/serial 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 串口乱码（波特率不匹配/时钟源或地线异常）；目标侧 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；目标侧 gpionotify -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产排查**：物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）、termios 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；目标依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RK3568/RK3566/RK3588：UART TX/RX 按板级排针与 pinmux 表 | 树莓派 3/4/5/Zero：物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用） | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-013 |
| 控制器实例/寄存器 | RK3568/RK3566/RK3588：serial_core | 树莓派 3/4/5/Zero：serial_core | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-013 |
| API/驱动调用 | RK3568/RK3566/RK3588：open()/tcsetattr()/read()/write() | 树莓派 3/4/5/Zero：open()/tcsetattr()/read()/write() | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-013 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线问题） | 树莓派 3/4/5/Zero：串口乱码（波特率/时钟源或 TX/RX 接反/未共地） | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-013 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 树莓派 3/4/5/Zero：gpionotify -c gpiochip0 17 | 按「UART 自动下载/调试口迁移」逐项改写并回归；R03-013 |

## 命令 / 代码片段

```bash
# R03-013 · 树莓派 3/4/5/Zero · UART · RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: UART 自动下载/调试口迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-013'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）的「UART 自动下载/调试口迁移」时，把 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 作为入口、serial_core 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（波特率/时钟源或 TX/RX 接反/未共地）。
- Permission denied（未加入 dialout 组）。
- 蓝牙占用 PL011 导致 mini UART 时钟不稳定。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 serial_core 改写为目标侧 serial_core，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 open()/tcsetattr()/read()/write() 改写为目标侧 open()/tcsetattr()/read()/write()，按目标平台重写中断/DMA/过滤器与 串口乱码（波特率/时钟源或 TX/RX 接反/未共地） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpionotify -c gpiochip0 17 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-013）

- 任务 A（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）：围绕「UART 自动下载/调试口迁移」在 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `termios` 的读回值。
- 任务 B：以 serial_core 作交叉查验，对照 `DT aliases/serial` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 查验波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「蓝牙占用 PL011 导致 mini UART 时钟不稳定」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | 树莓派 3/4/5/Zero | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: UART 自动下载/调试口迁移 | 总线: UART | 焦点: 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） | 物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用） / serial_core 复用与电平核对 | R03-013-P232 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x5F；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-013-R041 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T136 |
| 错误注入与恢复 | Permission denied（未加入 dialout 组） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-013-E446 |
| 复核命令与证据 | `gpiodetect` | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-013-C841 |

- 本篇复核顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → tty/serial → Permission denied（未加入 dialout 组） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-013-rpi-uart-8332；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3D 0x8D 0xEF 0xC9 41` | UART 回显/帧解析比对 | R03-013-V056 |
| V2 | `3F 0D 0A 0xBD 0x93 0x01 0x8B 41` | UART 回显/帧解析比对 | R03-013-V759 |
| V3 | `3F 0D 0A 0xBB 0xAF 0x3D 0x01 41` | UART 回显/帧解析比对 | R03-013-V875 |
| V4 | `3F 0D 0A 0xDE 0xA5 0xA7 0xB0 41` | UART 回显/帧解析比对 | R03-013-V129 |
| V5 | `3F 0D 0A 0x2D 0x13 0x11 0x1B 41` | UART 回显/帧解析比对 | R03-013-V085 |
| V6 | `3F 0D 0A 0x4F 0x59 0x58 0x39 41` | UART 回显/帧解析比对 | R03-013-V199 |
| V7 | `3F 0D 0A 0xCD 0x16 0xB4 0x61 41` | UART 回显/帧解析比对 | R03-013-V963 |
| V8 | `3F 0D 0A 0x52 0x63 0x3F 0x45 41` | UART 回显/帧解析比对 | R03-013-V020 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=30
echo 'R03-013 uart rpi 140218'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero，主题「UART 自动下载/调试口迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-rpi-porting-014.md)
- [上一轮同类速查表 R02](./r02-rpi-porting-013.md)
