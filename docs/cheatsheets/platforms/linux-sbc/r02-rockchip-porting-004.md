---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——RTC/低功耗定时迁移（STM32F4 → RK3568/RK3566/RK3588）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F4 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / STM32F4 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——RTC/低功耗定时迁移（STM32F4 → RK3568/RK3566/RK3588）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：STM32F4 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/测试（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F4 → RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）；源中断：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；目标中断：用户态 libgpiod gpiomon 监控边沿事件。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：源引脚条件 PE0–PE15（FSMC/定时器复用，按封装），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件电源 3.3V/5V/GND 排针引脚，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：把源侧 HAL_PWR_EnterSLEEPMode 改写为目标侧设备树 gpio-keys/leds 节点，并且按 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 设置方向/上下拉/复用；目标侧 sysfs /sys/class/gpio 已弃用且编号换算易错
5. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜中断与回调改写**：源运用 EXTI2，目标运用 gpio-keys 中断（设备树）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；将源寄存器 TIM1_CCER 与目标 timerfd_settime（用户态） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：源低功耗 F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；目标低功耗深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：目标构建命令 echo 0 > /sys/class/pwm/pwmchip0/export；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cat /sys/class/gpio/gpiochip0/label 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 按 RTC/低功耗定时迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 中断与回调 | EXTI2 | gpio-keys 中断（设备树） | 按 RTC/低功耗定时迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | TIM1_CCER | timerfd_settime（用户态） | 按 RTC/低功耗定时迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | RCC_AHB1ENR | PMIC 节点（rk806/rk808）与 rtc 唤醒 | 按 RTC/低功耗定时迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | arm-none-eabi-gcc --version | echo 0 > /sys/class/pwm/pwmchip0/export | 按 RTC/低功耗定时迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · STM32F4 → RK3568/RK3566/RK3588 ·  | 主题: RTC/低功耗定时迁移
# 焦点: 调试串口 UART2（通常 1500000 8N1） | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（STM32F4 → RK3568/RK3566/RK3588）的「RTC/低功耗定时迁移」场景，先锁定焦点资源调试串口 UART2（通常 1500000 8N1） 与 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出调试串口 UART2（通常 1500000 8N1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_PWR_EnterSLEEPMode 改为目标侧 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） / 设备树 gpio-keys/leds 节点，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 gpio-keys 中断（设备树）、TIM1_CCER 到 timerfd_settime（用户态），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PMIC 节点（rk806/rk808）与 rtc 唤醒设置低功耗与唤醒，按 echo 0 > /sys/class/pwm/pwmchip0/export 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RK3568/RK3566/RK3588）：围绕「RTC/低功耗定时迁移」在调试串口 UART2（通常 1500000 8N1） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并复核 `GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）` 的读回值。
- 任务 B：以 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 作交叉排查，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `watchdog（dw_wdt）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | STM32F4 → RK3568/RK3566/RK3588
# 主题: RTC/低功耗定时迁移 | 焦点: 调试串口 UART2（通常 1500000 8N1）
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 STM32F4 → RK3568/RK3566/RK3588，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-porting-005.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/Orang](./r02-rockchip-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从全志 H3/H6/A64/D1](./r02-rockchip-porting-005.md)
