---
title: "Linux pinmux/设备树/工具错误码速查表：定时器/PWM 无输出（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具错误码速查表：定时器/PWM 无输出；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# Linux pinmux/设备树/工具错误码速查表：定时器/PWM 无输出（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））在 Linux 6.6 LTS 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本表以 gpiodetect: command not found（安装 libgpiod / gpiod 包） 与 gpiodetect: command not found（安装 libgpiod / gpiod 包） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：gpiodetect: command not found（安装 libgpiod / gpiod 包）；gpioinfo: Permission denied（无 gpio 组/udev 权限）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 gpiodetect: command not found（安装 libgpiod / gpiod 包） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 的设置是否与目标系列匹配；/dev/gpiochipN（字符设备）、DT：pwm 节点/pwms 属性与 timerfd（用户态定时） 标志位需回读；比对外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：cat /proc/interrupts；dmesg | grep -i gpio；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：内核驱动/设备树使用 `interrupt-parent` 与 `interrupts` 属性（gpio-keys 可带 `wakeup-source`）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：POSIX timer / nanosleep（注意精度与信号）；设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：嵌入式 Linux 可借助 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；唤醒失败比对唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpiodetect --version 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；SDK/芯片升级后重新复验 gpioinfo: Permission denied（无 gpio 组/udev 权限） 是否仍存在、gpiodetect 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| gpiodetect: command not found（安装 libgpiod / gpiod 包） | 定时器/PWM 无输出相关现象/触发条件 | 查 /dev/gpiochipN（字符设备） 与日志；timerfd（用户态定时） | 先复核时钟/复位；参考 cat /proc/interrupts |
| gpioinfo: Permission denied（无 gpio 组/udev 权限） | 定时器/PWM 无输出相关现象/触发条件 | 查 gpioinfo 显示 line offset/name/direction/consumer 与日志；pinctrl 中断调试（/proc/interrupts） | 回读状态寄存器；参考 dmesg / grep -i gpio |
| gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | 定时器/PWM 无输出相关现象/触发条件 | 查 gpioset --mode=wait（保持输出直到被终止） 与日志；libgpiod gpiomon/gpionotify 边沿事件 | 比对引脚复用；参考 gpiodetect --version |
| gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*） | 定时器/PWM 无输出相关现象/触发条件 | 查 gpiomon 边沿事件（rising/falling/both） 与日志；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） | 清标志后重测；参考 gpiodetect |
| sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） | 定时器/PWM 无输出相关现象/触发条件 | 查 DT：gpio-line-names / gpio-keys / gpio-leds 与日志；epoll_wait 监听 GPIO fd | 对照勘误表；参考 gpioinfo |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Device Tree Compiler（dtc 1.7.x） ·  | 主题: 定时器/PWM 无输出
# 焦点: gpiodetect: command not found（安装 libgpiod / gpiod 包） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
uname -r
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「定时器/PWM 无输出」场景，先锁定焦点资源 gpiodetect: command not found（安装 libgpiod / gpiod 包） 与 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- 边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「定时器/PWM 无输出」在 gpiodetect: command not found（安装 libgpiod / gpiod 包） 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并查验 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以 gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） 作交叉排查，对照 `DT：pwm 节点/pwms 属性` 与 `PWM/定时器中断（驱动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 定时器/PWM 无输出 | 焦点: gpiodetect: command not found（安装 libgpiod / gpiod 包）
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Device Tree Compiler（dtc 1.7.x），主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-error-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具错误码速查表：中断不进与中断风暴（Raspberry P](./r02-linux-tools-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具错误码速查表：时钟/波特率偏差（Linux pwm/pi](./r02-linux-tools-error-005.md)
