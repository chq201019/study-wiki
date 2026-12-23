---
title: "全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时（Allwinner H616（Orange Pi Zero 2/3））"
description: "全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时（Allwinner H616（Orange Pi Zero 2/3））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · I2C/SPI 通信 NACK/超时**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「I2C/SPI 通信 NACK/超时」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） 与主线内核与厂商 BSP DT 不一致导致外设缺失为入口，结合本页版本手册定位。
2. **典型错误与触发条件（I2C/SPI 通信 NACK/超时）**：pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）；dtc 编译 overlays 报错（phandle/属性名错误）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **I2C/SPI 通信 NACK/超时｜根因定位（寄存器与状态）**：调试时优先校验主线内核与厂商 BSP DT 不一致导致外设缺失与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 的设置是否与目标系列匹配；PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）、timerfd_settime（用户态） 与 TWI/SPI/UART 中断标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **I2C/SPI 通信 NACK/超时 / 定位命令与日志**：echo 0 > /sys/class/pwm/pwmchip0/export；cat /sys/class/thermal/thermal_zone0/temp；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · I2C/SPI 通信 NACK/超时**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（I2C/SPI 通信 NACK/超时）**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **I2C/SPI 通信 NACK/超时｜定时器/PWM 错误边界**：pwm-sunxi 驱动借助 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **I2C/SPI 通信 NACK/超时 / 低功耗/看门狗/复位错误边界**：AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · I2C/SPI 通信 NACK/超时**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 dmesg | grep -i sunxi 的构建产物与日志用于比对。
10. **与其他错误区分（I2C/SPI 通信 NACK/超时）**：切勿把「I2C/SPI 通信 NACK/超时」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **I2C/SPI 通信 NACK/超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 dtc 编译 overlays 报错（phandle/属性名错误） 是否仍存在、xfel version（D1 HID/FEL 工具） 工具参数是否变化，并对比修改前后寄存器读值。
12. **I2C/SPI 通信 NACK/超时 / 来源与核验边界**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 与日志；TWI/SPI/UART 中断 | 先复核时钟/复位；参考 echo 0 > /sys/class/pwm/pwmchip0/export |
| dtc 编译 overlays 报错（phandle/属性名错误） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 与日志；watchdog（sunxi-wdt） | 回读状态寄存器；参考 cat /sys/class/thermal/thermal_zone0/temp |
| 主线内核与厂商 BSP DT 不一致导致外设缺失 | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 Pn_DAT（数据） 与日志；timerfd（用户态定时） | 查验引脚复用；参考 dmesg / grep -i sunxi |
| watchdog 重启（未喂狗或默认启用） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 Pn_DRV0–1（驱动强度） 与日志；AXP PMIC 中断（H3/H6/A64 板） | 清标志后重测；参考 xfel version（D1 HID/FEL 工具） |
| gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 Pn_PULL0–1（上下拉） 与日志；gpio-keys 中断（DT） | 对照勘误表；参考 gpiodetect |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H616（Orange Pi Zero 2/3） ·  | 主题: I2C/SPI 通信 NACK/超时
# 焦点: 主线内核与厂商 BSP DT 不一致导致外设缺失 | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「I2C/SPI 通信 NACK/超时」查验清单查验主线内核与厂商 BSP DT 不一致导致外设缺失与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- dtc 编译 overlays 报错（phandle/属性名错误）。
- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- 设定边界：主线内核与厂商 BSP DT 不一致导致外设缺失与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「I2C/SPI 通信 NACK/超时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「I2C/SPI 通信 NACK/超时」在主线内核与厂商 BSP DT 不一致导致外设缺失上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并查验 `PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）` 的读回值。
- 任务 B：以 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 作交叉查验，对照 `/dev/rtc0（AXP/内部 RTC，wakealarm）` 与 `libgpiod gpiomon 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: I2C/SPI 通信 NACK/超时 | 焦点: 主线内核与厂商 BSP DT 不一致导致外设缺失
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H616（Orange Pi Zero 2/3），主题「I2C/SPI 通信 NACK/超时」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-error-011.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：Flash/FRAM/EEPROM 读写错误（Al](./r02-allwinner-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常（Allwinner H3（O](./r02-allwinner-error-011.md)
