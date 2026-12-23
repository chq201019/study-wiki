---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——GPIO 与引脚映射迁移（STM32F4 → RK3568/RK3566/RK3588）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：GPIO 与引脚映射迁移；适用 STM32F4 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/interrupt"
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

# RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——GPIO 与引脚映射迁移（STM32F4 → RK3568/RK3566/RK3588）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：STM32F4 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F4 → RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「GPIO 与引脚映射迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）；源中断：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；目标中断：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：源引脚条件 PA13/PA14（SWDIO/SWCLK），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")，并按 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 设定方向/上下拉/复用；目标侧内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度
5. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 中断与回调改写**：源运用 EXTI0，目标运用 gpio-keys 中断（设备树）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器用户态 timerfd/clock_gettime；将源寄存器 TIM2_ARR 与目标 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：源低功耗 Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；目标低功耗 Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建改写**：目标构建命令 gpiodetect；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioinfo 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 按 GPIO 与引脚映射迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 中断与回调 | EXTI0 | gpio-keys 中断（设备树） | 按 GPIO 与引脚映射迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | TIM2_ARR | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按 GPIO 与引脚映射迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | RCC_AHB1ENR | /sys/devices/system/cpu/cpu*/cpufreq/ | 按 GPIO 与引脚映射迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | arm-none-eabi-gcc --version | gpiodetect | 按 GPIO 与引脚映射迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · STM32F4 → RK3568/RK3566/RK3588 ·  | 主题: GPIO 与引脚映射迁移
# 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「GPIO 与引脚映射迁移」，先在实板或仿真中复验 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），再对照 PWM 引脚（pwmXmY 复用） 与下方表格完成设置复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_GPIO_EXTI_Callback 改为目标侧 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） / libgpiod v2: gpiod_chip_open("/dev/gpiochip0")，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 gpio-keys 中断（设备树）、TIM2_ARR 到 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/devices/system/cpu/cpu*/cpufreq/ 设定低功耗与唤醒，按 gpiodetect 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → RK3568/RK3566/RK3588）：围绕「GPIO 与引脚映射迁移」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小测试，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并复核 `GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）` 的读回值。
- 任务 B：以 PWM 引脚（pwmXmY 复用） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `watchdog（dw_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树编译失败（dtc: ERROR (phandle_references)）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i pinctrl` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | STM32F4 → RK3568/RK3566/RK3588
# 主题: GPIO 与引脚映射迁移 | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 PWM 引脚（pwmXmY 复用） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-porting-001.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK35](./r02-rockchip-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：CMake/Kconfig 配置（R](./r02-rockchip-toolchain-001.md)
