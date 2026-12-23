---
title: "全志 H3/H6/A64/D1 模块接线速查表：旋转编码器 + 定时器正交解码（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 模块接线速查表：旋转编码器 + 定时器正交解码；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 全志 H3/H6/A64/D1 模块接线速查表：旋转编码器 + 定时器正交解码（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））接「旋转编码器 + 定时器正交解码」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 或 PWM 调光 LED（pwm-sunxi 通道 + DT）；以免占用启动/程序存储/USB/调试引脚；I2C/SPI/UART/TWI 复用引脚、PWM 复用引脚（pwm0/pwmX，按板级 DT） 可作候选但需查验复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：Pn_DRV0–1（驱动强度） 设置方向/上下拉/开漏/推挽；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 pwm-sunxi 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：AXP PMIC RTC/唤醒；软件 PWM 精度低；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 查明；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 AXP PMIC 节点与 rtc wakealarm），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：SPI TFT（spidev + GPIO 控制） 与超声波 HC-SR04（GPIO + 分压） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（pwm-sunxi 通道 + DT） 与按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为比对**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；3.3V/5V/GND 排针引脚等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 ls /sys/class/pwm/ 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） 设置与实测频率。
11. **迁移与替换模块比对 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；基于 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO 控制） | 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 上拉/限流/去抖 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）：复核引脚复用与 pwm-sunxi 中断边界 |
| 超声波 HC-SR04（GPIO + 分压） | 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | PWM 通道与频率 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）：比对引脚复用与 TWI/SPI/UART 中断边界 |
| 1-Wire 温度（DT w1-gpio + GPIO4 等） | 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 独立供电共地 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）：比对引脚复用与 watchdog（sunxi-wdt） 边界 |
| 红外接收/发射（PWM/GPIO + lirc/DT） | 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 续流/电平转换 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）：比对引脚复用与 timerfd（用户态定时） 边界 |
| 低功耗唤醒按键（gpio-keys wakeup-source） | 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | ADC 分压与参考 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）：比对引脚复用与 AXP PMIC 中断（H3/H6/A64 板） 边界 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: 旋转编码器 + 定时器正交解码
# 焦点: 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
```

## 使用与核验建议

本页面向全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 与 PWM 调光 LED（pwm-sunxi 通道 + DT），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「旋转编码器 + 定时器正交解码」在按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并复核 `Pn_DRV0–1（驱动强度）` 的读回值。
- 任务 B：以 PWM 调光 LED（pwm-sunxi 通道 + DT） 作交叉查验，对照 `/dev/watchdog（sunxi-wdt）` 与 `gpio-keys 中断（DT）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 按键（GPIO17 等 + DT gpio-keys 或 gpiomon）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-wiring-005.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：电机驱动 A4988/TB6612（Allwin](./r02-allwinner-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：中断按键与低功耗唤醒（Allwinner H61](./r02-allwinner-wiring-005.md)
