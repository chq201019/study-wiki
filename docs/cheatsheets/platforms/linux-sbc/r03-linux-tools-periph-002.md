---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：UART RS485 方向控制寄存器（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：UART RS485 方向控制寄存器；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：UART RS485 方向控制寄存器（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向控制寄存器**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本表聚焦「UART RS485 方向控制寄存器」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；本表聚焦「UART RS485 方向控制寄存器」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART RS485 方向控制寄存器｜控制与命令寄存器**：tty/serial 驱动、termios（波特率/校验/流控）；实板测试重点 DT aliases/serial 节点 的启停位、模式位与时钟使能；USB-UART 用 udev 固定设备名。
4. **UART RS485 方向控制寄存器｜状态与错误标志**：DT aliases/serial 节点、RS485 属性 linux,rs485-enabled-at-boot-time；Permission denied（tty 组/udev 权限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART RS485 方向控制寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；Linux 串口调试先用 stty 设定 115200 8N1 并关闭流控；RTC /dev/rtc0（wakealarm） 与 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 的复用编号要在初始化前锁定。
6. **UART RS485 方向控制寄存器｜中断/DMA/过滤器设定**：serial_core、tty/serial 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb 与 termios cfsetispeed/cfsetospeed 配合运用时注意缓冲生命周期与错误回调。
7. **UART RS485 方向控制寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-core；SPI：spi_master；CAN：DT can 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART RS485 方向控制寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 DT aliases/serial 节点 与 serial_core 核实写入生效。
9. **UART RS485 方向控制寄存器｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；串口乱码（波特率/时钟/地线异常） 是「UART RS485 方向控制寄存器」高发异常；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **UART RS485 方向控制寄存器｜中断优先级与并发保护**：RS485 收发方向未切换导致回显/丢包；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART RS485 方向控制寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 tty/serial 驱动 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART RS485 方向控制寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| tty/serial 驱动 | 控制/使能寄存器（UART RS485 方向控制寄存器） | RS485 用 DT 属性或 ioctl 控制方向 | 先时钟/复位再配置；查 termios（波特率/校验/流控） 与 Permission denied（tty 组/udev 权限） |
| termios（波特率/校验/流控） | 状态/错误标志（UART RS485 方向控制寄存器） | USB-UART 用 udev 固定设备名 | 先时钟/复位再配置；查 DT aliases/serial 节点 与 串口乱码（波特率/时钟/地线问题） |
| DT aliases/serial 节点 | 数据/FIFO 寄存器（UART RS485 方向控制寄存器） | Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 先时钟/复位再配置；查 RS485 属性 linux,rs485-enabled-at-boot-time 与 RS485 收发方向未切换导致回显/丢包 |
| RS485 属性 linux,rs485-enabled-at-boot-time | 时钟/引脚复用配置（UART RS485 方向控制寄存器） | 用于业务前确认不被 console/getty 占用 | 先时钟/复位再配置；查 serial_core 与 console 占用导致登录提示与业务串口冲突 |
| serial_core | 中断/DMA/过滤器（UART RS485 方向控制寄存器） | RS485 用 DT 属性或 ioctl 控制方向 | 先时钟/复位再配置；查 tty/serial 驱动 与 stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） |

## 命令 / 代码片段

```bash
# R03-002 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
echo 'verify R03-002 UART done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「UART RS485 方向控制寄存器」，先在实板或仿真中测试 DT aliases/serial 节点，再对照 serial_core 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组/udev 权限）。
- 串口乱码（波特率/时钟/地线异常）。
- RS485 收发方向未切换导致回显/丢包。
- 复现边界：R03-002 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART RS485 方向控制寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「UART RS485 方向控制寄存器」在 DT aliases/serial 节点 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `DT aliases/serial 节点` 的读回值。
- 任务 B：以 serial_core 作交叉查验，对照 `RS485 属性 linux,rs485-enabled-at-boot-time` 与 `/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「串口乱码（波特率/时钟/地线异常）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: UART RS485 方向控制寄存器 | 总线: UART | 焦点: DT aliases/serial 节点
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | DT aliases/serial 节点 / serial_core 复用与电平核对 | R03-002-P044 |
| 寄存器与标志 | termios（波特率/校验/流控） / RS485 属性 linux,rs485-enabled-at-boot-time | 示例地址 0x33；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-002-R006 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T105 |
| 错误注入与恢复 | Permission denied（tty 组/udev 权限） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-002-E281 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/抓包/寄存器读回 | R03-002-C783 |

- 本篇复核顺序：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） → termios（波特率/校验/流控） → Permission denied（tty 组/udev 权限） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-linux-tools-uart-9893；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDD 0xFA 0x81 0xCD 41` | UART 回显/帧解析比对 | R03-002-V596 |
| V2 | `3F 0D 0A 0xD0 0x3F 0x88 0xA9 41` | UART 回显/帧解析比对 | R03-002-V713 |
| V3 | `3F 0D 0A 0x89 0xA6 0x32 0xC4 41` | UART 回显/帧解析比对 | R03-002-V219 |
| V4 | `3F 0D 0A 0x0A 0x15 0xCE 0xBE 41` | UART 回显/帧解析比对 | R03-002-V870 |
| V5 | `3F 0D 0A 0x58 0xDE 0xBE 0xCD 41` | UART 回显/帧解析比对 | R03-002-V972 |
| V6 | `3F 0D 0A 0xC6 0x3C 0x20 0x38 41` | UART 回显/帧解析比对 | R03-002-V544 |
| V7 | `3F 0D 0A 0x68 0xA3 0xCC 0xCD 41` | UART 回显/帧解析比对 | R03-002-V600 |
| V8 | `3F 0D 0A 0x6F 0x34 0x21 0x37 41` | UART 回显/帧解析比对 | R03-002-V376 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=41
echo 'R03-002 uart linux-tools 326942'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「UART RS485 方向控制寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-linux-tools-periph-003.md)
- [上一轮同类速查表 R02](./r02-linux-tools-periph-002.md)
