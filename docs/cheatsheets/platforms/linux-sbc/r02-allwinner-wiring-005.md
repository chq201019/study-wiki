---
title: "全志 H3/H6/A64/D1 模块接线速查表：中断按键与低功耗唤醒（Allwinner H616（Orange Pi Zero 2/3））"
description: "全志 H3/H6/A64/D1 模块接线速查表：中断按键与低功耗唤醒；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 模块接线速查表：中断按键与低功耗唤醒（Allwinner H616（Orange Pi Zero 2/3））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以 I2C OLED（i2c-dev 与 DT i2c 节点） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（i2c-dev 与 DT i2c 节点） 或超声波 HC-SR04（GPIO + 分压）；防止占用启动/程序存储/USB/调试引脚；PE0–PE31（H3/H6/A64）、PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：Pn_PULL0–1（上下拉） 设定方向/上下拉/开漏/推挽；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 watchdog（sunxi-wdt），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：用户态 timerfd/clock_gettime；软件 PWM 精度低；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：注意 SD/eMMC 落盘；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 AXP PMIC 节点与 rtc wakealarm），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：旋转编码器 EC11（两路 GPIO 中断事件） 与 PWM 调光 LED（pwm-sunxi 通道 + DT） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（GPIO + 分压） 与 I2C OLED（i2c-dev 与 DT i2c 节点） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PG0–PG31（H3/H6/A64/D1） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpioinfo 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（两路 GPIO 中断事件） | I2C OLED（i2c-dev 与 DT i2c 节点） | 上拉/限流/去抖 | Allwinner H616（Orange Pi Zero 2/3）：查验引脚复用与 watchdog（sunxi-wdt） 边界 |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | I2C OLED（i2c-dev 与 DT i2c 节点） | PWM 通道与频率 | Allwinner H616（Orange Pi Zero 2/3）：复核引脚复用与 timerfd（用户态定时） 边界 |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | I2C OLED（i2c-dev 与 DT i2c 节点） | 独立供电共地 | Allwinner H616（Orange Pi Zero 2/3）：比对引脚复用与 AXP PMIC 中断（H3/H6/A64 板） 边界 |
| 无源蜂鸣器（PWM 通道） | I2C OLED（i2c-dev 与 DT i2c 节点） | 续流/电平转换 | Allwinner H616（Orange Pi Zero 2/3）：查验引脚复用与 gpio-keys 中断（DT） 边界 |
| 继电器模块（GPIO + 三极管/光耦） | I2C OLED（i2c-dev 与 DT i2c 节点） | ADC 分压与参考 | Allwinner H616（Orange Pi Zero 2/3）：复核引脚复用与 libgpiod gpiomon 边沿事件边界 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H616（Orange Pi Zero 2/3） ·  | 主题: 中断按键与低功耗唤醒
# 焦点: I2C OLED（i2c-dev 与 DT i2c 节点） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
dmesg | tail -n 20
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））的「中断按键与低功耗唤醒」时，把 I2C OLED（i2c-dev 与 DT i2c 节点） 作为入口、超声波 HC-SR04（GPIO + 分压） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C OLED（i2c-dev 与 DT i2c 节点） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「中断按键与低功耗唤醒」在 I2C OLED（i2c-dev 与 DT i2c 节点） 上搭建最小测试，记录 `dmesg / grep -i sunxi` 的输出，并比对 `Pn_PULL0–1（上下拉）` 的读回值。
- 任务 B：以超声波 HC-SR04（GPIO + 分压） 作交叉复核，对照 `/dev/watchdog（sunxi-wdt）` 与 `PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（i2c-dev 与 DT i2c 节点）
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 I2C OLED（i2c-dev 与 DT i2c 节点） 与超声波 HC-SR04（GPIO + 分压） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-wiring-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：旋转编码器 + 定时器正交解码（Allwinne](./r02-allwinner-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：多模块共地与电源分配（Allwinner H3（](./r02-allwinner-wiring-006.md)
