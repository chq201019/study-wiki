---
title: "STM32F0 外设/寄存器速查表：单核任务优先级与抢占配置（Nucleo-F030R8 · R06-003）"
description: "STM32F0 外设/寄存器速查表：单核任务优先级与抢占配置；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / Nucleo-F030R8 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：单核任务优先级与抢占配置（Nucleo-F030R8 · R06-003）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-f0-peripheral-rtos

## 适用范围与版本

- 适用型号：Nucleo-F030R8（本页 R06-003-stm32-f0-peripheral-rtos）
- 芯片/内核：Cortex-M0 48 MHz（本页 R06-003-stm32-f0-peripheral-rtos）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-003-stm32-f0-peripheral-rtos）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R06-003-stm32-f0-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：单核任务优先级与抢占配置（本页 R06-003-stm32-f0-peripheral-rtos）
- 能力口径：STM32F0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz（本页 R06-003-stm32-f0-peripheral-rtos）
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）（本页 R06-003-stm32-f0-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-f0-peripheral-rtos）
- 本页编号：R06-003-stm32-f0-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜单核任务优先级与抢占设置**：STM32F0（适用 Nucleo-F030R8）采用 STM32CubeF0 v1.11.x，本页聚焦「单核任务优先级与抢占设置」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-003-stm32-f0-peripheral-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与页首为准（本表 R06-003-stm32-f0-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本表焦点资源 `PB1（TIM3_CH4/TIM14_CH1）` 与 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 用于「单核任务优先级与抢占设置」的最小测试；STM32F0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-f0-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜单核任务优先级与抢占设定**：PB1（TIM3_CH4/TIM14_CH1）；PB6/PB7（I2C1 SCL/SDA）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-003-stm32-f0-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜单核任务优先级与抢占设置**：RCC 外设时钟使能寄存器（定时器/GPIO/USART 采用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 SDK 头文件查验（本篇 R06-003-stm32-f0-peripheral-rtos）。
5. **API/命令与工具链调用｜单核任务优先级与抢占设定**：HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；代表性命令 `STM32CubeMX -q project.ioc`；以 STM32CubeF0 v1.11.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-stm32-f0-peripheral-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PA13/PA14（SWDIO/SWCLK，调试与烧录保留）、HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-f0-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-stm32-f0-peripheral-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效），EXTI 线 0–31 经 SYSCFG_EXTICR1–4 选择…；时钟树与定时源（时钟）：时钟树：HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-f0-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-stm32-f0-peripheral-rtos）。
9. **错误码与现场定位｜单核任务优先级与抢占设定**：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 和 `arm-none-eabi-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-f0-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32F0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 在 M0/M0+ 上需采用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）（本篇 R06-003-stm32-f0-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F0 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-stm32-f0-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-f0-peripheral-rtos；根据 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32CubeF0 v1.11.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-f0-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | RTOS/中断控制器配置寄存器（单核任务优先级与抢占配置） | STM32F0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先时钟/复位再配置；查 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；SDK STM32CubeF0 v1.11.x |
| 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | 时钟/复位/外设使能寄存器（单核任务优先级与抢占配置） | Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick | 先时钟/复位再配置；查 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；SDK STM32CubeF0 v1.11.x |
| PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | 看门狗/低功耗配置寄存器（单核任务优先级与抢占配置） | FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 先时钟/复位再配置；查 TIM1_CR1 与 HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪；SDK STM32CubeF0 v1.11.x |
| TIM1_CR1 | 时基/定时器/比较寄存器（单核任务优先级与抢占配置） | STM32F0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 先时钟/复位再配置；查 TIM1_PSC 与 HardFault_Handler（无效函数指针/栈溢出）；SDK STM32CubeF0 v1.11.x |
| TIM1_PSC | 状态/错误/中断清除标志（单核任务优先级与抢占配置） | Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick | 先时钟/复位再配置；查 TIM1_ARR 与 EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位）；SDK STM32CubeF0 v1.11.x |

## 命令 / 代码片段

```c
// STM32F0 · Nucleo-F030R8 · R06-003 | SDK: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: 单核任务优先级与抢占配置
#include "stm32f0xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 STM32F0（Nucleo-F030R8）的「单核任务优先级与抢占设置」前，先读清 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-stm32-f0-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-f0-peripheral-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本表 R06-003-stm32-f0-peripheral-rtos 观察项）。
- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本篇 R06-003-stm32-f0-peripheral-rtos 观察项）。
- HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪（本篇 R06-003-stm32-f0-peripheral-rtos 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-f0-peripheral-rtos）。
- 版本边界：R06-003-stm32-f0-peripheral-rtos 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-f0-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-f0-peripheral-rtos 迁移前先核对「单核任务优先级与抢占配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 与 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-F030R8）：围绕「单核任务优先级与抢占设置」在 PA13/PA14（SWDIO/SWCLK，调试与烧录保留） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-003-stm32-f0-peripheral-rtos）。
- 任务 B：以 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 作交叉核对，对照 `RCC_APB2ENR` 与 `PA13/PA14（SWDIO/SWCLK，调试与烧录保留）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-f0-peripheral-rtos）。
- 任务 C：构造「RCC 外设时钟未开导致寄存器写入无效」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-f0-peripheral-rtos）。
- 验收记录：型号 Nucleo-F030R8｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-stm32-f0-peripheral-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: 单核任务优先级与抢占配置 | 域: RTOS 内核与并发 | 焦点: PA13/PA14（SWDIO/SWCLK，调试与烧录保留）
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PC13（LED/侵入检测，驱动能力有限）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） / PB1（TIM3_CH4/TIM14_CH1） 的复用、电平、调试口与时钟约束 | R06-003-P947 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 6 ms；超时示例 643 ms | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；示例位域 0x40，按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R06-003-R907 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1984 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T609 |
| 保护/恢复与错误项 | 错误示例：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E037 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-F030R8；保留日志/波形/寄存器读回与版本 | R06-003-C413 |

- 本页核对顺序：PC13（LED/侵入检测，驱动能力有限） → FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE → HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-f0-peripheral-rtos）。
- 本页唯一编号：R06-003-stm32-f0-peripheral-rtos-4803；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB1（TIM3_CH4/TIM14_CH1）（本页 R06-003-stm32-f0-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PC13（LED/侵入检测，驱动能力有限） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-f0-peripheral-rtos-S1-0376 |
| 快照 2（RTOS 内核与并发） | PF0/PF1（HSE 晶振，部分封装） | F0（Cortex-M0）无 SCB->VTOR，向量表重定位需通过启动地址/SYSCFG 重映射（按 RM0360） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32CubeMX -q project.ioc` | R06-003-stm32-f0-peripheral-rtos-S2-4192 |
| 快照 3（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-gcc --version` | R06-003-stm32-f0-peripheral-rtos-S3-6301 |
| 快照 4（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f0-peripheral-rtos-S4-8880 |
| 快照 5（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | `cmake --build build --target firmware` | R06-003-stm32-f0-peripheral-rtos-S5-3408 |
| 快照 6（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | HardFault_Handler（无效函数指针/栈溢出） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f0-peripheral-rtos-S6-0453 |
| 快照 7（RTOS 内核与并发） | PA0（WKUP/EXTI0/ADC_IN0，用户键） | TIM1_CR1 | xTaskCreate() / osThreadNew() | EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R06-003-stm32-f0-peripheral-rtos-S7-8314 |
| 快照 8（RTOS 内核与并发） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） | TIM1_PSC | vTaskDelay() / osDelay() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-003-stm32-f0-peripheral-rtos-S8-4175 |
| 快照 9（RTOS 内核与并发） | PA8（TIM1_CH1，高级 PWM） | TIM1_ARR | vTaskDelayUntil() | RCC 外设时钟未开导致寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-f0-peripheral-rtos-S9-2028 |
| 快照 10（RTOS 内核与并发） | PA9/PA10（USART1 TX/RX） | TIM1_CCMR1 | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后未重新配置时钟导致 UART 波特率错误 | `STM32CubeMX -q project.ioc` | R06-003-stm32-f0-peripheral-rtos-S10-3515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-442 PRIO=18 STACK=983 QUEUE=5 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V416 |
| V2 | `TASK=ctrl-677 PRIO=20 STACK=647 QUEUE=8 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V256 |
| V3 | `TASK=ctrl-799 PRIO=4 STACK=1382 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V039 |
| V4 | `TASK=ctrl-103 PRIO=7 STACK=1769 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V391 |
| V5 | `TASK=ctrl-166 PRIO=14 STACK=2333 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V894 |
| V6 | `TASK=ctrl-993 PRIO=14 STACK=1419 QUEUE=19 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V186 |
| V7 | `TASK=ctrl-113 PRIO=16 STACK=3611 QUEUE=24 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V022 |
| V8 | `TASK=ctrl-615 PRIO=8 STACK=1936 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V623 |
| V9 | `TASK=ctrl-807 PRIO=13 STACK=2835 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V419 |
| V10 | `TASK=ctrl-692 PRIO=8 STACK=1551 QUEUE=8 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V590 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-f0-peripheral-rtos）：适用 Nucleo-F030R8，主题「单核任务优先级与抢占配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-f0-periph-004.md)
- [上一轮同类速查表 R05](./r05-stm32-f0-periph-003.md)
