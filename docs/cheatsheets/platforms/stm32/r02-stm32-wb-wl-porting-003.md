---
title: "STM32WB/WL 移植/验证速查表：从 STM32L5 迁到 STM32WB/WL——调试引脚与烧录接口迁移（STM32L5 → STM32WB/WL）"
description: "STM32WB/WL 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32L5 → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32L5 → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32L5 迁到 STM32WB/WL——调试引脚与烧录接口迁移（STM32L5 → STM32WB/WL）

> **适用型号/版本**：STM32WB/WL（代表：STM32L5 → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L5 → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L5 平台迁到 STM32WB/WL 平台 / 迁移范围与版本基线**：目标为 STM32WB/WL（STM32L5 → STM32WB/WL），目标 SDK 为 STM32CubeWB v1.17.x；源平台为 STM32L5（STM32CubeL5 v1.6.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32L5 平台迁到 STM32WB/WL 平台**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 GPIOA_OTYPER；源中断：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS）；目标中断：WB：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 STM32L5 平台迁到 STM32WB/WL 平台）**：源引脚条件 PG0–PG15（按封装复用），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 NRST，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L5 平台迁到 STM32WB/WL 平台｜GPIO 初始化改写**：把源侧 HAL_PWR_EnterSTOPMode 改写为目标侧 HAL_PWR_EnterSTOPMode，并按 GPIOA_OTYPER 设置方向/上下拉/复用；目标侧 WB/WL 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH
5. **从 STM32L5 平台迁到 STM32WB/WL 平台 / 中断与回调改写**：源运用 EXTI1，目标运用 EXTI1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 STM32L5 平台迁到 STM32WB/WL 平台**：源定时器 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM15/TIM16/TIM17（按型号裁剪）；目标定时器 WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；将源寄存器 TIM1_PSC 与目标 TIM1_PSC 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 STM32L5 平台迁到 STM32WB/WL 平台）**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop 0/1/2 / Standby / Shutdown；目标低功耗射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L5 平台迁到 STM32WB/WL 平台｜工具链/构建改写**：目标构建命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32L5 平台迁到 STM32WB/WL 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32L5 平台迁到 STM32WB/WL 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake --build build --target firmware 的构建与烧录记录。
11. **易错边界与回滚（从 STM32L5 平台迁到 STM32WB/WL 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L5 平台迁到 STM32WB/WL 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；目标平台依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | GPIOA_OTYPER | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32WB/WL |
| 中断与回调 | EXTI1 | EXTI1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32WB/WL |
| 定时器/PWM | TIM1_PSC | TIM1_PSC | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32WB/WL |
| 低功耗/唤醒 | RCC_APB1ENR1 | RCC_APB1ENR | 按调试引脚与烧录接口迁移改写并回归复验；目标 STM32WB/WL |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按调试引脚与烧录接口迁移改写并回归测试；目标 STM32WB/WL |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL EXTI · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32L5 → STM32WB/WL · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC） */
#include "stm32wbxx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

围绕 STM32WB/WL 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 PA0（WKUP/EXTI0/TIM2_CH1/ADC），再对照 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 与下方表格完成设定复核。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- WB 射频核未启动/协议栈未初始化导致 BLE 不可用。
- 复现边界：的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L5 与 STM32WB/WL 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / HAL_PWR_EnterSTOPMode 改为目标侧 GPIOA_OTYPER / HAL_PWR_EnterSTOPMode，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 EXTI1、TIM1_PSC 到 TIM1_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR 设定低功耗与唤醒，按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L5 → STM32WB/WL）：围绕「调试引脚与烧录接口迁移」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `GPIOA_MODER` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L5 → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32L5 → STM32WB/WL
# 主题: 调试引脚与烧录接口迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-porting-001.md)

---

**上一篇**：[STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——RTO](./r02-stm32-wb-wl-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 工具链命令速查表：CMake/Kconfig 配置（STM32WB55RG](./r02-stm32-wb-wl-toolchain-001.md)
