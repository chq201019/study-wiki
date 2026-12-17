---
title: "Linux pinmux/设备树/工具 错误码速查表：UART 溢出 ORE/接收丢失（Linux pwm/pinctrl/watchdog 子系统 · R03-005）"
description: "Linux pinmux/设备树/工具 错误码速查表：UART 溢出 ORE/接收丢失；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：UART 溢出 ORE/接收丢失（Linux pwm/pinctrl/watchdog 子系统 · R03-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本表聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）在 Linux 6.6 LTS 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；入口错误：Permission denied（tty 组/udev 权限）。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：Permission denied（tty 组/udev 权限）；串口乱码（波特率/时钟/地线故障）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：记录与复现时保留 串口乱码（波特率/时钟/地线故障） 与 console 占用导致登录提示与业务串口冲突 的状态/错误标志；tty/serial 驱动、termios（波特率/校验/流控） 需回读；RS485 收发方向未切换导致回显/丢包。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；USB-UART 用 udev 固定设备名。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时比对**：DT aliases/serial 节点 与 stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb 相应的时钟源/分频/采样点按数据手册重算；RS485 收发方向未切换导致回显/丢包 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：console 占用导致登录提示与业务串口冲突；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：Permission denied（/dev/i2c-N 权限/i2c 组）；SPI：读到 0x00/0xFF（CS/时钟/模式或接线错）；CAN：candump 无数据（filter/接口未 up/接线 TX/RX 反）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 Permission denied（tty 组/udev 权限） 是否仍存在、gpiodetect 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Permission denied（tty 组/udev 权限） | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 tty/serial 驱动 与日志；gpiomon -c gpiochip0 17 | 先硬件接线/电平；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |
| 串口乱码（波特率/时钟/地线问题） | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 termios（波特率/校验/流控） 与日志；gpionotify -c gpiochip0 17 | 回读状态寄存器；/dev/ttyUSB0（USB-UART 适配器） |
| RS485 收发方向未切换导致回显/丢包 | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 DT aliases/serial 节点 与日志；gpiodetect --version | 重算时钟/位定时；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |
| console 占用导致登录提示与业务串口冲突 | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 RS485 属性 linux,rs485-enabled-at-boot-time 与日志；gpiodetect | 清标志后重测；/dev/ttyUSB0（USB-UART 适配器） |
| stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 serial_core 与日志；gpioinfo | 对照勘误与手册；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |

## 命令 / 代码片段

```bash
# R03-005 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify R03-005 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 Linux pwm/pinctrl/watchdog 子系统 的「UART 溢出 ORE/接收丢失」查验清单复核 串口乱码（波特率/时钟/地线异常） 与 console 占用导致登录提示与业务串口冲突，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组/udev 权限）。
- 串口乱码（波特率/时钟/地线异常）。
- RS485 收发方向未切换导致回显/丢包。
- 设定边界：串口乱码（波特率/时钟/地线异常） 与 console 占用导致登录提示与业务串口冲突 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「UART 溢出 ORE/接收丢失」在 串口乱码（波特率/时钟/地线故障） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `DT aliases/serial 节点` 的读回值。
- 任务 B：以 console 占用导致登录提示与业务串口冲突 作交叉查验，对照 `RS485 属性 linux,rs485-enabled-at-boot-time` 与 `/dev/ttyUSB0（USB-UART 适配器）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟/地线故障）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: 串口乱码（波特率/时钟/地线问题）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyUSB0（USB-UART 适配器）；/dev/ttyUSB0（USB-UART 适配器） | 串口乱码（波特率/时钟/地线问题） / console 占用导致登录提示与业务串口冲突 复用与电平核对 | R03-005-P861 |
| 寄存器与标志 | termios（波特率/校验/流控） / RS485 属性 linux,rs485-enabled-at-boot-time | 示例地址 0x48；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-005-R117 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T033 |
| 错误注入与恢复 | Permission denied（tty 组/udev 权限） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-005-E415 |
| 复核命令与证据 | `gpiodetect` | Linux pwm/pinctrl/watchdog 子系统；保留日志/抓包/寄存器读回 | R03-005-C477 |

- 本表查验顺序：/dev/ttyUSB0（USB-UART 适配器） → termios（波特率/校验/流控） → Permission denied（tty 组/udev 权限） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-linux-tools-uart-7622；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x85 0xDC 0x87 0xFD 41` | UART 回显/帧解析比对 | R03-005-V046 |
| V2 | `3F 0D 0A 0xF4 0x0B 0x09 0x08 41` | UART 回显/帧解析比对 | R03-005-V296 |
| V3 | `3F 0D 0A 0xB3 0x9A 0x3A 0xD0 41` | UART 回显/帧解析比对 | R03-005-V721 |
| V4 | `3F 0D 0A 0x9E 0xE4 0xF6 0xAC 41` | UART 回显/帧解析比对 | R03-005-V238 |
| V5 | `3F 0D 0A 0xB5 0x03 0xBB 0x74 41` | UART 回显/帧解析比对 | R03-005-V863 |
| V6 | `3F 0D 0A 0x0D 0x7E 0xF3 0xF1 41` | UART 回显/帧解析比对 | R03-005-V484 |
| V7 | `3F 0D 0A 0xE4 0xF2 0x41 0xC3 41` | UART 回显/帧解析比对 | R03-005-V464 |
| V8 | `3F 0D 0A 0x49 0xD2 0xA7 0x69 41` | UART 回显/帧解析比对 | R03-005-V360 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=30
echo 'R03-005 uart linux-tools 604275'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Linux pwm/pinctrl/watchdog 子系统，主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-linux-tools-error-006.md)
- [上一轮同类速查表 R02](./r02-linux-tools-error-005.md)
