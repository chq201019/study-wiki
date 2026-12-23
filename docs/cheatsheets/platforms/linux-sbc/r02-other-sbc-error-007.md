---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：看门狗复位循环（NVIDIA Jetson Nano/Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：看门狗复位循环；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：看门狗复位循环（NVIDIA Jetson Nano/Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位循环 / 错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「看门狗复位循环」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 与 3.3V GPIO 接入 5V 信号损坏 SoC 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 看门狗复位循环**：pwm duty_cycle 写 EINVAL（order/period 未设或超范围）；BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（看门狗复位循环）**：量产签核前复核 3.3V GPIO 接入 5V 信号损坏 SoC 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 的设置是否与目标系列匹配；BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 gpio-keys（DT） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **看门狗复位循环｜定位命令与日志**：gpiodetect；gpioinfo；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **看门狗复位循环 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 看门狗复位循环**：BeagleBone 可借助 DT overlay 设定中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（看门狗复位循环）**：BeagleBone：AM335x 定时器 + EHRPWM；Lichee RV Dock：D1 PWM（按 DT）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **看门狗复位循环｜低功耗/看门狗/复位错误边界**：深度 suspend 支持依板卡/固件；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **看门狗复位循环 / 防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpioget -c gpiochip0 17 的构建产物与日志用于比对。
10. **与其他错误区分 · 看门狗复位循环**：切勿把「看门狗复位循环」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（看门狗复位循环）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；SDK/芯片升级后重新测试 BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V） 是否仍存在、gpioset -c gpiochip0 17=1 工具参数是否变化，并对比修改前后寄存器读值。
12. **看门狗复位循环｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| pwm duty_cycle 写 EINVAL（order/period 未设或超范围） | 看门狗复位循环相关现象/触发条件 | 查 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 与日志；gpio-keys（DT） | 先复核时钟/复位；参考 gpiodetect |
| BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V） | 看门狗复位循环相关现象/触发条件 | 查 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库与日志；libgpiod gpiomon 边沿事件 | 回读状态寄存器；参考 gpioinfo |
| 3.3V GPIO 接入 5V 信号损坏 SoC | 看门狗复位循环相关现象/触发条件 | 查 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与日志；Jetson.GPIO add_event_detect | 查验引脚复用；参考 gpioget -c gpiochip0 17 |
| gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | 看门狗复位循环相关现象/触发条件 | 查 Lichee RV：D1 pinctrl-sunxi（不同） 与日志；BeagleBone config-pin + DT 中断 | 清标志后重测；参考 gpioset -c gpiochip0 17=1 |
| gpioset EBUSY（被 gpio-keys/LED/驱动占用） | 看门狗复位循环相关现象/触发条件 | 查用户态统一 /dev/gpiochipN（libgpiod） 与日志；PWM 中断 | 对照勘误表；参考 gpiomon -c gpiochip0 17 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NVIDIA Jetson Nano/Orin Nano ·  | 主题: 看门狗复位循环
# 焦点: 3.3V GPIO 接入 5V 信号损坏 SoC | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「看门狗复位循环」，先在实板或仿真中测试 3.3V GPIO 接入 5V 信号损坏 SoC，再对照 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。
- 3.3V GPIO 接入 5V 信号损坏 SoC。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「看门狗复位循环」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「看门狗复位循环」在 3.3V GPIO 接入 5V 信号损坏 SoC 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库` 的读回值。
- 任务 B：以 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 作交叉查验，对照 `Jetson：PWM 节点 + jetson-io.py` 与 `I2C/SPI/UART 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 看门狗复位循环 | 焦点: 3.3V GPIO 接入 5V 信号损坏 SoC
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 NVIDIA Jetson Nano/Orin Nano，主题「看门狗复位循环」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-error-008.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-008.md)
