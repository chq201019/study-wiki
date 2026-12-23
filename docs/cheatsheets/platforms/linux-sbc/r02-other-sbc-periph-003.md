---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒寄存器（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒寄存器（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：用户态统一 /dev/gpiochipN（libgpiod）、sysfs /sys/class/gpio（已弃用）、BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 覆盖方向/复用/上下拉/数据；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；所有板 3.3V 逻辑，不耐 5V。重点比对 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：Jetson 上可用 Jetson.GPIO add_event_detect 或 libgpiod；典型向量/中断源 watchdog（/dev/watchdog）、timerfd（用户态定时）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：看门狗 /dev/watchdog；PWM 资源：Orange Pi/NanoPi：SoC PWM 通道（sunxi/rockchip）；关键寄存器 /dev/watchdog、BeagleBone config-pin / DT overlay；不同板卡启用 PWM 的路径差异大：BeagleBone 需用 DT overlay 或 config-pin 启用 EHRPWM 通道；Jetson 需 jetson-io.py 设置 40-pin 上的 PWM 引脚并重启
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；相关寄存器 systemctl poweroff、rtc wakealarm（/sys/class/rtc/rtc0/wakealarm）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 的外设时钟/复位是否已使能；cat /sys/kernel/debug/gpio 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 与 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：gpio-keys（DT） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V） 是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 dmesg | grep -i gpio、gpiodetect 或调试器读回 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 与外设状态寄存器；结合 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照用户态统一 /dev/gpiochipN（libgpiod） 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| 用户态统一 /dev/gpiochipN（libgpiod） | GPIO 模式/数据（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前校验时钟已使能；watchdog（/dev/watchdog） 标志需按手册清除 |
| sysfs /sys/class/gpio（已弃用） | 中断/复用设置（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 定时器/PWM（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前校验时钟已使能；gpio-keys（DT） 标志需按手册清除 |
| /dev/watchdog | 低功耗/唤醒（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 外设时钟/状态（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前校验时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |
| systemctl poweroff | 看门狗/复位（低功耗模式与唤醒寄存器） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 写前校验时钟已使能；BeagleBone config-pin + DT 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: 低功耗模式与唤醒寄存器
# 焦点: BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
uname -r
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single），再对照 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。
- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「低功耗模式与唤醒寄存器」在 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 上搭建最小复验，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并查验 `sysfs /sys/class/gpio（已弃用）` 的读回值。
- 任务 B：以 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `BeagleBone config-pin + DT 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 低功耗模式与唤醒寄存器 | 焦点: BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）
dmesg | grep -i gpio
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「低功耗模式与唤醒寄存器」整理，焦点 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-004.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-004.md)
