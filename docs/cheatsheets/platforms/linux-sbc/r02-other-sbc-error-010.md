---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 通信 NACK/超时（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 通信 NACK/超时；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 通信 NACK/超时（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · I2C/SPI 通信 NACK/超时**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「I2C/SPI 通信 NACK/超时」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 3.3V GPIO 接入 5V 信号损坏 SoC 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（I2C/SPI 通信 NACK/超时）**：3.3V GPIO 接入 5V 信号损坏 SoC；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **I2C/SPI 通信 NACK/超时｜根因定位（寄存器与状态）**：调试时优先核实 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与 BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 的设定是否与目标系列匹配；Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Jetson：PWM 节点 + jetson-io.py 与 gpio-keys（DT） 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **I2C/SPI 通信 NACK/超时 / 定位命令与日志**：dtc -I fs -O dts /proc/device-tree > board.dts；ls /sys/class/pwm/；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · I2C/SPI 通信 NACK/超时**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（I2C/SPI 通信 NACK/超时）**：Jetson 上可用 Jetson.GPIO add_event_detect 或 libgpiod；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **I2C/SPI 通信 NACK/超时｜定时器/PWM 错误边界**：Orange Pi/NanoPi：SoC PWM（sunxi/rockchip）；Orange Pi/NanoPi：SoC PWM 通道（sunxi/rockchip）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **I2C/SPI 通信 NACK/超时 / 低功耗/看门狗/复位错误边界**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；唤醒失败复核唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · I2C/SPI 通信 NACK/超时**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 cat /sys/kernel/debug/gpio 的构建产物与日志用于比对。
10. **与其他错误区分（I2C/SPI 通信 NACK/超时）**：勿把「I2C/SPI 通信 NACK/超时」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **I2C/SPI 通信 NACK/超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 是否仍存在、dmesg | grep -i gpio 工具参数是否变化，并对比修改前后寄存器读值。
12. **I2C/SPI 通信 NACK/超时 / 来源与核验边界**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 3.3V GPIO 接入 5V 信号损坏 SoC | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与日志；gpio-keys（DT） | 先复核时钟/复位；参考 dtc -I fs -O dts /proc/device-tree > board.dts |
| gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 Lichee RV：D1 pinctrl-sunxi（不同） 与日志；libgpiod gpiomon 边沿事件 | 回读状态寄存器；参考 ls /sys/class/pwm/ |
| gpioset EBUSY（被 gpio-keys/LED/驱动占用） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查用户态统一 /dev/gpiochipN（libgpiod） 与日志；Jetson.GPIO add_event_detect | 复核引脚复用；参考 cat /sys/kernel/debug/gpio |
| Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；BeagleBone config-pin + DT 中断 | 清标志后重测；参考 dmesg / grep -i gpio |
| BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 与日志；PWM 中断 | 对照勘误表；参考 gpiodetect |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Lichee RV Dock / MangoPi MQ-Pro（D1） ·  | 主题: I2C/SPI 通信 NACK/超时
# 焦点: gpioset EBUSY（被 gpio-keys/LED/驱动占用） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「I2C/SPI 通信 NACK/超时」复核清单排查 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与 BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- 设定边界：gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与 BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「I2C/SPI 通信 NACK/超时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「I2C/SPI 通信 NACK/超时」在 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 上搭建最小复验，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并复核 `Lichee RV：D1 pinctrl-sunxi（不同）` 的读回值。
- 任务 B：以 BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 作交叉排查，对照 `/dev/watchdog` 与 `I2C/SPI/UART 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）」边界场景，按本页定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: I2C/SPI 通信 NACK/超时 | 焦点: gpioset EBUSY（被 gpio-keys/LED/驱动占用）
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「I2C/SPI 通信 NACK/超时」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-error-011.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-011.md)
