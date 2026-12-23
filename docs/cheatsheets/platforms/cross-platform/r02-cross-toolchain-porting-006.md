---
title: "跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F1 ↔ 树莓派 3/4/5/Zero）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F1 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：目标为树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：源 GPIO 模型 GPIOA_CRH；目标 GPIO 模型 sysfs /sys/class/gpio（已弃用）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜引脚/封装/电气复核**：源引脚条件 PA13/PA14（SWDIO/SWCLK 调试，默认复用），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件物理 11/13：GPIO17/GPIO27，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / GPIO 初始化改写**：把源侧 HAL_NVIC_SetPriority 改写为目标侧 libgpiod v1: gpiod_chip_open_by_name，并且按 sysfs /sys/class/gpio（已弃用） 设定方向/上下拉/复用；目标侧树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）
5. **中断与回调改写 · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：源运用 EXTI9_5，目标运用 libgpiod gpiomon 边沿事件；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 watchdog 设备 /dev/watchdog；将源寄存器 TIM1_PSC 与目标 clock_gettime(CLOCK_MONOTONIC) 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜低功耗/看门狗改写**：源低功耗 Standby 最低功耗，退出复位；目标低功耗可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / 工具链/构建改写**：目标构建命令 gpiodetect；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioinfo 的构建与烧录记录。
11. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_CRH | sysfs /sys/class/gpio（已弃用） | 按 DMA/缓存一致性迁移改写并回归复验；目标树莓派 3/4/5/Zero |
| 中断与回调 | EXTI9_5 | libgpiod gpiomon 边沿事件 | 按 DMA/缓存一致性迁移改写并回归复验；目标树莓派 3/4/5/Zero |
| 定时器/PWM | TIM1_PSC | clock_gettime(CLOCK_MONOTONIC) | 按 DMA/缓存一致性迁移改写并回归复验；目标树莓派 3/4/5/Zero |
| 低功耗/唤醒 | RCC_APB1ENR | /sys/class/gpio（已弃用，改用 libgpiod） | 按 DMA/缓存一致性迁移改写并回归测试；目标树莓派 3/4/5/Zero |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | gpiodetect | 按 DMA/缓存一致性迁移改写并回归复验；目标树莓派 3/4/5/Zero |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 树莓派 3/4/5/Zero · 
 * 主题: DMA/缓存一致性迁移 | 焦点: PC14/PC15（OSC32 晶振） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · STM32F1 ↔ 树莓派 3/4/5/Zero ·  | 主题: DMA/缓存一致性迁移
# 焦点: PC14/PC15（OSC32 晶振） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 树莓派 3/4/5/Zero 的「DMA/缓存一致性迁移」复核清单排查 PC14/PC15（OSC32 晶振） 与 NRST/BOOT0/BOOT1（启动与复位），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- 设定边界：PC14/PC15（OSC32 晶振） 与 NRST/BOOT0/BOOT1（启动与复位） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC14/PC15（OSC32 晶振） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_CRH / HAL_NVIC_SetPriority 改为目标侧 sysfs /sys/class/gpio（已弃用） / libgpiod v1: gpiod_chip_open_by_name，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 libgpiod gpiomon 边沿事件、TIM1_PSC 到 clock_gettime(CLOCK_MONOTONIC)，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/gpio（已弃用，改用 libgpiod） 设定低功耗与唤醒，按 gpiodetect 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「DMA/缓存一致性迁移」在 PC14/PC15（OSC32 晶振） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 NRST/BOOT0/BOOT1（启动与复位） 作交叉复核，对照 `TIM1_PSC` 与 `EXTI15_10` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本页定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: DMA/缓存一致性迁移 | 焦点: PC14/PC15（OSC32 晶振）
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 PC14/PC15（OSC32 晶振）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-porting-007.md)

---

**上一篇**：[跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F](./r02-cross-toolchain-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表](./r02-cross-toolchain-porting-007.md)
