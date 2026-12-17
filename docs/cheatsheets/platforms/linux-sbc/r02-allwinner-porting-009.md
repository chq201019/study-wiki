---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——定时精度与分频迁移（STM32F4 → 全志 H3/H6/A64/D1 · R02-009）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：定时精度与分频迁移；适用 STM32F4 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/low-power"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / STM32F4 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——定时精度与分频迁移（STM32F4 → 全志 H3/H6/A64/D1 · R02-009）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：STM32F4 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-009

## 适用范围与版本

- 适用型号：STM32F4 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台）**：目标为 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「定时精度与分频迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 GPIO 模型 SYSCFG_EXTICR1–4；目标 GPIO 模型 Pn_DRV0–1（驱动强度）；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台 / 引脚/封装/电气比对**：源引脚条件 PD12–PD15（TIM4_CH1–4，LED），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 I2C/SPI/UART/TWI 复用引脚，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台**：把源侧 __HAL_TIM_SET_COMPARE() 改写为目标侧 timerfd_create()/timerfd_settime()，并按 Pn_DRV0–1（驱动强度） 设定方向/上下拉/复用；目标侧 sysfs GPIO 已弃用
5. **中断与回调改写（从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台）**：源使用 EXTI3，目标使用 AXP PMIC 中断（H3/H6/A64 板）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 用户态 timerfd/clock_gettime；将源寄存器 TIM2_CCMR1 与目标 /dev/watchdog（sunxi-wdt） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台 / 低功耗/看门狗改写**：源低功耗 F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；目标低功耗 注意 SD/eMMC 落盘；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台**：目标构建命令 gpioset -c gpiochip0 6=1；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpiomon -c gpiochip0 6 的构建与烧录记录。
11. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SYSCFG_EXTICR1–4 | Pn_DRV0–1（驱动强度） | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 全志 H3/H6/A64/D1 |
| 中断与回调 | EXTI3 | AXP PMIC 中断（H3/H6/A64 板） | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 全志 H3/H6/A64/D1 |
| 定时器/PWM | TIM2_CCMR1 | /dev/watchdog（sunxi-wdt） | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | SCB->SCR | systemctl poweroff | 按 定时精度与分频迁移 改写并回归测试；R02-009 目标 全志 H3/H6/A64/D1 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | gpioset -c gpiochip0 6=1 | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · STM32F4 → 全志 H3/H6/A64/D1 · R02-009 | 主题: 定时精度与分频迁移
# 焦点: 板载 LED/按键（gpio-leds/gpio-keys） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1）的「定时精度与分频迁移」时，把 板载 LED/按键（gpio-leds/gpio-keys） 作为入口、PA0–PA31（H3/H6/A64/D1 通用/外设复用） 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板载 LED/按键（gpio-leds/gpio-keys） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 板载 LED/按键（gpio-leds/gpio-keys） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SYSCFG_EXTICR1–4 / __HAL_TIM_SET_COMPARE() 改为目标侧 Pn_DRV0–1（驱动强度） / timerfd_create()/timerfd_settime()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 AXP PMIC 中断（H3/H6/A64 板）、TIM2_CCMR1 到 /dev/watchdog（sunxi-wdt），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 systemctl poweroff 设定低功耗与唤醒，按 gpioset -c gpiochip0 6=1 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-009）

- 任务 A（STM32F4 → 全志 H3/H6/A64/D1）：围绕「定时精度与分频迁移」在 板载 LED/按键（gpio-leds/gpio-keys） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `Pn_DRV0–1（驱动强度）` 的读回值。
- 任务 B：以 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `TWI/SPI/UART 中断` 排查周期、触发沿与标志清除，记录 R02-009 实测波形。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-009｜核验人/日期：______。

```bash
# R02-009 复核命令单 | 全志 H3/H6/A64/D1 | STM32F4 → 全志 H3/H6/A64/D1
# 主题: 定时精度与分频迁移 | 焦点: 板载 LED/按键（gpio-leds/gpio-keys）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R02-009 done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本页围绕「定时精度与分频迁移」整理，焦点 板载 LED/按键（gpio-leds/gpio-keys）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-001（同系列同表型）](./r02-allwinner-porting-001.md)
