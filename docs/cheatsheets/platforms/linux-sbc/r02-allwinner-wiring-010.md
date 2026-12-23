---
title: "全志 H3/H6/A64/D1 模块接线速查表：RTC/时钟模块与唤醒接线（Allwinner H616（Orange Pi Zero 2/3））"
description: "全志 H3/H6/A64/D1 模块接线速查表：RTC/时钟模块与唤醒接线；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 全志 H3/H6/A64/D1 模块接线速查表：RTC/时钟模块与唤醒接线（Allwinner H616（Orange Pi Zero 2/3））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · RTC/时钟模块与唤醒接线**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））接「RTC/时钟模块与唤醒接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以 PWM 调光 LED（pwm-sunxi 通道 + DT） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（RTC/时钟模块与唤醒接线）**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（pwm-sunxi 通道 + DT） 或无源蜂鸣器（PWM 通道）；以免占用启动/程序存储/USB/调试引脚；D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）、板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 可作候选但需查验复用。
3. **RTC/时钟模块与唤醒接线｜GPIO 设定与驱动方式**：PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 设定方向/上下拉/开漏/推挽；sysfs GPIO 已弃用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **RTC/时钟模块与唤醒接线 / 中断与去抖接线**：pinctrl-sunxi 设置中断触发与去抖寄存器用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 libgpiod gpiomon 边沿事件，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · RTC/时钟模块与唤醒接线**：AXP PMIC RTC/唤醒；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（RTC/时钟模块与唤醒接线）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **RTC/时钟模块与唤醒接线｜低功耗与唤醒接线**：深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 查明；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 systemctl poweroff），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **RTC/时钟模块与唤醒接线 / 多模块引脚冲突规划**：1-Wire 温度（DT w1-gpio + GPIO4 等） 与红外接收/发射（PWM/GPIO + lirc/DT） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（PWM 通道） 与 PWM 调光 LED（pwm-sunxi 通道 + DT） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · RTC/时钟模块与唤醒接线**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；I2C/SPI/UART/TWI 复用引脚等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（RTC/时钟模块与唤醒接线）**：先断开负载测 VCC/GND/信号电平，再接模块用 cat /sys/class/thermal/thermal_zone0/temp 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /dev/watchdog（sunxi-wdt） 设置与实测频率。
11. **RTC/时钟模块与唤醒接线｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **RTC/时钟模块与唤醒接线 / 来源与核验边界**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 1-Wire 温度（DT w1-gpio + GPIO4 等） | PWM 调光 LED（pwm-sunxi 通道 + DT） | 上拉/限流/去抖 | Allwinner H616（Orange Pi Zero 2/3）：查验引脚复用与 libgpiod gpiomon 边沿事件边界 |
| 红外接收/发射（PWM/GPIO + lirc/DT） | PWM 调光 LED（pwm-sunxi 通道 + DT） | PWM 通道与频率 | Allwinner H616（Orange Pi Zero 2/3）：比对引脚复用与 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 边界 |
| 低功耗唤醒按键（gpio-keys wakeup-source） | PWM 调光 LED（pwm-sunxi 通道 + DT） | 独立供电共地 | Allwinner H616（Orange Pi Zero 2/3）：复核引脚复用与 pwm-sunxi 中断边界 |
| 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | PWM 调光 LED（pwm-sunxi 通道 + DT） | 续流/电平转换 | Allwinner H616（Orange Pi Zero 2/3）：查验引脚复用与 TWI/SPI/UART 中断边界 |
| 旋转编码器 EC11（两路 GPIO 中断事件） | PWM 调光 LED（pwm-sunxi 通道 + DT） | ADC 分压与参考 | Allwinner H616（Orange Pi Zero 2/3）：比对引脚复用与 watchdog（sunxi-wdt） 边界 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H616（Orange Pi Zero 2/3） ·  | 主题: RTC/时钟模块与唤醒接线
# 焦点: PWM 调光 LED（pwm-sunxi 通道 + DT） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「RTC/时钟模块与唤醒接线」复核清单比对 PWM 调光 LED（pwm-sunxi 通道 + DT） 与无源蜂鸣器（PWM 通道），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 设定边界：PWM 调光 LED（pwm-sunxi 通道 + DT） 与无源蜂鸣器（PWM 通道） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「RTC/时钟模块与唤醒接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「RTC/时钟模块与唤醒接线」在 PWM 调光 LED（pwm-sunxi 通道 + DT） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并查验 `PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）` 的读回值。
- 任务 B：以无源蜂鸣器（PWM 通道） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: RTC/时钟模块与唤醒接线 | 焦点: PWM 调光 LED（pwm-sunxi 通道 + DT）
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H616（Orange Pi Zero 2/3），主题「RTC/时钟模块与唤醒接线」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-wiring-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：模拟传感器 I2C/SPI 读取（Allwinn](./r02-allwinner-wiring-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：低功耗进入与唤醒 API（libgp](./r02-linux-tools-api-001.md)
