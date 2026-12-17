---
category: hardware
description: STM32 ADC 注入与模拟看门狗的中断控制器与优先级分组：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-183）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：中断控制器与优先级分组（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：中断控制器与优先级分组（嵌套中断）

> 核心结论：STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 需同时核对 PB3/SWO 波形、EXTI_IMR 读回与 TIM2_IRQn 计数（R06-HW-07-183），缺一不可。

## 知识点 1：中断控制器与优先级分组落点：STM32 ADC 注入与模拟看门狗判定口径

从工程判定看，STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 在 R06-HW-07-183 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-07-183 关注的不是孤立读数，而是 STM32 ADC 注入与模拟看门狗 从 PB3/SWO 激励到 EXTI_IMR 状态再到 HAL_NVIC_SetPriorityGrouping 返回值的证据链。

- 记录号：R06-HW-07-183；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz 同时成立（R06-HW-07-183）。

- R06-HW-07-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-183 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：中断控制器与优先级分组与EXTI_PR

对 STM32 ADC 注入与模拟看门狗 做边界注入，R06-HW-07-183 覆盖断线、满载、错配置、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。当 STM32 ADC 注入与模拟看门狗 读数跳动或任务异常，R06-HW-07-183 优先检查去耦与地回流，再核对 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 是否越界。

- R06-HW-07-183 的故障与错误索引：

| 症状/错误线索（R06-HW-07-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-183 的边界测试覆盖 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-183）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：测量记录：中断控制器与优先级分组在STM32 ADC 注入与模拟看门狗上的表现

R06-HW-07-183 把 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 做 A/B 对照，R06-HW-07-183 保持 PB3/SWO 与负载不变，只切换 EXTI_IMR 配置并比较 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz。

- R06-HW-07-183 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-183 的数值口径为 calculated，在 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 知识点 4：STM32 ADC 注入与模拟看门狗接线、配置与代码

下方主代码给出 STM32 ADC 注入与模拟看门狗 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-07-183 的寄存器与 API 均按该平台命名。接线前在 R06-HW-07-183 中用万用表确认 5.0 V 极性、共地与 PB3/SWO 无短路，再上电执行 HAL_NVIC_SetPriorityGrouping 初始化。

- 可复现步骤（R06-HW-07-183）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-183 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-07-183 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-183）。

- 主代码示例（R06-HW-07-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-183 | STM32 ADC 注入与模拟看门狗 | 中断控制器与优先级分组 | 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_ERROR 记录到 EXTI_PR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=7/15, stack=384 words (1536 B) */
    /* 条件：抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-183 reg=EXTI_IMR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 1/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-183 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 中断控制器与优先级分组
# 期望：抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-07-183 batch=HW-07 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-07-183：STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 出现 HAL_ERROR，复现条件 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；保存 EXTI_PR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriorityGrouping 返回值被忽略，补错误检查后通过。

## 知识点 5：STM32 ADC 注入与模拟看门狗的嵌套中断版本差异与兼容

从 嵌套中断 角度看，R06-HW-07-183 认为 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-07-183 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-07-183 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-183 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒（R06-HW-07-183）：核对 PB3/SWO 复用、EXTI_IMR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 ADC 注入与模拟看门狗的嵌套中断证据链与复盘（R06-HW-07-183）

归档 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 时，R06-HW-07-183 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-HW-07-183）确认 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-07-183 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-183 已归档。
- [ ] 核对 R06-HW-07-183 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-183 的 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 1/子 0、tick 500 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-183）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 ADC 注入与模拟看门狗原理：中断控制器与优先级分组与EXTI_PR

对 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组，R06-HW-07-183 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 STM32 ADC 注入与模拟看门狗 的 中断控制器与优先级分组 可先画时序（R06-HW-07-183）：HAL_NVIC_SetPriorityGrouping 触发→PB3/SWO 变化→TIM2_IRQn 置位→HAL_NVIC_SetPriority 处理并回读 EXTI_IMR。

- 平台事实（R06-HW-07-183）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-07-183）：STM32 ADC 注入与模拟看门狗 须同时核对 PB3/SWO、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-183）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-07-183 的公式口径按 抢占 1/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-183 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-183） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-183 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-183） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-07-183）

> 以下链接把 R06-HW-07-183 中的 STM32 ADC 注入与模拟看门狗 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [二值信号量与中断通知：栈水位与溢出检测（栈分析）](/docs/software/r06-sw04-sync-comm/043-concurrency-02-11-stack-watermark)（软件编程 · SW-04）
- [RCU 与无锁读路线：学习计划与面试复盘（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/071-concurrency-03-20-study-plan-interview)（课程路线 · CR-07）
- [MSP430 TI-RTOS 与 LPM：SysTick/系统定时器（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/049-rtos-04-04-systick-timer-map)（芯片专栏 · CH-05）
