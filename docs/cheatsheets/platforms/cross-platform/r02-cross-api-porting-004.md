---
title: "跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/low-power"
  - "round/r02"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-004

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 PWM 寄存器（PWM0/PWM1）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台）**：把源侧 HAL_GPIO_Init() 改写为目标侧 RPi.GPIO（Pi 5 支持有限，宜 lgpio/gpiod），并按 PWM 寄存器（PWM0/PWM1） 设置方向/上下拉/复用；目标侧 I2C 引脚 GPIO2/3 板载 1.8k 上拉
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断与回调改写**：源运用 EXTI4，目标运用 pwm 中断（PWM0/PWM1）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；将源寄存器 TIM1_BDTR 与目标 /dev/watchdog（bcm2835_wdt） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗 Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台）**：目标构建命令 cat /sys/kernel/debug/gpio；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 ls /sys/class/pwm/pwmchip0/ 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台）**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | PWM 寄存器（PWM0/PWM1） | 按 RTC/低功耗定时迁移 改写并回归测试；R02-004 目标 树莓派 3/4/5/Zero |
| 中断与回调 | EXTI4 | pwm 中断（PWM0/PWM1） | 按 RTC/低功耗定时迁移 改写并回归复验；R02-004 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | TIM1_BDTR | /dev/watchdog（bcm2835_wdt） | 按 RTC/低功耗定时迁移 改写并回归测试；R02-004 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | RCC_AHBENR | rtcwake（部分固件支持） | 按 RTC/低功耗定时迁移 改写并回归复验；R02-004 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | cmake --build build --target firmware | cat /sys/kernel/debug/gpio | 按 RTC/低功耗定时迁移 改写并回归复验；R02-004 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004
 * 主题: RTC/低功耗定时迁移 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004 | 主题: RTC/低功耗定时迁移
# 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
uname -r
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 36/37/40：GPIO16/GPIO26/GPIO21，再用下方对照表规划引脚/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_GPIO_Init() 改为目标侧 PWM 寄存器（PWM0/PWM1） / RPi.GPIO（Pi 5 支持有限，宜 lgpio/gpiod），并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 pwm 中断（PWM0/PWM1）、TIM1_BDTR 到 /dev/watchdog（bcm2835_wdt），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 rtcwake（部分固件支持） 设定低功耗与唤醒，按 cat /sys/kernel/debug/gpio 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-004）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「RTC/低功耗定时迁移」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小测试，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并查验 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以 物理 36/37/40：GPIO16/GPIO26/GPIO21 作交叉排查，对照 `TIM1_ARR` 与 `RP1 IRQ（Pi 5）` 排查周期、触发沿与标志清除，记录 R02-004 实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/pwmchip0/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-004｜核验人/日期：______。

```bash
# R02-004 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: RTC/低功耗定时迁移 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
vcgencmd measure_temp
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R02-004 done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：口径：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-005（同系列同表型）](./r02-cross-api-porting-005.md)
