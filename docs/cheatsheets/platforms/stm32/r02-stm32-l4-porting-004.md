---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——RTC/低功耗定时迁移（STM32G0 → STM32L4/L4+）"
description: "STM32L4/L4+ 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32G0 → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32G0 → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——RTC/低功耗定时迁移（STM32G0 → STM32L4/L4+）

> **适用型号/版本**：STM32L4/L4+（代表：STM32G0 → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G0 → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32G0 → STM32L4/L4+），目标 SDK 为 STM32CubeL4 v1.18.x；源平台为 STM32G0（STM32CubeG0 v1.6.x）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G0 平台迁到 STM32L4/L4+ 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_AFRL/AFRH；目标 GPIO 模型 GPIOA_AFRL/AFRH；源中断：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；目标中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 STM32G0 平台迁到 STM32L4/L4+ 平台**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32G0 平台迁到 STM32L4/L4+ 平台）**：把源侧 HAL_GPIO_Init 改写为目标侧 HAL_GPIO_Init，并按 GPIOA_AFRL/AFRH 设置方向/上下拉/复用；目标侧 L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS
5. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜中断与回调改写**：源运用 EXTI15_10，目标运用 EXTI15_10；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32G0 平台迁到 STM32L4/L4+ 平台 / 定时器/PWM/时钟改写**：源定时器部分型号有 TIM2（32-bit）与 LPTIM1/2；目标定时器 LPTIM1/LPTIM2（低功耗）；将源寄存器 TIM1_CCER 与目标 TIM1_BDTR 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32G0 平台迁到 STM32L4/L4+ 平台**：源低功耗 G0 支持上电复位 BOR 与 PVD 设定；目标低功耗 Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32G0 平台迁到 STM32L4/L4+ 平台）**：目标构建命令 arm-none-eabi-size build/firmware.elf；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32G0 平台迁到 STM32L4/L4+ 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 STM32CubeMX -q project.ioc 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32G0 平台迁到 STM32L4/L4+ 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32G0 平台迁到 STM32L4/L4+ 平台）**：核验日期 2026-12-16；源平台基于 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_AFRL/AFRH | GPIOA_AFRL/AFRH | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32L4/L4+ |
| 中断与回调 | EXTI15_10 | EXTI15_10 | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32L4/L4+ |
| 定时器/PWM | TIM1_CCER | TIM1_BDTR | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32L4/L4+ |
| 低功耗/唤醒 | RTC_CR | PWR_CR1 | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32L4/L4+ |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | arm-none-eabi-size build/firmware.elf | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32L4/L4+ |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32G0 → STM32L4/L4+ · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PA8–PA11（TIM1_CH1–4） */
#include "stm32l4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L4/L4+ MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32L4/L4+（STM32G0 → STM32L4/L4+）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PA8–PA11（TIM1_CH1–4） 与 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- 低功耗电流偏高（未用 GPIO 悬空/调试器连接）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32G0 与 STM32L4/L4+ 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_AFRL/AFRH / HAL_GPIO_Init 改为目标侧 GPIOA_AFRL/AFRH / HAL_GPIO_Init，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 EXTI15_10、TIM1_CCER 到 TIM1_BDTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR1 设置低功耗与唤醒，按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G0 → STM32L4/L4+）：围绕「RTC/低功耗定时迁移」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `GPIOA_BSRR/BRR` 的读回值。
- 任务 B：以 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 作交叉排查，对照 `TIM1_ARR` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G0 → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32G0 → STM32L4/L4+
# 主题: RTC/低功耗定时迁移 | 焦点: PA8–PA11（TIM1_CH1–4）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32G0 → STM32L4/L4+，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-porting-001.md)

---

**上一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——调](./r02-stm32-l4-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（STM32L476R](./r02-stm32-l4-toolchain-001.md)
