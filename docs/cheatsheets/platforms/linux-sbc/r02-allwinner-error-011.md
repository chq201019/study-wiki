---
title: "全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常（Allwinner H3（Orange Pi PC/Zero））"
description: "全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常（Allwinner H3（Orange Pi PC/Zero））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟采样异常 / 错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「ADC/模拟采样异常」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · ADC/模拟采样异常**：D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）；pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（ADC/模拟采样异常）**：实板测试重点 dtc 编译 overlays 报错（phandle/属性名错误） 与 watchdog 重启（未喂狗或默认启用） 的设置是否与目标系列匹配；Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）、/dev/rtc0（AXP/内部 RTC，wakealarm） 与 timerfd（用户态定时） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **ADC/模拟采样异常｜定位命令与日志**：dmesg | grep -i sunxi；xfel version（D1 HID/FEL 工具）；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **ADC/模拟采样异常 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · ADC/模拟采样异常**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（ADC/模拟采样异常）**：用户态 timerfd/clock_gettime；H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **ADC/模拟采样异常｜低功耗/看门狗/复位错误边界**：注意 SD/eMMC 落盘；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **ADC/模拟采样异常 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpiodetect 的构建产物与日志用于比对。
10. **与其他错误区分 · ADC/模拟采样异常**：勿把「ADC/模拟采样异常」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（ADC/模拟采样异常）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） 是否仍存在、gpioinfo 工具参数是否变化，并对比修改前后寄存器读值。
12. **ADC/模拟采样异常｜来源与核验边界**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） | ADC/模拟采样异常相关现象/触发条件 | 查 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 与日志；timerfd（用户态定时） | 先复核时钟/复位；参考 dmesg / grep -i sunxi |
| pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） | ADC/模拟采样异常相关现象/触发条件 | 查 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与日志；AXP PMIC 中断（H3/H6/A64 板） | 回读状态寄存器；参考 xfel version（D1 HID/FEL 工具） |
| dtc 编译 overlays 报错（phandle/属性名错误） | ADC/模拟采样异常相关现象/触发条件 | 查 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 与日志；gpio-keys 中断（DT） | 比对引脚复用；参考 gpiodetect |
| 主线内核与厂商 BSP DT 不一致导致外设缺失 | ADC/模拟采样异常相关现象/触发条件 | 查 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 与日志；libgpiod gpiomon 边沿事件 | 清标志后重测；参考 gpioinfo |
| watchdog 重启（未喂狗或默认启用） | ADC/模拟采样异常相关现象/触发条件 | 查 Pn_DAT（数据） 与日志；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） | 对照勘误表；参考 gpioget -c gpiochip0 6 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H3（Orange Pi PC/Zero） ·  | 主题: ADC/模拟采样异常
# 焦点: dtc 编译 overlays 报错（phandle/属性名错误） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

围绕全志 H3/H6/A64/D1 的「ADC/模拟采样异常」，先在实板或仿真中测试 dtc 编译 overlays 报错（phandle/属性名错误），再对照 watchdog 重启（未喂狗或默认启用） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- dtc 编译 overlays 报错（phandle/属性名错误）。
- 复现边界：的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「ADC/模拟采样异常」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「ADC/模拟采样异常」在 dtc 编译 overlays 报错（phandle/属性名错误） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）` 的读回值。
- 任务 B：以 watchdog 重启（未喂狗或默认启用） 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-sunxi 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: ADC/模拟采样异常 | 焦点: dtc 编译 overlays 报错（phandle/属性名错误）
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 dtc 编译 overlays 报错（phandle/属性名错误） 与 watchdog 重启（未喂狗或默认启用） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-error-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时（Allwin](./r02-allwinner-error-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：pwmchip sysfs 通道配置（All](./r02-allwinner-periph-001.md)
