---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：段错误/崩溃与栈溢出（BeagleBone Black（AM335x））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：段错误/崩溃与栈溢出；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：段错误/崩溃与栈溢出（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（段错误/崩溃与栈溢出）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「段错误/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 与 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 为入口，结合本页版本手册定位。
2. **段错误/崩溃与栈溢出｜典型错误与触发条件**：Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **段错误/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设置前排查 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 与 3.3V GPIO 接入 5V 信号损坏 SoC 的设置是否与目标系列匹配；Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、BeagleBone：EHRPWM + config-pin/DT overlay 与 timerfd（用户态定时） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 段错误/崩溃与栈溢出**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；dtc -I fs -O dts /proc/device-tree > board.dts；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（段错误/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **段错误/崩溃与栈溢出｜中断相关错误边界**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **段错误/崩溃与栈溢出 / 定时器/PWM 错误边界**：看门狗 /dev/watchdog；BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · 段错误/崩溃与栈溢出**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；唤醒失败比对唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（段错误/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 ls /sys/class/pwm/ 的构建产物与日志用于比对。
10. **段错误/崩溃与栈溢出｜与其他错误区分**：切勿把「段错误/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **段错误/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 PWM 无输出（DT overlay 未加载或 PWM 引脚未设置） 是否仍存在、cat /sys/kernel/debug/gpio 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 段错误/崩溃与栈溢出**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库与日志；timerfd（用户态定时） | 先复核时钟/复位；参考 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） |
| PWM 无输出（DT overlay 未加载或 PWM 引脚未设定） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与日志；gpio-keys（DT） | 回读状态寄存器；参考 dtc -I fs -O dts /proc/device-tree > board.dts |
| pwm duty_cycle 写 EINVAL（order/period 未设或超范围） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 Lichee RV：D1 pinctrl-sunxi（不同） 与日志；libgpiod gpiomon 边沿事件 | 比对引脚复用；参考 ls /sys/class/pwm/ |
| BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查用户态统一 /dev/gpiochipN（libgpiod） 与日志；Jetson.GPIO add_event_detect | 清标志后重测；参考 cat /sys/kernel/debug/gpio |
| 3.3V GPIO 接入 5V 信号损坏 SoC | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；BeagleBone config-pin + DT 中断 | 对照勘误表；参考 dmesg / grep -i gpio |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BeagleBone Black（AM335x） ·  | 主题: 段错误/崩溃与栈溢出
# 焦点: pwm duty_cycle 写 EINVAL（order/period 未设或超范围） | 工具版本: libgpiod 2.x / Linux 6.6+
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「段错误/崩溃与栈溢出」时，把 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 作为入口、3.3V GPIO 接入 5V 信号损坏 SoC 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）。
- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「段错误/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「段错误/崩溃与栈溢出」在 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 3.3V GPIO 接入 5V 信号损坏 SoC 作交叉比对，对照 `timerfd_settime()（用户态）` 与 `PWM 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 段错误/崩溃与栈溢出 | 焦点: pwm duty_cycle 写 EINVAL（order/period 未设或超范围）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 BeagleBone Black（AM335x），主题「段错误/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-error-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r02-other-sbc-api-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-002.md)
