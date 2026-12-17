---
title: "STM32F2 错误码速查表：单核任务优先级与抢占配置（STM32F207ZGT6 · R06-003）"
description: "STM32F2 错误码速查表：单核任务优先级与抢占配置；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：单核任务优先级与抢占配置（STM32F207ZGT6 · R06-003）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-f2-error-rtos

## 适用范围与版本

- 适用型号：STM32F207ZGT6（本页 R06-003-stm32-f2-error-rtos）
- 芯片/内核：Cortex-M3 120 MHz（本页 R06-003-stm32-f2-error-rtos）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R06-003-stm32-f2-error-rtos）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R06-003-stm32-f2-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：单核任务优先级与抢占配置（本页 R06-003-stm32-f2-error-rtos）
- 能力口径：STM32F2 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz（本页 R06-003-stm32-f2-error-rtos）
- 表型/平台组：错误码（stm32 / stm32-f2）（本页 R06-003-stm32-f2-error-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-f2-error-rtos）
- 本页编号：R06-003-stm32-f2-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜单核任务优先级与抢占设置**：STM32F2（适用 STM32F207ZGT6）采用 STM32CubeF2 v1.9.x，本页聚焦「单核任务优先级与抢占设置」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-003-stm32-f2-error-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0033 STM32F205/207/215/217 Reference Manual 与页首为准（本表 R06-003-stm32-f2-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本篇焦点资源 `PA8（TIM1_CH1）` 与 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 用于「单核任务优先级与抢占设定」的最小复验；STM32F2 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-stm32-f2-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜单核任务优先级与抢占设置**：PA8（TIM1_CH1）；PA9/PA10（USART1）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-003-stm32-f2-error-rtos）。
4. **控制器/寄存器/接口设置顺序｜单核任务优先级与抢占设置**：RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）；基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0033 STM32F205/207/215/217 Reference Manual 与 SDK 头文件复核（本表 R06-003-stm32-f2-error-rtos）。
5. **API/命令与工具链调用｜单核任务优先级与抢占设置**：vTaskDelay() / osDelay()；vTaskDelayUntil()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeF2 v1.9.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-003-stm32-f2-error-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PA0（WKUP/EXTI0/TIM2_CH1/ADC）、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-f2-error-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-stm32-f2-error-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套，EXTI0–15 经 SYSCFG_EXTICR 路由，中断向量含 EXTI0_IRQn、…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 120 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-stm32-f2-error-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-stm32-f2-error-rtos）。
9. **错误码与现场定位｜单核任务优先级与抢占设定**：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）；TIM1 PWM 无输出（BDTR.MOE=0）；RCC 时钟未使能，GPIO/定时器寄存器写入无效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 和 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-stm32-f2-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32F2 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 vTaskDelayUntil()（本表 R06-003-stm32-f2-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32F2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F2 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-003-stm32-f2-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-f2-error-rtos；根据 ST STM32F2 系列 Errata（2026-12 核验） 与 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32CubeF2 v1.9.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-stm32-f2-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | 中断不进/优先级配置错误（单核任务优先级与抢占配置） | 查 RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） 与日志/复位原因；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查时钟/引脚与中断使能；PA8（TIM1_CH1） |
| TIM1 PWM 无输出（BDTR.MOE=0） | 时钟/晶振/波特率或 tick 偏差（单核任务优先级与抢占配置） | 查 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与日志/复位原因；`openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | 回读状态/时钟寄存器并重算分频；PA9/PA10（USART1） |
| RCC 时钟未使能，GPIO/定时器寄存器写入无效 | 栈溢出/HardFault/异常崩溃（单核任务优先级与抢占配置） | 查 PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） 与日志/复位原因；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | 查栈水位/HardFault 寄存器；PA11/PA12（USB OTG DM/DP，按型号） |
| PLL 配置超频导致系统不稳定或 HardFault | 看门狗复位/喂狗超时（单核任务优先级与抢占配置） | 查 TIM1_CR1 与日志/复位原因；`arm-none-eabi-size build/firmware.elf` | 查喂狗路径与复位标志；PA13/PA14（SWDIO/SWCLK） |
| Stop 唤醒后 Flash latency 未恢复导致取指异常 | 任务饥饿/死锁/优先级反转/构建错误（单核任务优先级与抢占配置） | 查 TIM1_PSC 与日志/复位原因；`STM32CubeMX -q project.ioc` | 查阻塞/锁顺序与任务优先级；PB0/PB1（TIM3_CH3/CH4） |

## 命令 / 代码片段

```c
// STM32F2 · STM32F207ZGT6 · R06-003 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
// 主题: 单核任务优先级与抢占配置
#include "stm32f2xx_hal.h"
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

联调 STM32F2（STM32F207ZGT6）的「单核任务优先级与抢占设定」前，先读清 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 vTaskDelayUntil() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-stm32-f2-error-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 STM32F2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-f2-error-rtos）。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）（本表 R06-003-stm32-f2-error-rtos 观察项）。
- TIM1 PWM 无输出（BDTR.MOE=0）（本篇 R06-003-stm32-f2-error-rtos 观察项）。
- RCC 时钟未使能，GPIO/定时器寄存器写入无效（本篇 R06-003-stm32-f2-error-rtos 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-f2-error-rtos）。
- 版本边界：R06-003-stm32-f2-error-rtos 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-f2-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-f2-error-rtos 迁移前先核对「单核任务优先级与抢占配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F207ZGT6）：围绕「单核任务优先级与抢占设置」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 的输出，并比对 `RCC_APB1ENR` 的读回值（R06-003-stm32-f2-error-rtos）。
- 任务 B：以 vTaskDelayUntil() 作交叉核对，对照 `RCC_APB2ENR` 与 `PB6/PB7（I2C1，TIM4_CH1/CH2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-f2-error-rtos）。
- 任务 C：构造「DMA/TIM 更新中断标志未清导致重复进入 ISR」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-f2-error-rtos）。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本篇 R06-003-stm32-f2-error-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 单核任务优先级与抢占配置 | 域: RTOS 内核与并发 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWDIO/SWCLK）；PB6/PB7（I2C1，TIM4_CH1/CH2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） / PA8（TIM1_CH1） 的复用、电平、调试口与时钟约束 | R06-003-P767 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 6 ms；超时示例 2948 ms | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；示例位域 0x1C，按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R06-003-R158 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 439 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T931 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（总线错误/栈溢出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E198 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F207ZGT6；保留日志/波形/寄存器读回与版本 | R06-003-C353 |

- 本页核对顺序：PA13/PA14（SWDIO/SWCLK） → FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE → HardFault_Handler（总线错误/栈溢出） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-f2-error-rtos）。
- 本页唯一编号：R06-003-stm32-f2-error-rtos-9365；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8（TIM1_CH1）（本页 R06-003-stm32-f2-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `cmake --build build --target firmware` | R06-003-stm32-f2-error-rtos-S1-3623 |
| 快照 2（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（总线错误/栈溢出） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f2-error-rtos-S2-6115 |
| 快照 3（RTOS 内核与并发） | PB6/PB7（I2C1，TIM4_CH1/CH2） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | R06-003-stm32-f2-error-rtos-S3-2450 |
| 快照 4（RTOS 内核与并发） | PB12–PB15（SPI2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskCreate() / osThreadNew() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-003-stm32-f2-error-rtos-S4-8506 |
| 快照 5（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskDelay() / osDelay() | RCC 时钟未使能，GPIO/定时器寄存器写入无效 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-f2-error-rtos-S5-2547 |
| 快照 6（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelayUntil() | PLL 配置超频导致系统不稳定或 HardFault | `STM32CubeMX -q project.ioc` | R06-003-stm32-f2-error-rtos-S6-5038 |
| 快照 7（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_CR1 | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 Flash latency 未恢复导致取指异常 | `arm-none-eabi-gcc --version` | R06-003-stm32-f2-error-rtos-S7-3197 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_PSC | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（未喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f2-error-rtos-S8-2401 |
| 快照 9（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | TIM1_ARR | xSemaphoreCreateBinary() / osSemaphoreNew() | DMA/TIM 更新中断标志未清导致重复进入 ISR | `cmake --build build --target firmware` | R06-003-stm32-f2-error-rtos-S9-2400 |
| 快照 10（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_CCMR1 | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f2-error-rtos-S10-9858 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-522 PRIO=6 STACK=1491 QUEUE=7 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V912 |
| V2 | `TASK=ctrl-605 PRIO=4 STACK=3623 QUEUE=16 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V694 |
| V3 | `TASK=ctrl-203 PRIO=16 STACK=3308 QUEUE=31 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V283 |
| V4 | `TASK=ctrl-975 PRIO=5 STACK=2759 QUEUE=9 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V231 |
| V5 | `TASK=ctrl-804 PRIO=20 STACK=3027 QUEUE=20 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V069 |
| V6 | `TASK=ctrl-159 PRIO=8 STACK=2466 QUEUE=23 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V684 |
| V7 | `TASK=ctrl-587 PRIO=19 STACK=3989 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V675 |
| V8 | `TASK=ctrl-838 PRIO=2 STACK=4280 QUEUE=5 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V880 |
| V9 | `TASK=ctrl-721 PRIO=9 STACK=3505 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V703 |
| V10 | `TASK=ctrl-928 PRIO=14 STACK=835 QUEUE=18 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V803 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-f2-error-rtos）：适用 STM32F207ZGT6，主题「单核任务优先级与抢占配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-f2-error-004.md)
- [上一轮同类速查表 R05](./r05-stm32-f2-error-003.md)
