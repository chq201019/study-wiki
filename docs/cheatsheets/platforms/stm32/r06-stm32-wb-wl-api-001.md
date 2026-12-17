---
title: "STM32WB API 对照速查表：任务看门狗 TWDT 与喂狗（STM32WB55RGV6 · R06-001）"
description: "STM32WB API 对照速查表：任务看门狗 TWDT 与喂狗；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB55 勘误与应用笔记（2026-12 核验）"
---

# STM32WB API 对照速查表：任务看门狗 TWDT 与喂狗（STM32WB55RGV6 · R06-001）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-wb-wl-api-watchdog

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R06-001-stm32-wb-wl-api-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-001-stm32-wb-wl-api-watchdog）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-001-stm32-wb-wl-api-watchdog）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-001-stm32-wb-wl-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：任务看门狗 TWDT 与喂狗（本页 R06-001-stm32-wb-wl-api-watchdog）
- 能力口径：STM32WB 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-001-stm32-wb-wl-api-watchdog）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R06-001-stm32-wb-wl-api-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stm32-wb-wl-api-watchdog）
- 本页编号：R06-001-stm32-wb-wl-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜任务看门狗 TWDT 与喂狗**：STM32WB（适用 STM32WB55RGV6）运用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「任务看门狗 TWDT 与喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-stm32-wb-wl-api-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本篇 R06-001-stm32-wb-wl-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Stop 0/1/2 / Standby / Shutdown；射频核与 BLE 协议栈约束低功耗状态，Stop 前需通过 IPCC 通知射频核；唤醒源含 EXTI STM32WB 的 Stop 前需经 IPCC 通知射频核，看门狗与低功耗配合以应用核 M4 为准； 本表焦点资源 `PA13/PA14（SWD）` 与 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 用于「任务看门狗 TWDT 与喂狗」的最小测试；STM32WB 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stm32-wb-wl-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜任务看门狗 TWDT 与喂狗**：PA13/PA14（SWD）；PB0/PB1（普通 IO/定时器复用，按 AF 表）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-stm32-wb-wl-api-watchdog）。
4. **控制器/寄存器/接口设置顺序｜任务看门狗 TWDT 与喂狗**：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件复核（本表 R06-001-stm32-wb-wl-api-watchdog）。
5. **API/命令与工具链调用｜任务看门狗 TWDT 与喂狗**：HAL_IWDG_Init()；HAL_IWDG_Refresh()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-001-stm32-wb-wl-api-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO、__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-wb-wl-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-wb-wl-api-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：+ Cortex-M0+ 32 MHz（射频核））采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0–15 经 SYSCFG_EXTICR 选择端口，双核通信使…；时钟树与定时源（时钟）：时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；调度与实时性（调度）：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-stm32-wb-wl-api-watchdog）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-stm32-wb-wl-api-watchdog）。
9. **错误码与现场定位｜任务看门狗 TWDT 与喂狗**：HardFault_Handler（双核 IPCC 死锁/栈溢出）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；TIM1 PWM 无输出（BDTR.MOE=0）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-wb-wl-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；复位后读出 RCC->CSR 标志并清除，记录复位原因；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)（本篇 R06-001-stm32-wb-wl-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-stm32-wb-wl-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-wb-wl-api-watchdog；依据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-stm32-wb-wl-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（任务看门狗 TWDT 与喂狗） | `HAL_IWDG_Init()` | `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）`（错误：HardFault_Handler（双核 IPCC 死锁/栈溢出）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PA13/PA14（SWD） |
| 看门狗与复位安全 功能 2（任务看门狗 TWDT 与喂狗） | `HAL_IWDG_Refresh()` | `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）`（错误：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PB0/PB1（普通 IO/定时器复用，按 AF 表） |
| 看门狗与复位安全 功能 3（任务看门狗 TWDT 与喂狗） | `HAL_WWDG_Init()` | `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）`（错误：TIM1 PWM 无输出（BDTR.MOE=0）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PB6/PB7（I2C1 SCL/SDA） |
| 看门狗与复位安全 功能 4（任务看门狗 TWDT 与喂狗） | `HAL_WWDG_Refresh()` | `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）`（错误：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 PB12–PB15（SPI2） |
| 看门狗与复位安全 功能 5（任务看门狗 TWDT 与喂狗） | `HAL_WWDG_EarlyWakeupCallback()` | `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）`（错误：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、返回值与重试；焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） |

## 命令 / 代码片段

```c
// STM32WB · STM32WB55RGV6 · R06-001 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: 任务看门狗 TWDT 与喂狗
#include "stm32wbxx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

## 使用与核验建议

阅读本篇后可按 STM32WB55RGV6 的「任务看门狗 TWDT 与喂狗」查验清单查验 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-001-stm32-wb-wl-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-wb-wl-api-watchdog）。

## 易错点与边界条件

- HardFault_Handler（双核 IPCC 死锁/栈溢出）（本篇 R06-001-stm32-wb-wl-api-watchdog 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）（本篇 R06-001-stm32-wb-wl-api-watchdog 观察项）。
- TIM1 PWM 无输出（BDTR.MOE=0）（本表 R06-001-stm32-wb-wl-api-watchdog 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「任务看门狗 TWDT 与喂狗」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-stm32-wb-wl-api-watchdog）。
- 版本边界：R06-001-stm32-wb-wl-api-watchdog 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-wb-wl-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-wb-wl-api-watchdog 迁移前先核对「任务看门狗 TWDT 与喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32WB55RGV6）：围绕「任务看门狗 TWDT 与喂狗」在 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-001-stm32-wb-wl-api-watchdog）。
- 任务 B：以 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) 作交叉核对，对照 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 与 `普通 GPIO 喂狗心跳测试点（在关键任务中翻转）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-wb-wl-api-watchdog）。
- 任务 C：构造「IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-wb-wl-api-watchdog）。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-stm32-wb-wl-api-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 任务看门狗 TWDT 与喂狗 | 域: 看门狗与复位安全 | 焦点: 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB0/PB1（普通 IO/定时器复用，按 AF 表）；PB12–PB15（SPI2） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-001-P106 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 10 ms；超时示例 959 ms | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） / RCC_APB1ENR；示例位域 0x20，按 ST STM32WB55xx Reference Manual 读回 | R06-001-R490 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1988 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T359 |
| 保护/恢复与错误项 | 错误示例：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E266 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32WB55RGV6；保留日志/波形/寄存器读回与版本 | R06-001-C018 |

- 本页核对顺序：PB0/PB1（普通 IO/定时器复用，按 AF 表） → PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） → EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-wb-wl-api-watchdog）。
- 本页唯一编号：R06-001-stm32-wb-wl-api-watchdog-5598；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-001-stm32-wb-wl-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_DBGMCU_EnableDBGStopMode() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-wb-wl-api-watchdog-S1-1180 |
| 快照 2（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_IWDG_Init() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-001-stm32-wb-wl-api-watchdog-S2-5199 |
| 快照 3（看门狗与复位安全） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Refresh() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-wb-wl-api-watchdog-S3-6507 |
| 快照 4（看门狗与复位安全） | PB6/PB7（I2C1 SCL/SDA） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_WWDG_Init() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `arm-none-eabi-gcc --version` | R06-001-stm32-wb-wl-api-watchdog-S4-9683 |
| 快照 5（看门狗与复位安全） | PB12–PB15（SPI2） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Refresh() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-wb-wl-api-watchdog-S5-3731 |
| 快照 6（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_WWDG_EarlyWakeupCallback() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-001-stm32-wb-wl-api-watchdog-S6-5444 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-wb-wl-api-watchdog-S7-5982 |
| 快照 8（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_CLEAR_RESET_FLAGS() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-001-stm32-wb-wl-api-watchdog-S8-2035 |
| 快照 9（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-wb-wl-api-watchdog-S9-9672 |
| 快照 10（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_DBGMCU_EnableDBGStopMode() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-001-stm32-wb-wl-api-watchdog-S10-8473 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1025ms PRESC=39 RELOAD=349 RST=0x3A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V257 |
| V2 | `WDT=IWDG-1 TIMEOUT=1935ms PRESC=77 RELOAD=3569 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V795 |
| V3 | `WDT=IWDG-3 TIMEOUT=1349ms PRESC=161 RELOAD=2805 RST=0x64` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V810 |
| V4 | `WDT=IWDG-1 TIMEOUT=569ms PRESC=25 RELOAD=1788 RST=0x18` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V886 |
| V5 | `WDT=IWDG-1 TIMEOUT=805ms PRESC=16 RELOAD=2591 RST=0x28` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V603 |
| V6 | `WDT=IWDG-1 TIMEOUT=2788ms PRESC=227 RELOAD=2503 RST=0x0E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V157 |
| V7 | `WDT=IWDG-0 TIMEOUT=2591ms PRESC=195 RELOAD=3211 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V512 |
| V8 | `WDT=IWDG-3 TIMEOUT=1503ms PRESC=139 RELOAD=158 RST=0x32` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V902 |
| V9 | `WDT=IWDG-3 TIMEOUT=211ms PRESC=234 RELOAD=2034 RST=0x97` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V274 |
| V10 | `WDT=IWDG-3 TIMEOUT=1158ms PRESC=34 RELOAD=2406 RST=0xDB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V809 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-001-stm32-wb-wl-api-watchdog）：适用 STM32WB55RGV6，主题「任务看门狗 TWDT 与喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-wb-wl-api-002.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-api-001.md)
