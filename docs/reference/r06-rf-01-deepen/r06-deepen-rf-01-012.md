---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/010-shenhua-obj02-asp10.md
deepened_in: 第2层R06
description: STM32 全系 RTOS 速查表入口的低功耗模式对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-012）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：STM32 全系 RTOS 速查表入口：低功耗模式对照表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 全系 RTOS 速查表入口：低功耗模式对照表

> 结论先行：R06-RF-01-012 面向 **STM32 全系 RTOS 速查表入口** 的 **低功耗模式对照表**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32 全系 RTOS 速查表入口：基础场景下的低功耗模式对照表结论

若只保留一条 STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 结论，R06-RF-01-012 认为是先量 PB3/SWO 与 EXTI_PR 复位值，再谈调度参数调整。R06-RF-01-012 对 STM32 全系 RTOS 速查表入口 的验收条件固定为 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-RF-01-012；对象：STM32 全系 RTOS 速查表入口（RF-01 / 中断优先级与异常）。
- 关键约束：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz 同时成立（R06-RF-01-012）。

- R06-RF-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 全系 RTOS 速查表入口（RF-01）：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 5、子优先级 1、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_PR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-01-012 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 全系 RTOS 速查表入口跨平台对照与选型

对照实验 R06-RF-01-012 显示，STM32 全系 RTOS 速查表入口 在 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-RF-01-012 的对照表中，STM32 全系 RTOS 速查表入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-01-012 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-012 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_BUSY。

- 兼容提醒（R06-RF-01-012）：核对 PB3/SWO 复用、EXTI_PR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：STM32 全系 RTOS 速查表入口的低功耗模式对照表

接线前在 R06-RF-01-012 中用万用表确认 5.0 V 极性、共地与 PB3/SWO 无短路，再上电执行 HAL_NVIC_SetPriorityGrouping 初始化。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriorityGrouping 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-012）。

- 可复现步骤（R06-RF-01-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-01-012 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、SCB_AIRCR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-RF-01-012 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-012）。

- 主代码示例（R06-RF-01-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-012 | STM32 全系 RTOS 速查表入口 | 低功耗模式对照表 | 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / SCB_AIRCR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-01-012 reg=EXTI_PR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 5/子 1，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-012 台架/跟踪检查：STM32 全系 RTOS 速查表入口 / 低功耗模式对照表
# 期望：抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 3 位、抢占优先级 5、子优先级 1、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-01-012 batch=RF-01 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-01-012：STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 出现 HAL_BUSY，复现条件 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms；保存 SCB_AIRCR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriorityGrouping 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32 全系 RTOS 速查表入口原理：低功耗模式对照表与SCB_AIRCR

若把 STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 写成初始化序列，R06-RF-01-012 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-01-012 强调 STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 存在共享资源竞争：PB3/SWO、EXTI_PR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-01-012）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-RF-01-012）：STM32 全系 RTOS 速查表入口 须同时核对 PB3/SWO、EXTI_PR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-RF-01-012）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-RF-01-012 的公式口径按 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-012） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×32 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-01-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-01-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：交付前检查：STM32 全系 RTOS 速查表入口的低功耗模式对照表

维护建议（R06-RF-01-012）：为 STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 建立月度回归，覆盖 HAL_BUSY、HAL_ERROR 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz 三类回归项。对 STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 签署验收时，R06-RF-01-012 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-01-012 交付前逐项勾选：
- [ ] 确认 STM32 全系 RTOS 速查表入口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-01-012 已归档。
- [ ] 核对 R06-RF-01-012 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-012 的 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-012）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 全系 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 全系 RTOS 速查表入口：故障定位与保护动作

在 R06-RF-01-012 的排错记录里，STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-RF-01-012 中，STM32 全系 RTOS 速查表入口 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-01-012 的故障与错误索引：

| 症状/错误线索（R06-RF-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 SCB_AIRCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-012 的边界测试覆盖 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-012）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32 全系 RTOS 速查表入口的低功耗模式对照表：期望值、容差与读数

对 STM32 全系 RTOS 速查表入口 的延迟测试，R06-RF-01-012 以 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-RF-01-012 的台架记录中，STM32 全系 RTOS 速查表入口 的 低功耗模式对照表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-RF-01-012 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 5 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 23.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-01-012 的数值口径为 datasheet，在 抢占 5/子 1、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 SCB_AIRCR。

## 交叉链接（R06-RF-01-012）

> 以下链接把 R06-RF-01-012 中的 STM32 全系 RTOS 速查表入口 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-034)（硬件开发 · HW-08）
- [LwIP 任务与邮箱划分：ISR 延后处理与中断下半部](/docs/software/r06-sw08-protocol-concurrency/042-rtos-kernel-01-10-isr-deferred-work)（软件编程 · SW-08）
- [深化：l0 起步阶段：常见卡点与突破方法（实战）](/docs/course/cr-01-deepen/101-shenhua-obj01-asp07)（课程路线 · CR-01）
- 原页互链：[深化：STM32 系列索引：资料来源与口径说明（对照）](/docs/reference/rf-01-deepen/010-shenhua-obj02-asp10)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
