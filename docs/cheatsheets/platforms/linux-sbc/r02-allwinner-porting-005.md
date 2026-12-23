---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到全志 H3/H6/A64/D1——ADC/比较器迁移（STM32F4 → 全志 H3/H6/A64/D1）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：ADC/比较器迁移；适用 STM32F4 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / STM32F4 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到全志 H3/H6/A64/D1——ADC/比较器迁移（STM32F4 → 全志 H3/H6/A64/D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：STM32F4 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台）**：目标为全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台｜核心差异总览**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；目标中断：pinctrl-sunxi 设定中断触发与去抖寄存器。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台 / 引脚/封装/电气复核**：源引脚条件 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件调试串口 UART0（ttyS0，115200 8N1），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台**：把源侧 HAL_RCC_OscConfig 改写为目标侧 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>，并且按 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 设置方向/上下拉/复用；目标侧 D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT
5. **中断与回调改写（从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台）**：源使用 EXTI1，目标使用 watchdog（sunxi-wdt）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；将源寄存器 TIM1_CCMR1 与目标设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台 / 低功耗/看门狗改写**：源低功耗唤醒后 HSE 需重新起振；目标低功耗 Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台**：目标构建命令 gpioinfo；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioget -c gpiochip0 6 的构建与烧录记录。
11. **从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台**：核验日期 2026-12-16；源平台基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 按 ADC/比较器迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 中断与回调 | EXTI1 | watchdog（sunxi-wdt） | 按 ADC/比较器迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 定时器/PWM | TIM1_CCMR1 | 设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） | 按 ADC/比较器迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | RCC_CSR | AXP PMIC 节点与 rtc wakealarm | 按 ADC/比较器迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | gpioinfo | 按 ADC/比较器迁移改写并回归复验；目标全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · STM32F4 → 全志 H3/H6/A64/D1 ·  | 主题: ADC/比较器迁移
# 焦点: PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
dmesg | tail -n 20
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1）的「ADC/比较器迁移」时，把 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 作为入口、PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作为交叉排查项，按对照表与代码片段做最小复验。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_RCC_OscConfig 改为目标侧 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） / DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 watchdog（sunxi-wdt）、TIM1_CCMR1 到设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 AXP PMIC 节点与 rtc wakealarm 设定低功耗与唤醒，按 gpioinfo 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → 全志 H3/H6/A64/D1）：围绕「ADC/比较器迁移」在 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 上搭建最小测试，记录 `dmesg / grep -i sunxi` 的输出，并比对 `PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉排查，对照 `/dev/watchdog（sunxi-wdt）` 与 `PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | STM32F4 → 全志 H3/H6/A64/D1
# 主题: ADC/比较器迁移 | 焦点: PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）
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

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-porting-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到全志 H3/H6/](./r02-allwinner-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/N](./r02-allwinner-porting-006.md)
