---
title: "Linux pinmux/设备树/工具错误码速查表：低功耗无法唤醒/电流偏高（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具错误码速查表：低功耗无法唤醒/电流偏高；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# Linux pinmux/设备树/工具错误码速查表：低功耗无法唤醒/电流偏高（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））在 Linux 6.6 LTS 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 与 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）；dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 与 DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配） 的设置是否与目标系列匹配；DT：gpio-line-names / gpio-keys / gpio-leds、/proc/interrupts 与 pinctrl 中断调试（/proc/interrupts） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：内核定时：hrtimer、PWM 子系统、watchdog；PWM 驱动由 SoC（pwm-bcm2835/RP1、pwm-rockchip、pwm-sunxi、pwm-imx 等）提供；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 ls /sys/class/pwm/ 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 dtc: ERROR (phandle_references) 或语法错误（DT 编译失败） 是否仍存在、echo 0 > /sys/class/pwm/pwmchip0/export 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；参照 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 DT：gpio-line-names / gpio-keys / gpio-leds 与日志；pinctrl 中断调试（/proc/interrupts） | 先复核时钟/复位；参考 gpionotify -c gpiochip0 17 |
| dtc: ERROR (phandle_references) 或语法错误（DT 编译失败） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 pinctrl（Raspberry Pi 5/raspi-utils） 与日志；libgpiod gpiomon/gpionotify 边沿事件 | 回读状态寄存器；参考 ls /dev/gpiochip* |
| DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 /sys/kernel/debug/pinctrl/（pinmux 调试） 与日志；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） | 复核引脚复用；参考 ls /sys/class/pwm/ |
| pwm export 写 EINVAL（通道未在 DT 启用或 duty>period） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 /dev/gpiochipN（字符设备） 与日志；epoll_wait 监听 GPIO fd | 清标志后重测；参考 echo 0 > /sys/class/pwm/pwmchip0/export |
| pwmchip 编号与文档不一致（按当前内核/DT 重新核实） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 gpioinfo 显示 line offset/name/direction/consumer 与日志；PWM/定时器中断（驱动） | 对照勘误表；参考 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: 低功耗无法唤醒/电流偏高
# 焦点: sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） | 工具版本: libgpiod 2.x / Linux 6.6+
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「低功耗无法唤醒/电流偏高」查验清单查验 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 与 DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）。
- 设定边界：sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 与 DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「低功耗无法唤醒/电流偏高」在 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 上搭建最小复验，记录 `gpiodetect --version` 的输出，并查验 `DT：gpio-line-names / gpio-keys / gpio-leds` 的读回值。
- 任务 B：以 DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配） 作交叉排查，对照 `/proc/interrupts` 与 `watchdog 中断/复位` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「权限不足写 /dev/mem/devmem2（需 root 且内核允许）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本篇围绕「低功耗无法唤醒/电流偏高」整理，焦点 sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-error-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具错误码速查表：时钟/波特率偏差（Linux pwm/pi](./r02-linux-tools-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：pwmchip sysfs 通道配置](./r02-linux-tools-periph-001.md)
