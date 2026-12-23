---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：外设时钟配置 API（STM32H7 ↔ STM32G0）"
description: "STM32H7 ↔ STM32G0 API 对照速查表：外设时钟配置 API；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：外设时钟配置 API（STM32H7 ↔ STM32G0）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设置 API｜API 体系与版本**：STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）运用 STM32CubeH7 v1.11.x；本篇版本手册。本表聚焦「外设时钟设置 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设定 API / GPIO 设定与读写 API**：HAL_GPIO_Init、HAL_GPIO_WritePin、HAL_GPIO_ReadPin；配合 STM32H7：GPIOA_MODER；STM32G0：GPIOA_MODER 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设置 API**：HAL_GPIO_TogglePin、HAL_GPIO_EXTI_Callback；STM32H7：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；EXTI0–15 经 SYSCFG_EXTICR 路由；H745/747 双核各有一套 NVIC，外设中断需借助 EXTI 与 RCC 分配并由 HSEM 保护共享 GPIO；STM32G0：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；EXTI 0–31 支持直接/可设置事件，EXTI_EXTICR1–4 直接把端口 A/B/C/D/F 映射到 EXTI 线；向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设置 API）**：HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ；STM32H7：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；STM32G0：TIM1（高级 16-bit，互补/死区/刹车）、TIM3（通用 16-bit）、TIM6/TIM7（基本）、TIM14（通用 16-bit）、TIM16/TIM17（通用带死区）；部分型号有 TIM2（32-bit）与 LPTIM1/2；STM32H7：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；频率按所选内核时钟 / ((PSC+1)(ARR+1))；支持死区/刹车/编码器与中心对齐模式；STM32G0：TIM1 4 通道高级互补 PWM，TIM3 4 通道通用 PWM，TIM14 单通道，TIM16/17 各 1 通道；频率 = TIMxCLK / ((PSC+1)(ARR+1))；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设定 API｜低功耗与唤醒 API**：HAL_TIM_Base_Start_IT、HAL_TIM_PWM_Start；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；STM32G0：Sleep / Stop / Standby / Shutdown（部分型号）；Stop 模式 SRAM 保持，EXTI/RTC/LPTIM 唤醒；Standby 核心域掉电；G0 支持上电复位 BOR 与 PVD 设定；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设置 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设定 API**：STM32H7：HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误高发）；STM32G0：HardFault_Handler（栈溢出/非法访问）；排查每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设定 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设置 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32H7 ↔ STM32G0 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设置 API / 调试与复验 API 用法**：arm-none-eabi-gcc --version；结合 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：本表为跨平台对照，涉及 STM32H7 与 STM32G0 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（外设时钟设定 API）**：核验日期 2026-12-16；基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设置 API 功能 1 | `HAL_GPIO_Init()` | `HAL_GPIO_WritePin()` | 本表 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_Init；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 2 | `HAL_GPIO_WritePin()` | `HAL_GPIO_ReadPin()` | 本篇 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_Init；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 3 | `HAL_GPIO_ReadPin()` | `HAL_GPIO_TogglePin()` | 本篇 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_Init；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 4 | `HAL_GPIO_TogglePin()` | `HAL_GPIO_EXTI_Callback()` | 本表 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_Init；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 5 | `HAL_GPIO_EXTI_Callback()` | `HAL_NVIC_SetPriority()` | 本篇 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_Init；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H7 ↔ STM32G0 · 
 * 主题: 外设时钟配置 API | 焦点: HAL_GPIO_Init() */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32H7 ↔ STM32G0 · 
 * 主题: 外设时钟配置 API | 焦点: HAL_GPIO_Init() */
#include "stm32g0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G0 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「外设时钟设定 API」场景，先锁定焦点资源 HAL_GPIO_Init 与 HAL_GPIO_ReadPin，再用下方对照表规划引脚/寄存器/命令。本表为跨平台对照，涉及 STM32H7 与 STM32G0 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设定 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32H7 与 STM32G0 两侧；迁移前先复核本表「外设时钟设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H7 ↔ STM32G0）：围绕「外设时钟设定 API」在 HAL_GPIO_Init 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI_EXTICR（G0/G4 等，按 RM）` 的读回值。
- 任务 B：以 HAL_GPIO_ReadPin 作交叉排查，对照 `TIM1_CCER` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: 外设时钟配置 API | 焦点: HAL_GPIO_Init()
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 STM32H7 ↔ STM32G0，主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-api-001.md)

---

**上一篇**：[STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：RTC/低功](./r02-stm32-cross-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F4 ↔ STM32G0 错误码速查表：HardFault/崩溃与](./r02-stm32-cross-error-001.md)
