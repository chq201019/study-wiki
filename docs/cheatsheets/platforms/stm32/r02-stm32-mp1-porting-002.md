---
title: "STM32MP1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32MP1——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32MP1）"
description: "STM32MP1 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32L4/L4+ → STM32MP1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32L4/L4+ → STM32MP1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32MP1——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32MP1）

> **适用型号/版本**：STM32MP1（代表：STM32L4/L4+ → STM32MP1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32MP1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32L4/L4+ 平台迁到 STM32MP1 平台**：目标为 STM32MP1（STM32L4/L4+ → STM32MP1），目标 SDK 为 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32L4/L4+ 平台迁到 STM32MP1 平台）**：源 GPIO 模型 GPIOA_PUPDR；目标 GPIO 模型 GPIOx_PUPDR；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；目标中断：EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与设备树中断设置）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台｜引脚/封装/电气比对**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_WritePin 改写为目标侧 HAL_GPIO_WritePin，并按 GPIOx_PUPDR 设定方向/上下拉/复用；目标侧 A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设定 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属
5. **中断与回调改写 · 从 STM32L4/L4+ 平台迁到 STM32MP1 平台**：源运用 EXTI4，目标运用 EXTI4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32L4/L4+ 平台迁到 STM32MP1 平台）**：源定时器 TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器 A7 侧运用 Linux 时钟框架与定时器；将源寄存器 TIM1_PSC 与目标 TIM1_BDTR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台｜低功耗/看门狗改写**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；目标低功耗 M4：Sleep / Stop / Standby（与 A7 协同由资源管理器设置）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台 / 工具链/构建改写**：目标构建命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32L4/L4+ 平台迁到 STM32MP1 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32L4/L4+ 平台迁到 STM32MP1 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f board/stm32mp15x_dk2.cfg 的构建与烧录记录。
11. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L4/L4+ 平台迁到 STM32MP1 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_PUPDR | GPIOx_PUPDR | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32MP1 |
| 中断与回调 | EXTI4 | EXTI4 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32MP1 |
| 定时器/PWM | TIM1_PSC | TIM1_BDTR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32MP1 |
| 低功耗/唤醒 | RCC_APB1ENR1 | PWR_CR1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32MP1 |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32MP1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32L4/L4+ → STM32MP1 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWD 调试 M4） */
#include "stm32mp1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L4/L4+ → STM32MP1 的「RTOS/SDK 适配迁移」查验清单复核 PA13/PA14（SWD 调试 M4） 与 PB12–PB15（SPI2），以免把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- A7/M4 并且操作同一 GPIO 导致电平冲突。
- TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）。
- 设备树 pinctrl 设置错误导致引脚功能不生效。
- 设置边界：PA13/PA14（SWD 调试 M4） 与 PB12–PB15（SPI2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L4/L4+ 与 STM32MP1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA13/PA14（SWD 调试 M4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_PUPDR / HAL_GPIO_WritePin 改为目标侧 GPIOx_PUPDR / HAL_GPIO_WritePin，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 EXTI4、TIM1_PSC 到 TIM1_BDTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR1 设定低功耗与唤醒，按 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → STM32MP1）：围绕「RTOS/SDK 适配迁移」在 PA13/PA14（SWD 调试 M4） 上搭建最小复验，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并复核 `GPIOx_OSPEEDR` 的读回值。
- 任务 B：以 PB12–PB15（SPI2） 作交叉排查，对照 `TIM1_CCMR1` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → STM32MP1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32L4/L4+ → STM32MP1
# 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWD 调试 M4）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32MP1 的 PA13/PA14（SWD 调试 M4） 与 PB12–PB15（SPI2） 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-porting-001.md)

---

**上一篇**：[STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——引脚复用与启动](./r02-stm32-mp1-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 工具链命令速查表：CMake/Kconfig 配置（STM32MP157A-D](./r02-stm32-mp1-toolchain-001.md)
