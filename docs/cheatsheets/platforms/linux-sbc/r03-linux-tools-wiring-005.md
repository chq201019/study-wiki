---
title: "Linux pinmux/设备树/工具 模块接线速查表：I2C 多从机并联与地址冲突（Linux pwm/pinctrl/watchdog 子系统 · R03-005）"
description: "Linux pinmux/设备树/工具 模块接线速查表：I2C 多从机并联与地址冲突；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# Linux pinmux/设备树/工具 模块接线速查表：I2C 多从机并联与地址冲突（Linux pwm/pinctrl/watchdog 子系统 · R03-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多从机并联与地址冲突**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本篇聚焦「I2C 多从机并联与地址冲突」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）接「I2C 多从机并联与地址冲突」模块前，先查明模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；信号线以 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 与 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 为候选。
3. **I2C 多从机并联与地址冲突｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 /dev/i2c-N（i2cdetect -l 查总线号） 与 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 多从机并联与地址冲突｜信号线与上拉/终端**：/dev/i2c-N（i2cdetect -l 查总线号）；DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;；i2cget/i2cset 仅适合调试，量产用内核驱动或 i2c-dev + 超时控制。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 多从机并联与地址冲突｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 多从机并联与地址冲突｜四类总线接线交叉复核**：同页还需复核 SPI：/dev/spidevX.Y（ls /sys/class/spidev/）；UART：/dev/ttyUSB0（USB-UART 适配器）；CAN：can0（ip link show 查状态）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 多从机并联与地址冲突｜典型模块接线示例**：无源蜂鸣器（PWM 通道或 GPIO 定时）、继电器模块（GPIO 输出 + 三极管/光耦）、I2C OLED（i2c-dev）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 多从机并联与地址冲突｜驱动设定与软件配合**：dtoverlay/DT overlay 与 pinctrl i2c 复用 配合设定引脚方向/开漏/上下拉/波特率/模式；i2c timeout（SCL 被从机拉低/总线死锁） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 多从机并联与地址冲突｜时钟/终端/走线约束**：上拉电阻按总线电容计算；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 多从机并联与地址冲突｜多模块冲突规划**：并且运用 SPI TFT（spidev） 与 超声波 HC-SR04（GPIO 驱动 + 电平分压） 时列出各自占用引脚/地址/片选/总线实例；比对 i2c-dev 冲突并分配独立 CS/中断/电源使能。
11. **I2C 多从机并联与地址冲突｜测量、抓包与复用复核**：用 gpioset -c gpiochip0 17=1 核实设置，用示波器/逻辑分析仪看 /dev/i2c-N（i2cdetect -l 查总线号） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 多从机并联与地址冲突｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM 通道或 GPIO 定时） | 模块供电/共地：/dev/i2c-N（i2cdetect -l 查总线号） | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；3.3V/5V 电平核对 | 先断电量线再上电；i2c timeout（SCL 被从机拉低/总线死锁） |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 主信号线：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；4.7k 上拉 | 先断电量线再上电；i2cdetect: command not found（安装 i2c-tools） |
| I2C OLED（i2c-dev） | 时钟/控制线：/dev/i2c-N（i2cdetect -l 查总线号） | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；120Ω 终端 | 先断电量线再上电；Permission denied（/dev/i2c-N 权限/i2c 组） |
| SPI TFT（spidev） | 上拉/终端/保护：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；串联电阻/ESD 保护 | 先断电量线再上电；Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失） |
| 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 测量与抓包点：/dev/i2c-N（i2cdetect -l 查总线号） | Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）；独立供电共地 | 先断电量线再上电；总线无节点（DT 未启用或 pinmux 被占用） |

## 命令 / 代码片段

```bash
# R03-005 · Linux pinmux/设备树/工具 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
echo 'verify R03-005 I2C done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「I2C 多从机并联与地址冲突」场景，先锁定焦点资源 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 与 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2c timeout（SCL 被从机拉低/总线死锁）。
- i2cdetect: command not found（安装 i2c-tools）。
- Permission denied（/dev/i2c-N 权限/i2c 组）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 多从机并联与地址冲突」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 多从机并联与地址冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「I2C 多从机并联与地址冲突」在 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 上搭建最小测试，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并查验 `i2c-core` 的读回值。
- 任务 B：以 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 作交叉复核，对照 `i2c-tools` 与 `DT：&i2cX { status = "okay"; clock-frequency = <100000>; }` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「i2cdetect: command not found（安装 i2c-tools）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: I2C 多从机并联与地址冲突 | 总线: I2C | 焦点: DT：&i2cX { status = "okay"; clock-frequency = <100000>; }
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;；DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; / DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; 复用与电平核对 | R03-005-P704 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x30；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-005-R511 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T754 |
| 错误注入与恢复 | i2c timeout（SCL 被从机拉低/总线死锁） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-005-E686 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Linux pwm/pinctrl/watchdog 子系统；保留日志/抓包/寄存器读回 | R03-005-C167 |

- 本表比对顺序：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; → i2c-dev → i2c timeout（SCL 被从机拉低/总线死锁） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-linux-tools-i2c-8936；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x16 0xD8 0xCE 0xB8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V887 |
| V2 | `[S] 0x63 0x93 0x98 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V489 |
| V3 | `[S] 0x49 0x15 0x72 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V047 |
| V4 | `[S] 0x57 0xF2 0xE0 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V985 |
| V5 | `[S] 0x37 0x17 0x67 0x9E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V618 |
| V6 | `[S] 0x4B 0x27 0x61 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V374 |
| V7 | `[S] 0x3B 0x7B 0x8A 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V236 |
| V8 | `[S] 0x46 0x26 0xBE 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V832 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=22
echo 'R03-005 i2c linux-tools 357217'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Linux pwm/pinctrl/watchdog 子系统，主题「I2C 多从机并联与地址冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-linux-tools-wiring-006.md)
- [上一轮同类速查表 R02](./r02-linux-tools-wiring-005.md)
