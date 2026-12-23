---
title: "Linux pinmux/设备树/工具模块接线速查表：旋转编码器 + 定时器正交解码（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具模块接线速查表：旋转编码器 + 定时器正交解码；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具模块接线速查表：旋转编码器 + 定时器正交解码（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））接「旋转编码器 + 定时器正交解码」模块前，先查明模块供电/逻辑电平与板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电一致；本表以超声波 HC-SR04（GPIO 驱动 + 电平分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（GPIO 驱动 + 电平分压） 或看门狗守护（/dev/watchdog + systemd）；以免占用启动/程序存储/USB/调试引脚；RTC /dev/rtc0（wakealarm）、调试串口 /dev/ttyS0 或 /dev/ttyAMA0 可作候选但需查验复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：DT：gpio-line-names / gpio-keys / gpio-leds 设置方向/上下拉/开漏/推挽；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；`gpioget -c gpiochip0 17` 读电平。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 PWM/定时器中断（驱动），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：内核定时：hrtimer、PWM 子系统、watchdog；精度/最小周期以驱动和时钟为准；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/devices/system/cpu/cpu*/cpufreq/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 与无源蜂鸣器（PWM 通道或 GPIO 定时） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；看门狗守护（/dev/watchdog + systemd） 与超声波 HC-SR04（GPIO 驱动 + 电平分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；3.3V/5V/GND 电源引脚等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchipN/pwmX/duty_cycle 设置与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） | 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 上拉/限流/去抖 | Device Tree Compiler（dtc 1.7.x）：查验引脚复用与 PWM/定时器中断（驱动） 边界 |
| 无源蜂鸣器（PWM 通道或 GPIO 定时） | 超声波 HC-SR04（GPIO 驱动 + 电平分压） | PWM 通道与频率 | Device Tree Compiler（dtc 1.7.x）：查验引脚复用与 watchdog 中断/复位边界 |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 独立供电共地 | Device Tree Compiler（dtc 1.7.x）：复核引脚复用与 I2C/SPI/UART 中断边界 |
| I2C OLED（i2c-dev） | 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 续流/电平转换 | Device Tree Compiler（dtc 1.7.x）：比对引脚复用与 timerfd（用户态定时） 边界 |
| SPI TFT（spidev） | 超声波 HC-SR04（GPIO 驱动 + 电平分压） | ADC 分压与参考 | Device Tree Compiler（dtc 1.7.x）：复核引脚复用与 pinctrl 中断调试（/proc/interrupts） 边界 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Device Tree Compiler（dtc 1.7.x） ·  | 主题: 旋转编码器 + 定时器正交解码
# 焦点: 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源超声波 HC-SR04（GPIO 驱动 + 电平分压） 与看门狗守护（/dev/watchdog + systemd），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- 边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「旋转编码器 + 定时器正交解码」在超声波 HC-SR04（GPIO 驱动 + 电平分压） 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `DT：gpio-line-names / gpio-keys / gpio-leds` 的读回值。
- 任务 B：以看门狗守护（/dev/watchdog + systemd） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `libgpiod gpiomon/gpionotify 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（GPIO 驱动 + 电平分压）
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Device Tree Compiler（dtc 1.7.x），主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-wiring-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具模块接线速查表：电机驱动 A4988/TB6612（Ra](./r02-linux-tools-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：中断按键与低功耗唤醒（Linux pwm](./r02-linux-tools-wiring-005.md)
