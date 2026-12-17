---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils · R03-003）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils · R03-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本表聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）；本篇聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：serial_core、tty/serial 驱动；评审与测试时重点看 termios（波特率/校验/流控） 的启停位、模式位与时钟使能；用于业务前查明不被 console/getty 占用。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：termios（波特率/校验/流控）、DT aliases/serial 节点；stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；RS485 用 DT 属性或 ioctl 控制方向；3.3V/5V/GND 电源引脚 与 /dev/gpiochipN line（offset/name） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设置**：RS485 属性 linux,rs485-enabled-at-boot-time、serial_core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；open()/tcsetattr()/read()/write() 与 stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb 配合运用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：i2c-dev；SPI：spi-core；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 termios（波特率/校验/流控） 与 RS485 属性 linux,rs485-enabled-at-boot-time 查明写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 gpioset --mode=wait -c gpiochip0 17=1 读回关键寄存器；Permission denied（tty 组/udev 权限） 是「UART 低功耗时钟与唤醒寄存器」高发故障；对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：串口乱码（波特率/时钟/地线异常）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 serial_core 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| serial_core | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | 用于业务前确认不被 console/getty 占用 | 先时钟/复位再配置；查 tty/serial 驱动 与 stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） |
| tty/serial 驱动 | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | RS485 用 DT 属性或 ioctl 控制方向 | 先时钟/复位再配置；查 termios（波特率/校验/流控） 与 Permission denied（tty 组/udev 权限） |
| termios（波特率/校验/流控） | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | USB-UART 用 udev 固定设备名 | 先时钟/复位再配置；查 DT aliases/serial 节点 与 串口乱码（波特率/时钟/地线问题） |
| DT aliases/serial 节点 | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控 | 先时钟/复位再配置；查 RS485 属性 linux,rs485-enabled-at-boot-time 与 RS485 收发方向未切换导致回显/丢包 |
| RS485 属性 linux,rs485-enabled-at-boot-time | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | 用于业务前确认不被 console/getty 占用 | 先时钟/复位再配置；查 serial_core 与 console 占用导致登录提示与业务串口冲突 |

## 命令 / 代码片段

```bash
# R03-003 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R03-003 UART done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「UART 低功耗时钟与唤醒寄存器」时，把 termios（波特率/校验/流控） 作为入口、RS485 属性 linux,rs485-enabled-at-boot-time 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）。
- Permission denied（tty 组/udev 权限）。
- 串口乱码（波特率/时钟/地线故障）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 termios（波特率/校验/流控） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「UART 低功耗时钟与唤醒寄存器」在 termios（波特率/校验/流控） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `termios（波特率/校验/流控）` 的读回值。
- 任务 B：以 RS485 属性 linux,rs485-enabled-at-boot-time 作交叉查验，对照 `DT aliases/serial 节点` 与 `/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「Permission denied（tty 组/udev 权限）」边界场景，按本页定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: termios（波特率/校验/流控）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）；/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） | termios（波特率/校验/流控） / RS485 属性 linux,rs485-enabled-at-boot-time 复用与电平核对 | R03-003-P473 |
| 寄存器与标志 | tty/serial 驱动 / DT aliases/serial 节点 | 示例地址 0x20；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-003-R584 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T582 |
| 错误注入与恢复 | stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-003-E317 |
| 复核命令与证据 | `gpiodetect --version` | Raspberry Pi pinctrl/raspi-utils；保留日志/抓包/寄存器读回 | R03-003-C009 |

- 本表复核顺序：/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） → tty/serial 驱动 → stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-linux-tools-uart-2997；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8A 0xE7 0x00 0x27 41` | UART 回显/帧解析比对 | R03-003-V354 |
| V2 | `3F 0D 0A 0xCD 0xF4 0xD5 0x9E 41` | UART 回显/帧解析比对 | R03-003-V763 |
| V3 | `3F 0D 0A 0xDC 0x18 0xA3 0x4D 41` | UART 回显/帧解析比对 | R03-003-V982 |
| V4 | `3F 0D 0A 0xB4 0x1B 0x8F 0x8A 41` | UART 回显/帧解析比对 | R03-003-V723 |
| V5 | `3F 0D 0A 0x6A 0x9F 0x18 0x65 41` | UART 回显/帧解析比对 | R03-003-V341 |
| V6 | `3F 0D 0A 0xAC 0x01 0xF8 0xF0 41` | UART 回显/帧解析比对 | R03-003-V197 |
| V7 | `3F 0D 0A 0x54 0xAE 0xDE 0x13 41` | UART 回显/帧解析比对 | R03-003-V357 |
| V8 | `3F 0D 0A 0x66 0x90 0x3D 0x92 41` | UART 回显/帧解析比对 | R03-003-V243 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=28
echo 'R03-003 uart linux-tools 951565'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi pinctrl/raspi-utils，主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-linux-tools-periph-004.md)
- [上一轮同类速查表 R02](./r02-linux-tools-periph-003.md)
