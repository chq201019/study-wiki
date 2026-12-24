---
title: "RK3568/RK3566/RK3588 错误码速查表：中断不进与中断风暴（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3568/RK3566/RK3588 错误码速查表：中断不进与中断风暴；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：中断不进与中断风暴（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 与 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 为入口，结合本页版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）；设备树编译失败（dtc: ERROR (phandle_references)）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 的设定是否与目标系列匹配；/sys/kernel/debug/pinctrl/、timerfd_settime（用户态） 与 timerfd（用户态定时） 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **中断不进与中断风暴｜定位命令与日志**：gpioget -c gpiochip0 42；gpioset -c gpiochip0 42=1；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 中断不进与中断风暴**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：用户态 timerfd/clock_gettime；RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpiomon -c gpiochip0 42 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验设备树编译失败（dtc: ERROR (phandle_references)） 是否仍存在、dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；参照 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） | 中断不进与中断风暴相关现象/触发条件 | 查 /sys/kernel/debug/pinctrl/ 与日志；timerfd（用户态定时） | 先复核时钟/复位；参考 gpioget -c gpiochip0 42 |
| 设备树编译失败（dtc: ERROR (phandle_references)） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_SWPORT_DR_H/L（数据） 与日志；rk808/rk806 PMIC 中断 | 回读状态寄存器；参考 gpioset -c gpiochip0 42=1 |
| overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_SWPORT_DDR_H/L（方向） 与日志；gpio-keys 中断（设备树） | 复核引脚复用；参考 gpiomon -c gpiochip0 42 |
| Mainline 与 BSP 设备树引脚编号/外设可用性不同 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 与日志；libgpiod gpiomon 边沿事件 | 清标志后重测；参考 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts |
| gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失） | 中断不进与中断风暴相关现象/触发条件 | 查 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与日志；GPIO0–GPIO4 IRQ 汇总到 GIC | 对照勘误表；参考 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588（Rock 5B / Orange Pi 5） ·  | 主题: 中断不进与中断风暴
# 焦点: overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
uname -r
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「中断不进与中断风暴」，先在实板或仿真中测试 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载），再对照 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「中断不进与中断风暴」在 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 上搭建最小测试，记录 `dmesg / grep -i pinctrl` 的输出，并查验 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 作交叉排查，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `pwm-rockchip 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 中断不进与中断风暴 | 焦点: overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-error-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（RK356](./r02-rockchip-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：定时器/PWM 无输出（RK3588S（](./r02-rockchip-error-004.md)
