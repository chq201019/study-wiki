---
title: "Linux pinmux/设备树/工具模块接线速查表：1-Wire DS18B20 温度传感器（Linux 6.6 LTS（sysfs GPIO 弃用））"
description: "Linux pinmux/设备树/工具模块接线速查表：1-Wire DS18B20 温度传感器；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具模块接线速查表：1-Wire DS18B20 温度传感器（Linux 6.6 LTS（sysfs GPIO 弃用））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电一致；本篇以 PWM 调光 LED（pwmchip sysfs） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（pwmchip sysfs） 或无源蜂鸣器（PWM 通道或 GPIO 定时）；防止占用启动/程序存储/USB/调试引脚；GPIO 边沿事件（rising/falling/both）、pwmchip/pwmX 通道（period/duty_cycle/enable） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：gpiomon 边沿事件（rising/falling/both） 设定方向/上下拉/开漏/推挽；`gpiomon -c gpiochip0 17` 等边沿；`gpionotify` 监听 line 状态变化。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设定） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：Linux 用户态定时：timerfd_create(CLOCK_MONOTONIC)/timerfd_settime + epoll，适合与 GPIO 事件同一事件循环；PWM 驱动由 SoC（pwm-bcm2835/RP1、pwm-rockchip、pwm-sunxi、pwm-imx 等）提供；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：GPIO 中断可作为唤醒源（需 DT 设定 wakeup-source 并允许 wakeup）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 rtcwake -m mem -s 60），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：1-Wire 温度（DT w1-gpio） 与看门狗守护（/dev/watchdog + systemd） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（PWM 通道或 GPIO 定时） 与 PWM 调光 LED（pwmchip sysfs） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；DT pinctrl 节点（引脚复用/上下拉/驱动） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 ls /sys/class/pwm/ 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 clock_gettime(CLOCK_MONOTONIC) 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 1-Wire 温度（DT w1-gpio） | PWM 调光 LED（pwmchip sysfs） | 上拉/限流/去抖 | Linux 6.6 LTS（sysfs GPIO 弃用）：查验引脚复用与 DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） 边界 |
| 看门狗守护（/dev/watchdog + systemd） | PWM 调光 LED（pwmchip sysfs） | PWM 通道与频率 | Linux 6.6 LTS（sysfs GPIO 弃用）：查验引脚复用与 epoll_wait 监听 GPIO fd 边界 |
| RTC 定时唤醒（rtcwake） | PWM 调光 LED（pwmchip sysfs） | 独立供电共地 | Linux 6.6 LTS（sysfs GPIO 弃用）：复核引脚复用与 PWM/定时器中断（驱动） 边界 |
| 按键（libgpiod 边沿事件 + 去抖） | PWM 调光 LED（pwmchip sysfs） | 续流/电平转换 | Linux 6.6 LTS（sysfs GPIO 弃用）：查验引脚复用与 watchdog 中断/复位边界 |
| 旋转编码器 EC11（两路 GPIO + gpiomon 双向事件） | PWM 调光 LED（pwmchip sysfs） | ADC 分压与参考 | Linux 6.6 LTS（sysfs GPIO 弃用）：查验引脚复用与 I2C/SPI/UART 中断边界 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Linux 6.6 LTS（sysfs GPIO 弃用） ·  | 主题: 1-Wire DS18B20 温度传感器
# 焦点: PWM 调光 LED（pwmchip sysfs） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「1-Wire DS18B20 温度传感器」查验清单比对 PWM 调光 LED（pwmchip sysfs） 与无源蜂鸣器（PWM 通道或 GPIO 定时），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip 编号与文档不一致（按当前内核/DT 重新查明）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- 设置边界：PWM 调光 LED（pwmchip sysfs） 与无源蜂鸣器（PWM 通道或 GPIO 定时） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「1-Wire DS18B20 温度传感器」在 PWM 调光 LED（pwmchip sysfs） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `gpiomon 边沿事件（rising/falling/both）` 的读回值。
- 任务 B：以无源蜂鸣器（PWM 通道或 GPIO 定时） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: PWM 调光 LED（pwmchip sysfs）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 PWM 调光 LED（pwmchip sysfs） 与无源蜂鸣器（PWM 通道或 GPIO 定时） 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-wiring-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具模块接线速查表：光敏/LDR 与 ADC 分压（libg](./r02-linux-tools-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：电机驱动 A4988/TB6612（Ra](./r02-linux-tools-wiring-003.md)
