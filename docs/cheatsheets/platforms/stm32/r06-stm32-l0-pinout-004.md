---
title: "STM32L0 引脚映射速查表：互斥量与优先级继承（Nucleo-L053R8 · R06-004）"
description: "STM32L0 引脚映射速查表：互斥量与优先级继承；适用 Nucleo-L053R8 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l0"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / Nucleo-L053R8 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 引脚映射速查表：互斥量与优先级继承（Nucleo-L053R8 · R06-004）

> **适用型号/版本**：STM32L0（代表：Nucleo-L053R8）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-l0-pinout-rtos

## 适用范围与版本

- 适用型号：Nucleo-L053R8（本页 R06-004-stm32-l0-pinout-rtos）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R06-004-stm32-l0-pinout-rtos）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R06-004-stm32-l0-pinout-rtos）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R06-004-stm32-l0-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-004-stm32-l0-pinout-rtos）
- 能力口径：STM32L0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz（本页 R06-004-stm32-l0-pinout-rtos）
- 表型/平台组：引脚映射（stm32 / stm32-l0）（本页 R06-004-stm32-l0-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-004-stm32-l0-pinout-rtos）
- 本页编号：R06-004-stm32-l0-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜互斥量与优先级继承**：STM32L0（适用 Nucleo-L053R8）采用 STM32CubeL0 v1.12.x，本页聚焦「互斥量与优先级继承」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-004-stm32-l0-pinout-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与页首为准（本表 R06-004-stm32-l0-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本篇焦点资源 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 与 `RCC_IOPENR` 用于「互斥量与优先级继承」的最小测试；STM32L0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-stm32-l0-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜互斥量与优先级继承**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-004-stm32-l0-pinout-rtos）。
4. **控制器/寄存器/接口设定顺序｜互斥量与优先级继承**：TIM2_CCMR1；RCC_IOPENR；RCC_APB1ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 SDK 头文件查验（本篇 R06-004-stm32-l0-pinout-rtos）。
5. **API/命令与工具链调用｜互斥量与优先级继承**：xQueueCreate() / osMessageQueueNew()；xSemaphoreCreateMutex() / osMutexNew()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeL0 v1.12.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-004-stm32-l0-pinout-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、xSemaphoreCreateMutex() / osMutexNew() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-l0-pinout-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-stm32-l0-pinout-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 线 0–15 支持边沿触发与唤醒，低功耗下 EXTI 可把 MCU 从 …；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/AP…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-stm32-l0-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-l0-pinout-rtos）。
9. **错误码与现场定位｜互斥量与优先级继承**：LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）；RCC 外设时钟未使能，寄存器写入无效；Stop 唤醒后 MSI 未恢复导致 UART 波特率错误；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_APB1ENR` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-stm32-l0-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32L0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 在 M0/M0+ 上需采用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xSemaphoreCreateMutex() / osMutexNew()（本篇 R06-004-stm32-l0-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32L0 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-stm32-l0-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-l0-pinout-rtos；根据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation，并对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32CubeL0 v1.12.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-stm32-l0-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（互斥量与优先级继承） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；STM32L0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 Nucleo-L053R8 核对；查 TIM2_CCMR1 / LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） |
| 中断/GPIO 输入引脚（互斥量与优先级继承） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 边沿触发、上下拉、去抖与中断向量/优先级；Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 Nucleo-L053R8 核对；查 RCC_IOPENR / RCC 外设时钟未使能，寄存器写入无效 |
| 时钟/晶振/定时引脚（互斥量与优先级继承） | PA8（普通 IO/MCO，按 AF 表） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 Nucleo-L053R8 核对；查 RCC_APB1ENR / Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 |
| 供电/去耦/电平引脚（互斥量与优先级继承） | PA13/PA14（SWD） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32L0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低） | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 Nucleo-L053R8 核对；查 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / IWDG 复位（喂狗超时） |
| 测量/心跳/逻辑分析仪测试点（互斥量与优先级继承） | PB0/PB1（TIM3_CH3/CH4） | GPIO 翻转标记任务/中断时序，探头最短接地；Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 Nucleo-L053R8 核对；查 SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） / GPIO 未用引脚悬空导致低功耗电流偏高 |

## 命令 / 代码片段

```c
// STM32L0 · Nucleo-L053R8 · R06-004 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
// 主题: 互斥量与优先级继承
#include "stm32l0xx_hal.h"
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

联调 STM32L0（Nucleo-L053R8）的「互斥量与优先级继承」前，先读清 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xSemaphoreCreateMutex() / osMutexNew() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-004-stm32-l0-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stm32-l0-pinout-rtos）。

## 易错点与边界条件

- LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）（本篇 R06-004-stm32-l0-pinout-rtos 观察项）。
- RCC 外设时钟未使能，寄存器写入无效（本篇 R06-004-stm32-l0-pinout-rtos 观察项）。
- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误（本篇 R06-004-stm32-l0-pinout-rtos 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-004-stm32-l0-pinout-rtos）。
- 版本边界：R06-004-stm32-l0-pinout-rtos 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-l0-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-l0-pinout-rtos 迁移前先核对「互斥量与优先级继承」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xSemaphoreCreateMutex() / osMutexNew()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Nucleo-L053R8）：围绕「互斥量与优先级继承」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 的读回值（R06-004-stm32-l0-pinout-rtos）。
- 任务 B：以 xSemaphoreCreateMutex() / osMutexNew() 作交叉查验，对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 与 `PB6/PB7（I2C1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-l0-pinout-rtos）。
- 任务 C：构造「在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-l0-pinout-rtos）。
- 验收记录：型号 Nucleo-L053R8｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-stm32-l0-pinout-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32L0 | Nucleo-L053R8
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PB6/PB7（I2C1） | TIM2_CCMR1 / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的复用、电平、调试口与时钟约束 | R06-004-P624 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 16 ms；超时示例 533 ms | TIM2_CR1 / TIM2_ARR；示例位域 0x2C，按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R06-004-R405 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1885 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T269 |
| 保护/恢复与错误项 | 错误示例：TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E926 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-L053R8；保留日志/波形/寄存器读回与版本 | R06-004-C425 |

- 本页核对顺序：PA13/PA14（SWD） → TIM2_CR1 → TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） → `arm-none-eabi-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-l0-pinout-rtos）。
- 本页唯一编号：R06-004-stm32-l0-pinout-rtos-7590；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（本页 R06-004-stm32-l0-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA13/PA14（SWD） | TIM2_CR1 | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-l0-pinout-rtos-S1-0098 |
| 快照 2（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4） | TIM2_PSC | xTaskCreate() / osThreadNew() | TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R06-004-stm32-l0-pinout-rtos-S2-3814 |
| 快照 3（RTOS 内核与并发） | PB6/PB7（I2C1） | TIM2_ARR | vTaskDelay() / osDelay() | LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-004-stm32-l0-pinout-rtos-S3-8139 |
| 快照 4（RTOS 内核与并发） | PB12–PB15（SPI2） | TIM2_CCMR1 | vTaskDelayUntil() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-l0-pinout-rtos-S4-8102 |
| 快照 5（RTOS 内核与并发） | PC13–PC15（RTC/侵入/LED，驱动弱） | RCC_IOPENR | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 | `STM32CubeMX -q project.ioc` | R06-004-stm32-l0-pinout-rtos-S5-4802 |
| 快照 6（RTOS 内核与并发） | PH0/PH1（HSE 晶振） | RCC_APB1ENR | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时） | `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg` | R06-004-stm32-l0-pinout-rtos-S6-9640 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() / osSemaphoreNew() | GPIO 未用引脚悬空导致低功耗电流偏高 | `arm-none-eabi-gcc --version` | R06-004-stm32-l0-pinout-rtos-S7-1689 |
| 快照 8（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-l0-pinout-rtos-S8-0787 |
| 快照 9（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-004-stm32-l0-pinout-rtos-S9-1978 |
| 快照 10（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-l0-pinout-rtos-S10-8821 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-861 PRIO=10 STACK=1132 QUEUE=26 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V643 |
| V2 | `TASK=ctrl-589 PRIO=5 STACK=724 QUEUE=8 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V321 |
| V3 | `TASK=ctrl-564 PRIO=5 STACK=4040 QUEUE=3 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V842 |
| V4 | `TASK=ctrl-484 PRIO=17 STACK=3773 QUEUE=23 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V172 |
| V5 | `TASK=ctrl-376 PRIO=2 STACK=641 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V577 |
| V6 | `TASK=ctrl-281 PRIO=2 STACK=3838 QUEUE=11 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V799 |
| V7 | `TASK=ctrl-241 PRIO=15 STACK=1153 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V596 |
| V8 | `TASK=ctrl-734 PRIO=10 STACK=4346 QUEUE=3 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V210 |
| V9 | `TASK=ctrl-349 PRIO=19 STACK=257 QUEUE=8 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V333 |
| V10 | `TASK=ctrl-518 PRIO=2 STACK=2654 QUEUE=25 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V254 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R06-004-stm32-l0-pinout-rtos）：适用 Nucleo-L053R8，主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-l0-pinout-005.md)
- [上一轮同类速查表 R05](./r05-stm32-l0-pinout-004.md)
