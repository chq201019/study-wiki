---
title: "STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——引脚复用与启动约束迁移（STM32H5 → STM32WB/WL）"
description: "STM32WB/WL 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32H5 → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32H5 → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——引脚复用与启动约束迁移（STM32H5 → STM32WB/WL）

> **适用型号/版本**：STM32WB/WL（代表：STM32H5 → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H5 → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32H5 平台迁到 STM32WB/WL 平台）**：目标为 STM32WB/WL（STM32H5 → STM32WB/WL），目标 SDK 为 STM32CubeWB v1.17.x；源平台为 STM32H5（STM32CubeH5 v1.4.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H5 平台迁到 STM32WB/WL 平台｜核心差异总览**：源 GPIO 模型 GPIOA_PUPDR；目标 GPIO 模型 GPIOA_PUPDR；源中断：EXTI 0–15 可路由安全/非安全；目标中断：EXTI0–15 经 SYSCFG_EXTICR 选择端口。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32H5 平台迁到 STM32WB/WL 平台 / 引脚/封装/电气比对**：源引脚条件 PH0/PH1（HSE 晶振部分封装），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 NRST，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32H5 平台迁到 STM32WB/WL 平台**：把源侧 HAL_PWR_EnterSTOPMode 改写为目标侧 HAL_PWR_EnterSTOPMode，并且按 GPIOA_PUPDR 设置方向/上下拉/复用；目标侧 GPIO 时钟在 RCC_AHB2ENR（WB）/RCC_AHB2ENR（WL，按 RM）
5. **中断与回调改写（从 STM32H5 平台迁到 STM32WB/WL 平台）**：源使用 EXTI1，目标使用 EXTI1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32H5 平台迁到 STM32WB/WL 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；目标定时器 RTC 独立；将源寄存器 TIM1_PSC 与目标 TIM1_PSC 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32H5 平台迁到 STM32WB/WL 平台 / 低功耗/看门狗改写**：源低功耗 Standby 核心域掉电；目标低功耗唤醒源含 EXTI/RTC/LPTIM/射频事件；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32H5 平台迁到 STM32WB/WL 平台**：目标构建命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32H5 平台迁到 STM32WB/WL 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32H5 平台迁到 STM32WB/WL 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg 的构建与烧录记录。
11. **从 STM32H5 平台迁到 STM32WB/WL 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32H5 平台迁到 STM32WB/WL 平台**：核验日期 2026-12-16；源平台基于 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_PUPDR | GPIOA_PUPDR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32WB/WL |
| 中断与回调 | EXTI1 | EXTI1 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32WB/WL |
| 定时器/PWM | TIM1_PSC | TIM1_PSC | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32WB/WL |
| 低功耗/唤醒 | PWR_CR1 | RCC_APB1ENR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32WB/WL |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32WB/WL |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32H5 → STM32WB/WL · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC） */
#include "stm32wbxx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32WB/WL MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32WB/WL（STM32H5 → STM32WB/WL）的「引脚复用与启动约束迁移」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 作为入口、PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WB 射频核未启动/协议栈未初始化导致 BLE 不可用。
- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H5 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32H5 与 STM32WB/WL 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_PUPDR / HAL_PWR_EnterSTOPMode 改为目标侧 GPIOA_PUPDR / HAL_PWR_EnterSTOPMode，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 EXTI1、TIM1_PSC 到 TIM1_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR 设置低功耗与唤醒，按 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32H5 → STM32WB/WL）：围绕「引脚复用与启动约束迁移」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并复核 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H5 → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32H5 → STM32WB/WL
# 主题: 引脚复用与启动约束迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H5 → STM32WB/WL，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-porting-002.md)

---

**上一篇**：[STM32WB/WL 引脚映射速查表：ADC/模拟输入与参考电压（STM32WB55CGU6](./r02-stm32-wb-wl-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——RTO](./r02-stm32-wb-wl-porting-002.md)
