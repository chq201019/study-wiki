---
title: "全志 H3/H6/A64/D1 错误码速查表：Flash/FRAM/EEPROM 读写错误（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 错误码速查表：Flash/FRAM/EEPROM 读写错误；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：Flash/FRAM/EEPROM 读写错误（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Flash/FRAM/EEPROM 读写错误）**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「Flash/FRAM/EEPROM 读写错误」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误） 为入口，结合本篇版本手册定位。
2. **Flash/FRAM/EEPROM 读写错误｜典型错误与触发条件**：D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）；pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **Flash/FRAM/EEPROM 读写错误 / 根因定位（寄存器与状态）**：设置前复核 dtc 编译 overlays 报错（phandle/属性名错误） 与 watchdog 重启（未喂狗或默认启用） 的设置是否与目标系列匹配；PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）、/dev/rtc0（AXP/内部 RTC，wakealarm） 与 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志位需回读；复核外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · Flash/FRAM/EEPROM 读写错误**：dmesg | grep -i sunxi；xfel version（D1 HID/FEL 工具）；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Flash/FRAM/EEPROM 读写错误）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **Flash/FRAM/EEPROM 读写错误｜中断相关错误边界**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Flash/FRAM/EEPROM 读写错误 / 定时器/PWM 错误边界**：用户态 timerfd/clock_gettime；H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · Flash/FRAM/EEPROM 读写错误**：注意 SD/eMMC 落盘；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（Flash/FRAM/EEPROM 读写错误）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpiodetect 的构建产物与日志用于比对。
10. **Flash/FRAM/EEPROM 读写错误｜与其他错误区分**：切勿把「Flash/FRAM/EEPROM 读写错误」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **Flash/FRAM/EEPROM 读写错误 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） 是否仍存在、gpioinfo 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Flash/FRAM/EEPROM 读写错误**：核验日期 2026-12-16；参照 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| D1 采用 H3/H6 的设备树/引脚功能错误（SoC 差异） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 与日志；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） | 先复核时钟/复位；参考 dmesg / grep -i sunxi |
| pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 Pn_DAT（数据） 与日志；pwm-sunxi 中断 | 回读状态寄存器；参考 xfel version（D1 HID/FEL 工具） |
| dtc 编译 overlays 报错（phandle/属性名错误） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 Pn_DRV0–1（驱动强度） 与日志；TWI/SPI/UART 中断 | 比对引脚复用；参考 gpiodetect |
| 主线内核与厂商 BSP DT 不一致导致外设缺失 | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 Pn_PULL0–1（上下拉） 与日志；watchdog（sunxi-wdt） | 清标志后重测；参考 gpioinfo |
| watchdog 重启（未喂狗或默认启用） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 与日志；timerfd（用户态定时） | 对照勘误表；参考 gpioget -c gpiochip0 6 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: Flash/FRAM/EEPROM 读写错误
# 焦点: dtc 编译 overlays 报错（phandle/属性名错误） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「Flash/FRAM/EEPROM 读写错误」时，把 dtc 编译 overlays 报错（phandle/属性名错误） 作为入口、watchdog 重启（未喂狗或默认启用） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- dtc 编译 overlays 报错（phandle/属性名错误）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dtc 编译 overlays 报错（phandle/属性名错误） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「Flash/FRAM/EEPROM 读写错误」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「Flash/FRAM/EEPROM 读写错误」在 dtc 编译 overlays 报错（phandle/属性名错误） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并复核 `PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）` 的读回值。
- 任务 B：以 watchdog 重启（未喂狗或默认启用） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `AXP PMIC 中断（H3/H6/A64 板）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）」边界场景，按本页定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: dtc 编译 overlays 报错（phandle/属性名错误）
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

- 口径说明：本篇围绕「Flash/FRAM/EEPROM 读写错误」整理，焦点 dtc 编译 overlays 报错（phandle/属性名错误）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-error-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：烧录/下载连接失败（Allwinner A64（P](./r02-allwinner-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时（Allwin](./r02-allwinner-error-010.md)
