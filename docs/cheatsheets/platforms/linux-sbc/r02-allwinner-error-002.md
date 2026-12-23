---
title: "全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（Allwinner H6（Orange Pi 3/One Plus））"
description: "全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（Allwinner H6（Orange Pi 3/One Plus））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 与 pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复） 为入口，结合本页版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实 pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复） 与 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 的设定是否与目标系列匹配；Pn_DRV0–1（驱动强度）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：AXP PMIC RTC/唤醒；Linux sysfs `/sys/class/pwm/pwmchipN`；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 核实；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 echo 0 > /sys/class/pwm/pwmchip0/export 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 是否仍存在、cat /sys/class/thermal/thermal_zone0/temp 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Pn_DRV0–1（驱动强度） 与日志；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） | 先复核时钟/复位；参考 cat /sys/kernel/debug/pinctrl/*/pinmux-pins |
| gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Pn_PULL0–1（上下拉） 与日志；pwm-sunxi 中断 | 回读状态寄存器；参考 ls /sys/class/pwm/ |
| pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 与日志；TWI/SPI/UART 中断 | 复核引脚复用；参考 echo 0 > /sys/class/pwm/pwmchip0/export |
| PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与日志；watchdog（sunxi-wdt） | 清标志后重测；参考 cat /sys/class/thermal/thermal_zone0/temp |
| D1 采用 H3/H6 的设备树/引脚功能错误（SoC 差异） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 与日志；timerfd（用户态定时） | 对照勘误表；参考 dmesg / grep -i sunxi |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H6（Orange Pi 3/One Plus） ·  | 主题: GPIO 输出无效/引脚占用
# 焦点: pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H6（Orange Pi 3/One Plus） 的「GPIO 输出无效/引脚占用」查验清单比对 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 与 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- 设置边界：pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 与 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「GPIO 输出无效/引脚占用」在 pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复） 上搭建最小复验，记录 `gpioset -c gpiochip0 6=1` 的输出，并比对 `Pn_DRV0–1（驱动强度）` 的读回值。
- 任务 B：以 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `AXP PMIC 中断（H3/H6/A64 板）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc 编译 overlays 报错（phandle/属性名错误）」边界场景，按本页定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: GPIO 输出无效/引脚占用 | 焦点: pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复） 与 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-error-003.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：段错误/崩溃与栈溢出（Allwinner H3（O](./r02-allwinner-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：中断不进与中断风暴（Allwinner A64（P](./r02-allwinner-error-003.md)
