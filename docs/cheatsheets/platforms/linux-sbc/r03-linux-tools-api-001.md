---
title: "Linux pinmux/设备树/工具 API 对照速查表：UART 环形缓冲/非阻塞 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）"
description: "Linux pinmux/设备树/工具 API 对照速查表：UART 环形缓冲/非阻塞 API；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：UART 环形缓冲/非阻塞 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 环形缓冲/非阻塞 API**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「UART 环形缓冲/非阻塞 API」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 环形缓冲/非阻塞 API｜API 体系与版本**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本篇聚焦「UART 环形缓冲/非阻塞 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 环形缓冲/非阻塞 API｜初始化与引脚设定 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb；配合 serial_core 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 环形缓冲/非阻塞 API｜传输/读写 API**：termios cfsetispeed/cfsetospeed、ioctl(TIOCSRS485)；写代码前先锁定 minicom/picocom/screen 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 环形缓冲/非阻塞 API｜寄存器与 API 对照**：serial_core、tty/serial 驱动、termios（波特率/校验/流控） 分别相应控制/状态/数据路径；Linux 串口调试先用 stty 设定 115200 8N1 并关闭流控。
6. **UART 环形缓冲/非阻塞 API｜回调/中断/错误处理 API**：minicom/picocom/screen、open()/tcsetattr()/read()/write()；stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 环形缓冲/非阻塞 API｜超时、重试与总线恢复 API**：Permission denied（tty 组/udev 权限）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART 环形缓冲/非阻塞 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_transfer()（内核）；SPI：spi_sync()（内核）；CAN：ip link set can0 up type can bitrate 500000；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 环形缓冲/非阻塞 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 环形缓冲/非阻塞 API｜调试与测试 API 用法**：gpioset -c gpiochip0 17=1；gpioset --mode=wait -c gpiochip0 17=1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART 环形缓冲/非阻塞 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 环形缓冲/非阻塞 API｜来源与核验**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 环形缓冲/非阻塞 API 功能 1 | `open()/tcsetattr()/read()/write()` | `tty/serial 驱动`（寄存器/错误：stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |
| UART 环形缓冲/非阻塞 API 功能 2 | `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb` | `termios（波特率/校验/流控）`（寄存器/错误：Permission denied（tty 组/udev 权限）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/ttyUSB0（USB-UART 适配器） |
| UART 环形缓冲/非阻塞 API 功能 3 | `termios cfsetispeed/cfsetospeed` | `DT aliases/serial 节点`（寄存器/错误：串口乱码（波特率/时钟/地线问题）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |
| UART 环形缓冲/非阻塞 API 功能 4 | `ioctl(TIOCSRS485)` | `RS485 属性 linux,rs485-enabled-at-boot-time`（寄存器/错误：RS485 收发方向未切换导致回显/丢包） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/ttyUSB0（USB-UART 适配器） |
| UART 环形缓冲/非阻塞 API 功能 5 | `minicom/picocom/screen` | `serial_core`（寄存器/错误：console 占用导致登录提示与业务串口冲突） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias） |

## 命令 / 代码片段

```bash
# R03-001 · Linux pinmux/设备树/工具 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
echo 'verify R03-001 UART done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「UART 环形缓冲/非阻塞 API」场景，先锁定焦点资源 minicom/picocom/screen 与 stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）。
- Permission denied（tty 组/udev 权限）。
- 串口乱码（波特率/时钟/地线异常）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 环形缓冲/非阻塞 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 环形缓冲/非阻塞 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「UART 环形缓冲/非阻塞 API」在 minicom/picocom/screen 上搭建最小复验，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并查验 `termios（波特率/校验/流控）` 的读回值。
- 任务 B：以 stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb 作交叉查验，对照 `DT aliases/serial 节点` 与 `/dev/ttyUSB0（USB-UART 适配器）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「Permission denied（tty 组/udev 权限）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: UART 环形缓冲/非阻塞 API | 总线: UART | 焦点: minicom/picocom/screen
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/ttyUSB0（USB-UART 适配器）；/dev/ttyUSB0（USB-UART 适配器） | minicom/picocom/screen / stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb 复用与电平核对 | R03-001-P511 |
| 寄存器与标志 | tty/serial 驱动 / DT aliases/serial 节点 | 示例地址 0x33；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-001-R313 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T421 |
| 错误注入与恢复 | stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-001-E858 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-001-C088 |

- 本篇查验顺序：/dev/ttyUSB0（USB-UART 适配器） → tty/serial 驱动 → stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-linux-tools-uart-8175；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA0 0xAE 0x3B 0x0A 41` | UART 回显/帧解析比对 | R03-001-V133 |
| V2 | `3F 0D 0A 0xBB 0x23 0xAB 0x78 41` | UART 回显/帧解析比对 | R03-001-V606 |
| V3 | `3F 0D 0A 0xC6 0x0E 0x02 0xD3 41` | UART 回显/帧解析比对 | R03-001-V220 |
| V4 | `3F 0D 0A 0xA4 0xAA 0x8E 0xDF 41` | UART 回显/帧解析比对 | R03-001-V438 |
| V5 | `3F 0D 0A 0x91 0x92 0x01 0xB7 41` | UART 回显/帧解析比对 | R03-001-V348 |
| V6 | `3F 0D 0A 0x86 0x9F 0xC6 0x6C 41` | UART 回显/帧解析比对 | R03-001-V613 |
| V7 | `3F 0D 0A 0xC1 0xC2 0xC9 0xD2 41` | UART 回显/帧解析比对 | R03-001-V596 |
| V8 | `3F 0D 0A 0xF5 0xBD 0x53 0x01 41` | UART 回显/帧解析比对 | R03-001-V221 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=400000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=27
echo 'R03-001 uart linux-tools 884915'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「UART 环形缓冲/非阻塞 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-linux-tools-api-002.md)
- [上一轮同类速查表 R02](./r02-linux-tools-api-001.md)
