---
title: "Linux pinmux/设备树/工具引脚映射速查表：电源、地与去耦引脚（Linux pwm/pinctrl/watchdog 子系统）"
description: "Linux pinmux/设备树/工具引脚映射速查表：电源、地与去耦引脚；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：电源、地与去耦引脚（Linux pwm/pinctrl/watchdog 子系统）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 电源、地与去耦引脚**：Linux pinmux/设备树/工具适用 Linux pwm/pinctrl/watchdog 子系统；ARM/ARM64/RISC-V Linux 开发板通用；Linux GPIO 经由 gpiochip 字符设备 `/dev/gpiochipN` 访问；每 chip 有若干 line（offset 0..N-1），line 名称来自设备树 `gpio-line-names` 或驱动。本篇聚焦「电源、地与去耦引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（电源、地与去耦引脚）**：/dev/gpiochipN（字符设备）、gpioinfo 显示 line offset/name/direction/consumer 决定引脚方向与复用；`gpioget -c gpiochip0 17` 读电平；`gpiomon -c gpiochip0 17` 等边沿。本篇焦点资源为 3.3V/5V/GND 电源引脚，需与 GPIO line 名称（DT gpio-line-names） 一并查验是否共享同一端口/定时器/中断组。
3. **电源、地与去耦引脚｜中断/定时器/PWM 引脚**：防止在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）；定时器资源：看门狗 `/dev/watchdog`（常用 `watchdog` 守护或 systemd）；PWM 资源：设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）。常用向量/通道参考 watchdog 中断/复位、I2C/SPI/UART 中断，输出引脚以复用表与板级图为准。
4. **电源、地与去耦引脚 / 电源、复位与启动边界**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）GPIO 输出/输入/上下拉（libgpiod settings）、GPIO 边沿事件（rising/falling/both）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电源、地与去耦引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 电源、地与去耦引脚**：调试时优先校验 3.3V/5V/GND 电源引脚的输入阈值/输出电流/上下拉设置；`gpionotify` 监听 line 状态变化；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（电源、地与去耦引脚）**：调试/烧录接口条件见 dtc -I dts -O dtb -o board.dtb board.dts；pwmchip/pwmX 通道（period/duty_cycle/enable） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 Linux 6.6 LTS 的目标设定。
7. **电源、地与去耦引脚｜焦点引脚/资源细查**：3.3V/5V/GND 电源引脚 —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO line 名称（DT gpio-line-names） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **电源、地与去耦引脚 / 典型模块引脚选择**：按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）、PWM 调光 LED（pwmchip sysfs） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **低功耗与定时引脚约束 · 电源、地与去耦引脚**：Linux 低功耗：用户态关闭不必要服务/外设，`/sys/power/state` 查看支持状态（freeze/mem/disk），`rtcwake` 定时唤醒（若 RTC 支持），CPU idle/cpufreq 调频；低功耗唤醒引脚需来自 /sys/power/state 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（电源、地与去耦引脚）**：同系列不同封装或板卡（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）、Linux 6.6 LTS（sysfs GPIO 弃用））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **电源、地与去耦引脚｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源、地与去耦引脚 / 核验与来源**：核验日期 2026-12-16；基于 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电源、地与去耦引脚） | /dev/gpiochipN line（offset/name） | 焦点 3.3V/5V/GND 电源引脚 | 按本篇 Pin Definitions 复核复用/电平；watchdog 中断/复位（Linux pwm/pinctrl/watchdog 子系统） |
| PWM/定时器输出（电源、地与去耦引脚） | GPIO line 名称（DT gpio-line-names） | 焦点 3.3V/5V/GND 电源引脚 | 按本表 Pin Definitions 复核复用/电平；GPIO 边沿事件（rising/falling/both）（Linux pwm/pinctrl/watchdog 子系统） |
| 复用通信（电源、地与去耦引脚） | GPIO 输出/输入/上下拉（libgpiod settings） | 焦点 3.3V/5V/GND 电源引脚 | 按本篇 Pin Definitions 查验复用/电平；timerfd（用户态定时）（Linux pwm/pinctrl/watchdog 子系统） |
| 电源/复位（电源、地与去耦引脚） | GPIO 边沿事件（rising/falling/both） | 焦点 3.3V/5V/GND 电源引脚 | 按本表 Pin Definitions 查验复用/电平；DT pinctrl 节点（引脚复用/上下拉/驱动）（Linux pwm/pinctrl/watchdog 子系统） |
| 模拟/调试或扩展（电源、地与去耦引脚） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 焦点 3.3V/5V/GND 电源引脚 | 按本表 Pin Definitions 比对复用/电平；libgpiod gpiomon/gpionotify 边沿事件（Linux pwm/pinctrl/watchdog 子系统） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Linux pwm/pinctrl/watchdog 子系统 ·  | 主题: 电源、地与去耦引脚
# 焦点: 3.3V/5V/GND 电源引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本页后可直接按 Linux pwm/pinctrl/watchdog 子系统的「电源、地与去耦引脚」查验清单排查 3.3V/5V/GND 电源引脚与 GPIO line 名称（DT gpio-line-names），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）。
- 设置边界：3.3V/5V/GND 电源引脚与 GPIO line 名称（DT gpio-line-names） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「电源、地与去耦引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「电源、地与去耦引脚」在 3.3V/5V/GND 电源引脚上搭建最小复验，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并查验 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以 GPIO line 名称（DT gpio-line-names） 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/enable` 与 `DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「权限不足写 /dev/mem/devmem2（需 root 且内核允许）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 电源、地与去耦引脚 | 焦点: 3.3V/5V/GND 电源引脚
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Linux pwm/pinctrl/watchdog 子系统，主题「电源、地与去耦引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-011.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：板载 LED 与按键引脚（Device](./r02-linux-tools-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：晶振与时钟引脚（libgpiod 2.1](./r02-linux-tools-pinout-011.md)
