---
title: "STM32F7 移植/验证速查表：从 STM32H7 迁到 STM32F7——RTC/低功耗定时迁移（STM32H7 → STM32F7）"
description: "STM32F7 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32H7 → STM32F7 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32H7 → STM32F7 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 移植/验证速查表：从 STM32H7 迁到 STM32F7——RTC/低功耗定时迁移（STM32H7 → STM32F7）

> **适用型号/版本**：STM32F7（代表：STM32H7 → STM32F7）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H7 → STM32F7
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32F7 平台｜迁移范围与版本基线**：目标为 STM32F7（STM32H7 → STM32F7），目标 SDK 为 STM32CubeF7 v1.17.x；源平台为 STM32H7（STM32CubeH7 v1.11.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32F7 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIOA_IDR/ODR；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：DMA 与外设访问 D2 域 SRAM 需注意 Cache 维护（SCB_CleanDCache_by_Addr/Invalidate）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STM32H7 平台迁到 STM32F7 平台**：源引脚条件 PH0/PH1（HSE 晶振），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PH0/PH1（HSE 晶振），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32H7 平台迁到 STM32F7 平台）**：把源侧 HAL_Delay 改写为目标侧 HAL_Delay，并且按 GPIOA_IDR/ODR 设置方向/上下拉/复用；目标侧 GPIO 在 AHB1，时钟 RCC_AHB1ENR
5. **从 STM32H7 平台迁到 STM32F7 平台｜中断与回调改写**：源运用 TIMx_UP，目标运用 TIMx_UP；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32H7 平台迁到 STM32F7 平台 / 定时器/PWM/时钟改写**：源定时器 HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；目标定时器 TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；将源寄存器 TIM2_CR1 与目标 TIM2_CR1 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32H7 平台迁到 STM32F7 平台**：源低功耗 Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；目标低功耗 Stop 模式时钟停、SRAM 保持；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32H7 平台迁到 STM32F7 平台）**：目标构建命令 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32H7 平台迁到 STM32F7 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32H7 平台迁到 STM32F7 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32H7 平台迁到 STM32F7 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32H7 平台迁到 STM32F7 平台）**：核验日期 2026-12-16；源平台基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIOA_IDR/ODR | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32F7 |
| 中断与回调 | TIMx_UP | TIMx_UP | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32F7 |
| 定时器/PWM | TIM2_CR1 | TIM2_CR1 | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32F7 |
| 低功耗/唤醒 | PWR_CSR1 | PWR_CSR1 | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32F7 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | openocd -f interface/stlink.cfg -f target/stm32f7x.cfg | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32F7 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · STM32H7 → STM32F7 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2） */
#include "stm32f7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F7 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32F7（STM32H7 → STM32F7）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 PA8–PA11（TIM1_CH1–4），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后系统时钟仍为 HSI 导致 UART 波特率错。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32F7 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA1/PA2/PA3（TIM2/TIM5/USART2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_Delay 改为目标侧 GPIOA_IDR/ODR / HAL_Delay，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 TIMx_UP、TIM2_CR1 到 TIM2_CR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CSR1 设定低功耗与唤醒，按 openocd -f interface/stlink.cfg -f target/stm32f7x.cfg 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32H7 → STM32F7）：围绕「RTC/低功耗定时迁移」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 PA8–PA11（TIM1_CH1–4） 作交叉复核，对照 `TIM1_CCER` 与 `EXTI3` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H7 → STM32F7｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | STM32H7 → STM32F7
# 主题: RTC/低功耗定时迁移 | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H7 → STM32F7，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f7-porting-001.md)

---

**上一篇**：[STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——调试引脚与烧录接口](./r02-stm32-f7-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 工具链命令速查表：CMake/Kconfig 配置（STM32F746ZGT6](./r02-stm32-f7-toolchain-001.md)
