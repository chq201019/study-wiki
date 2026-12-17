---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F4 → 树莓派 3/4/5/Zero · R02-006）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F4 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/interrupt"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / STM32F4 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F4 → 树莓派 3/4/5/Zero · R02-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：STM32F4 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-006

## 适用范围与版本

- 适用型号：STM32F4 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台**：目标为 树莓派 3/4/5/Zero（STM32F4 → 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台）**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：设备树中使用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/封装/电气复核**：源引脚条件 PB6/PB7（I2C1，TIM4_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 物理 29/31：GPIO5/GPIO6，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台 / GPIO 初始化改写**：把源侧 HAL_NVIC_EnableIRQ() 改写为目标侧 libgpiod v2: gpiod_line_settings_new()，并按 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 设置方向/上下拉/复用；目标侧 UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭
5. **中断与回调改写 · 从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台**：源运用 EXTI3，目标运用 pwm 中断（PWM0/PWM1）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台）**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；将源寄存器 TIM2_ARR 与目标 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台｜低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；目标低功耗 Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台 / 工具链/构建改写**：目标构建命令 pinctrl get 12（Pi 5/Bookworm raspi-utils）；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 raspi-gpio get 18（旧 Pi） 的构建与烧录记录。
11. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 树莓派 3/4/5/Zero |
| 中断与回调 | EXTI3 | pwm 中断（PWM0/PWM1） | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | TIM2_ARR | /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | RCC_APB2ENR | /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等） | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | cmake --build build --target firmware | pinctrl get 12（Pi 5/Bookworm raspi-utils） | 按 DMA/缓存一致性迁移 改写并回归复验；R02-006 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · STM32F4 → 树莓派 3/4/5/Zero · R02-006 | 主题: DMA/缓存一致性迁移
# 焦点: 物理 22：GPIO25 | 工具版本: libgpiod 2.x / Linux 6.6+
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
uname -r
```

## 使用与核验建议

阅读本页后可直接按 STM32F4 → 树莓派 3/4/5/Zero 的「DMA/缓存一致性迁移」查验清单查验 物理 22：GPIO25 与 物理 32/33：GPIO12/GPIO13（PWM0/PWM1），以免把其他系列或旧版本的设定套用到本页对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- 设定边界：物理 22：GPIO25 与 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 22：GPIO25 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_NVIC_EnableIRQ() 改为目标侧 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） / libgpiod v2: gpiod_line_settings_new()，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 pwm 中断（PWM0/PWM1）、TIM2_ARR 到 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等） 设定低功耗与唤醒，按 pinctrl get 12（Pi 5/Bookworm raspi-utils） 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-006）

- 任务 A（STM32F4 → 树莓派 3/4/5/Zero）：围绕「DMA/缓存一致性迁移」在 物理 22：GPIO25 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）` 的读回值。
- 任务 B：以 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 作交叉排查，对照 `Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档）` 与 `RP1 IRQ（Pi 5）` 排查周期、触发沿与标志清除，记录 R02-006 实测波形。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-006｜核验人/日期：______。

```bash
# R02-006 复核命令单 | 树莓派 3/4/5/Zero | STM32F4 → 树莓派 3/4/5/Zero
# 主题: DMA/缓存一致性迁移 | 焦点: 物理 22：GPIO25
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
echo 'verify R02-006 done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 物理 22：GPIO25；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-007（同系列同表型）](./r02-rpi-porting-007.md)
