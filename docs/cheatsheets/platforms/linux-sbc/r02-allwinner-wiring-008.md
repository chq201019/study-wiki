---
title: "全志 H3/H6/A64/D1 模块接线速查表：看门狗复位与外部复位电路（Allwinner A64（Pine64/Orange Pi Win））"
description: "全志 H3/H6/A64/D1 模块接线速查表：看门狗复位与外部复位电路；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：看门狗复位与外部复位电路（Allwinner A64（Pine64/Orange Pi Win））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位与外部复位电路｜模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））接「看门狗复位与外部复位电路」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以无源蜂鸣器（PWM 通道） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **看门狗复位与外部复位电路 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（PWM 通道） 或 I2C OLED（i2c-dev 与 DT i2c 节点）；以免占用启动/程序存储/USB/调试引脚；D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）、板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 可作候选但需复核复用。
3. **GPIO 设置与驱动方式 · 看门狗复位与外部复位电路**：PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 设置方向/上下拉/开漏/推挽；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 比对而非硬编码。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（看门狗复位与外部复位电路）**：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 AXP PMIC 中断（H3/H6/A64 板），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **看门狗复位与外部复位电路｜定时器/PWM 接线**：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；软件 PWM 精度低；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **看门狗复位与外部复位电路 / 电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 看门狗复位与外部复位电路**：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 U-Boot 环境变量），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（看门狗复位与外部复位电路）**：低功耗唤醒按键（gpio-keys wakeup-source） 与按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（i2c-dev 与 DT i2c 节点） 与无源蜂鸣器（PWM 通道） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **看门狗复位与外部复位电路｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；I2C/SPI/UART/TWI 复用引脚等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **看门狗复位与外部复位电路 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 xfel version（D1 HID/FEL 工具） 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 clock_gettime(CLOCK_MONOTONIC) 设置与实测频率。
11. **迁移与替换模块查验 · 看门狗复位与外部复位电路**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（看门狗复位与外部复位电路）**：核验日期 2026-12-16；基于 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（gpio-keys wakeup-source） | 无源蜂鸣器（PWM 通道） | 上拉/限流/去抖 | Allwinner A64（Pine64/Orange Pi Win）：查验引脚复用与 AXP PMIC 中断（H3/H6/A64 板） 边界 |
| 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 无源蜂鸣器（PWM 通道） | PWM 通道与频率 | Allwinner A64（Pine64/Orange Pi Win）：查验引脚复用与 gpio-keys 中断（DT） 边界 |
| 旋转编码器 EC11（两路 GPIO 中断事件） | 无源蜂鸣器（PWM 通道） | 独立供电共地 | Allwinner A64（Pine64/Orange Pi Win）：复核引脚复用与 libgpiod gpiomon 边沿事件边界 |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 无源蜂鸣器（PWM 通道） | 续流/电平转换 | Allwinner A64（Pine64/Orange Pi Win）：比对引脚复用与 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 边界 |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | 无源蜂鸣器（PWM 通道） | ADC 分压与参考 | Allwinner A64（Pine64/Orange Pi Win）：复核引脚复用与 pwm-sunxi 中断边界 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner A64（Pine64/Orange Pi Win） ·  | 主题: 看门狗复位与外部复位电路
# 焦点: 无源蜂鸣器（PWM 通道） | 工具版本: libgpiod 2.x / Linux 6.6+
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））的「看门狗复位与外部复位电路」场景，先锁定焦点资源无源蜂鸣器（PWM 通道） 与 I2C OLED（i2c-dev 与 DT i2c 节点），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- watchdog 重启（未喂狗或默认启用）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗复位与外部复位电路」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「看门狗复位与外部复位电路」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「看门狗复位与外部复位电路」在无源蜂鸣器（PWM 通道） 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并比对 `PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）` 的读回值。
- 任务 B：以 I2C OLED（i2c-dev 与 DT i2c 节点） 作交叉查验，对照 `设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm）` 与 `TWI/SPI/UART 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i sunxi` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 看门狗复位与外部复位电路 | 焦点: 无源蜂鸣器（PWM 通道）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的无源蜂鸣器（PWM 通道） 与 I2C OLED（i2c-dev 与 DT i2c 节点） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-wiring-009.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块（Allwinne](./r02-allwinner-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：模拟传感器 I2C/SPI 读取（Allwinn](./r02-allwinner-wiring-009.md)
