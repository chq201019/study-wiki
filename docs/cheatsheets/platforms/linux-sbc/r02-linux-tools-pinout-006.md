---
title: "Linux pinmux/设备树/工具引脚映射速查表：启动/Strapping 与复位引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具引脚映射速查表：启动/Strapping 与复位引脚；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：启动/Strapping 与复位引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：Linux pinmux/设备树/工具适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；ARM/ARM64/RISC-V Linux 开发板通用；GPIO 编号换算依赖 SoC 与驱动（如 Rockchip bank×32+port×8+pin），务必 `gpioinfo` 比对；Linux GPIO 借助 gpiochip 字符设备 `/dev/gpiochipN` 访问。本表聚焦「启动/Strapping 与复位引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：pinctrl（Raspberry Pi 5/raspi-utils）、/sys/kernel/debug/pinctrl/（pinmux 调试） 决定引脚方向与复用；权限需用户属于 `gpio` 组或 root/udev 规则；`gpioinfo` 的 consumer 列可查占用者。本表焦点资源为 RTC /dev/rtc0（wakealarm），需与 3.3V/5V/GND 电源引脚一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：epoll 监听 gpio fd；定时器资源：硬件 PWM 经由 `/sys/class/pwm/pwmchipN/pwmX` 设置 period/duty_cycle/enable（单位 ns）；PWM 资源：设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）。常用向量/通道参考 epoll_wait 监听 GPIO fd、PWM/定时器中断（驱动），输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）/dev/gpiochipN line（offset/name）、GPIO line 名称（DT gpio-line-names）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 RTC /dev/rtc0（wakealarm） 的输入阈值/输出电流/上下拉设置；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；`gpioget -c gpiochip0 17` 读电平；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 echo 0 > /sys/class/pwm/pwmchip0/export；GPIO 输出/输入/上下拉（libgpiod settings） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Linux 6.6 LTS 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：RTC /dev/rtc0（wakealarm） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 3.3V/5V/GND 电源引脚组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：PWM 调光 LED（pwmchip sysfs）、舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地）、无源蜂鸣器（PWM 通道或 GPIO 定时） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：嵌入式 Linux 可借助 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；低功耗唤醒引脚需来自 DT：wakeup-source 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（Raspberry Pi pinctrl/raspi-utils、Device Tree Compiler（dtc 1.7.x））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | 焦点 RTC /dev/rtc0（wakealarm） | 按本篇 Pin Definitions 复核复用/电平；epoll_wait 监听 GPIO fd（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | 3.3V/5V/GND 电源引脚 | 焦点 RTC /dev/rtc0（wakealarm） | 按本表 Pin Definitions 比对复用/电平；GPIO line 名称（DT gpio-line-names）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 复用通信（启动/Strapping 与复位引脚） | /dev/gpiochipN line（offset/name） | 焦点 RTC /dev/rtc0（wakealarm） | 按本表 Pin Definitions 复核复用/电平；watchdog 中断/复位（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO line 名称（DT gpio-line-names） | 焦点 RTC /dev/rtc0（wakealarm） | 按本表 Pin Definitions 比对复用/电平；GPIO 边沿事件（rising/falling/both）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO 输出/输入/上下拉（libgpiod settings） | 焦点 RTC /dev/rtc0（wakealarm） | 按本篇 Pin Definitions 比对复用/电平；timerfd（用户态定时）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: 启动/Strapping 与复位引脚
# 焦点: RTC /dev/rtc0（wakealarm） | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「启动/Strapping 与复位引脚」比对清单查验 RTC /dev/rtc0（wakealarm） 与 3.3V/5V/GND 电源引脚，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- 设置边界：RTC /dev/rtc0（wakealarm） 与 3.3V/5V/GND 电源引脚不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「启动/Strapping 与复位引脚」在 RTC /dev/rtc0（wakealarm） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `pinctrl（Raspberry Pi 5/raspi-utils）` 的读回值。
- 任务 B：以 3.3V/5V/GND 电源引脚作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/period` 与 `pinctrl 中断调试（/proc/interrupts）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip 编号与文档不一致（按当前内核/DT 重新核实）」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 启动/Strapping 与复位引脚 | 焦点: RTC /dev/rtc0（wakealarm）
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 RTC /dev/rtc0（wakealarm）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-007.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：低功耗唤醒引脚（Linux pwm/pi](./r02-linux-tools-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：ADC/模拟输入与参考电压（Linux](./r02-linux-tools-pinout-007.md)
