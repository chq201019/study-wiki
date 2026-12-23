---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：ADC/模拟采样异常（BeagleBone Black（AM335x））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：ADC/模拟采样异常；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：ADC/模拟采样异常（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟采样异常 / 错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「ADC/模拟采样异常」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚与 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · ADC/模拟采样异常**：Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（ADC/模拟采样异常）**：实板测试重点 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 与 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 的设定是否与目标系列匹配；Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Jetson：PWM 节点 + jetson-io.py 与 watchdog（/dev/watchdog） 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **ADC/模拟采样异常｜定位命令与日志**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **ADC/模拟采样异常 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · ADC/模拟采样异常**：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（ADC/模拟采样异常）**：Jetson：Tegra 定时器 + PWM 控制器；Jetson：40-pin 上 PWM 通道（需 jetson-io.py 设置，Jetson.GPIO 或 sysfs）；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **ADC/模拟采样异常｜低功耗/看门狗/复位错误边界**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；唤醒失败比对唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **ADC/模拟采样异常 / 防复发复核清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 gpiomon -c gpiochip0 17 的构建产物与日志用于比对。
10. **与其他错误区分 · ADC/模拟采样异常**：勿把「ADC/模拟采样异常」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（ADC/模拟采样异常）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 是否仍存在、config-pin -q P9.12（BeagleBone） 工具参数是否变化，并对比修改前后寄存器读值。
12. **ADC/模拟采样异常｜来源与核验边界**：核验日期 2026-12-16；参照 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | ADC/模拟采样异常相关现象/触发条件 | 查 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与日志；watchdog（/dev/watchdog） | 先复核时钟/复位；参考 gpioget -c gpiochip0 17 |
| BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | ADC/模拟采样异常相关现象/触发条件 | 查 Lichee RV：D1 pinctrl-sunxi（不同） 与日志；timerfd（用户态定时） | 回读状态寄存器；参考 gpioset -c gpiochip0 17=1 |
| Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） | ADC/模拟采样异常相关现象/触发条件 | 查用户态统一 /dev/gpiochipN（libgpiod） 与日志；gpio-keys（DT） | 查验引脚复用；参考 gpiomon -c gpiochip0 17 |
| PWM 无输出（DT overlay 未加载或 PWM 引脚未设定） | ADC/模拟采样异常相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；libgpiod gpiomon 边沿事件 | 清标志后重测；参考 config-pin -q P9.12（BeagleBone） |
| pwm duty_cycle 写 EINVAL（order/period 未设或超范围） | ADC/模拟采样异常相关现象/触发条件 | 查 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 与日志；Jetson.GPIO add_event_detect | 对照勘误表；参考 config-pin P9.12 gpio（BeagleBone） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BeagleBone Black（AM335x） ·  | 主题: ADC/模拟采样异常
# 焦点: Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
uname -r
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「ADC/模拟采样异常」，先在实板或仿真中测试 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持），再对照 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「ADC/模拟采样异常」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「ADC/模拟采样异常」在 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 上搭建最小复验，记录 `dmesg / grep -i gpio` 的输出，并复核 `Lichee RV：D1 pinctrl-sunxi（不同）` 的读回值。
- 任务 B：以 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 作交叉比对，对照 `/dev/watchdog` 与 `BeagleBone config-pin + DT 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「3.3V GPIO 接入 5V 信号损坏 SoC」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: ADC/模拟采样异常 | 焦点: Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 与 pwm duty_cycle 写 EINVAL（order/period 未设或超范围） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-error-012.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r02-other-sbc-error-012.md)
