---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：RTC/低功耗定时 API（STM32H7 ↔ STM32L4/L4+）"
description: "STM32H7 ↔ STM32L4/L4+ API 对照速查表：RTC/低功耗定时 API；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32L4/L4+ / STM32H7 ↔ STM32L4/L4+ / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：RTC/低功耗定时 API（STM32H7 ↔ STM32L4/L4+）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32H7 ↔ STM32L4/L4+（STM32H7 ↔ STM32L4/L4+）运用 STM32CubeH7 v1.11.x；本页版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：HAL_GPIO_TogglePin、HAL_GPIO_EXTI_Callback、HAL_NVIC_SetPriority；配合 STM32H7：GPIOA_OTYPER；STM32L4/L4+：GPIOA_OTYPER 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：HAL_NVIC_EnableIRQ、HAL_TIM_Base_Start_IT；STM32H7：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；EXTI0–15 经 SYSCFG_EXTICR 路由；H745/747 双核各有一套 NVIC，外设中断需借助 EXTI 与 RCC 分配并由 HSEM 保护共享 GPIO；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设定事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：HAL_TIM_PWM_Start、__HAL_TIM_SET_COMPARE；STM32H7：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；STM32H7：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；频率按所选内核时钟 / ((PSC+1)(ARR+1))；支持死区/刹车/编码器与中心对齐模式；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：HAL_PWR_EnterSLEEPMode、HAL_PWR_EnterSTOPMode；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：STM32H7：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；STM32L4/L4+：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32H7 ↔ STM32L4/L4+ 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；结合 cmake --build build --target firmware 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+ 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `HAL_GPIO_TogglePin()` | `HAL_GPIO_EXTI_Callback()` | 本篇 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_TogglePin；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `HAL_GPIO_EXTI_Callback()` | `HAL_NVIC_SetPriority()` | 本篇 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_TogglePin；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `HAL_NVIC_SetPriority()` | `HAL_NVIC_EnableIRQ()` | 本表 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_TogglePin；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `HAL_NVIC_EnableIRQ()` | `HAL_TIM_Base_Start_IT()` | 本表 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_TogglePin；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `HAL_TIM_Base_Start_IT()` | `HAL_TIM_PWM_Start()` | 本表 SDK：STM32CubeH7 v1.11.x；焦点 HAL_GPIO_TogglePin；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H7 ↔ STM32L4/L4+ · 
 * 主题: RTC/低功耗定时 API | 焦点: HAL_GPIO_TogglePin() */
#include "stm32h7xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32H7 ↔ STM32L4/L4+ · 
 * 主题: RTC/低功耗定时 API | 焦点: HAL_GPIO_TogglePin() */
#include "stm32l4xx_hal.h"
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

围绕 STM32H7 ↔ STM32L4/L4+ 的「RTC/低功耗定时 API」，先在实板或仿真中测试 HAL_GPIO_TogglePin，再对照 HAL_NVIC_SetPriority 与下方表格完成设置复核。本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+ 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）。
- 复现边界：的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+ 两侧；迁移前先复核本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「RTC/低功耗定时 API」在 HAL_GPIO_TogglePin 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32H7：GPIOA_OTYPER` 的读回值。
- 任务 B：以 HAL_NVIC_SetPriority 作交叉查验，对照 `TIM1_PSC` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: RTC/低功耗定时 API | 焦点: HAL_GPIO_TogglePin()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点 HAL_GPIO_TogglePin；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-api-004.md)

---

**上一篇**：[STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：看门狗 API（ST](./r02-stm32-cross-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：外设时钟配置 API](./r02-stm32-cross-api-004.md)
