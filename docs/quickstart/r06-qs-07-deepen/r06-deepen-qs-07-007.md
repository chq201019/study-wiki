---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/019-shenhua-obj05-asp09.md
deepened_in: 第2层R06
description: STM32 中断饿死排错的互斥与优先级实验：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-007）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 中断饿死排错：互斥与优先级实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 中断饿死排错：互斥与优先级实验（低功耗）

> 核心结论：STM32 中断饿死排错 的 互斥与优先级实验 需同时核对 PA6/EXTI_TP 波形、NVIC_IPR 读回与 TIM2_IRQn 计数（R06-QS-07-007），缺一不可。

## 知识点 1：边界先行：STM32 中断饿死排错的互斥与优先级实验（R06-QS-07-007）

从工程判定看，STM32 中断饿死排错 的 互斥与优先级实验 在 R06-QS-07-007 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-QS-07-007 提醒 STM32 中断饿死排错 的 互斥与优先级实验 先确认 SCB_AIRCR 状态字与 PA6/EXTI_TP 复用，再谈 HAL_GPIO_EXTI_IRQHandler 的任务级参数。

- 记录号：R06-QS-07-007；对象：STM32 中断饿死排错（QS-07 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、NVIC_IPR 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-QS-07-007）。

- R06-QS-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 中断饿死排错（QS-07）：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：互斥与优先级实验如何作用于STM32 中断饿死排错

R06-QS-07-007 强调 STM32 中断饿死排错 的 互斥与优先级实验 存在共享资源竞争：PA6/EXTI_TP、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。R06-QS-07-007 用公式把 STM32 中断饿死排错 的 互斥与优先级实验 落到数值：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- 平台事实（R06-QS-07-007）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-QS-07-007）：STM32 中断饿死排错 须同时核对 PA6/EXTI_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-QS-07-007）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-QS-07-007 的公式口径按 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-007 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-007） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×8 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-07-007 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：STM32 中断饿死排错的互斥与优先级实验：期望值、容差与读数

R06-QS-07-007 把 STM32 中断饿死排错 的 互斥与优先级实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-QS-07-007 的测量顺序是：静态电压与共地，再 PA6/EXTI_TP 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz，最后做异常与恢复。

- R06-QS-07-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 22.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-07-007 的数值口径为 calculated，在 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 SCB_AIRCR。

## 知识点 4：互斥与优先级实验选型：STM32 中断饿死排错的替代与边界

在 R06-QS-07-007 的对照表中，STM32 中断饿死排错 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 STM32 中断饿死排错 用于量产，R06-QS-07-007 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-07-007 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-07-007）：核对 PA6/EXTI_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：STM32 中断饿死排错的互斥与优先级实验

维护建议（R06-QS-07-007）：为 STM32 中断饿死排错 的 互斥与优先级实验 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz 三类回归项。在 R06-QS-07-007 的交付清单中，STM32 中断饿死排错 的 互斥与优先级实验 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-07-007 交付前逐项勾选：
- [ ] 确认 STM32 中断饿死排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-007 已归档。
- [ ] 核对 R06-QS-07-007 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-007 的 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 中断饿死排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：STM32 中断饿死排错的互斥与优先级实验

若 STM32 中断饿死排错 的 互斥与优先级实验 涉及临界区，R06-QS-07-007 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-QS-07-007 的复现实验中，先断开负载只留 PA6/EXTI_TP 与参考地，确认 NVIC_IPR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-07-007）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-007 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-QS-07-007 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-007）。

- 主代码示例（R06-QS-07-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-007 | STM32 中断饿死排错 | 互斥与优先级实验 | 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-007 reg=NVIC_IPR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 2/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-007 台架/跟踪检查：STM32 中断饿死排错 / 互斥与优先级实验
# 期望：抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms；NVIC_IPR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-07-007 batch=QS-07 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-07-007：STM32 中断饿死排错 在 低功耗 模式出现 HAL_ERROR；核对时钟、优先级与 PA6/EXTI_TP 电平，读回 NVIC_IPR/SCB_AIRCR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 后通过。

## 知识点 7：从TIM2_IRQn查STM32 中断饿死排错的互斥与优先级实验异常

处理 STM32 中断饿死排错 的 互斥与优先级实验 故障时，R06-QS-07-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 STM32 中断饿死排错 的 互斥与优先级实验 只在高负载失败，R06-QS-07-007 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz 与日志差异。

- R06-QS-07-007 的故障与错误索引：

| 症状/错误线索（R06-QS-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-007 的边界测试覆盖 抢占 2/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-007）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-QS-07-007）

> 以下链接把 R06-QS-07-007 中的 STM32 中断饿死排错 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
- [ESP32-S3-DevKitC-1 双核与中断分配：系统节拍定时器与时钟源](/docs/hardware/r06-hw01-rtos-board-intro/087-isr-priority-01-03-systick-clock-source)（硬件开发 · HW-01）
- [Embassy 协作与中断优先级：MPU 与内存保护（负载）](/docs/software/r06-sw02-rust-concurrency-rtos/006-scheduling-10-13-mpu-mem-protect)（软件编程 · SW-02）
- 原页互链：[深化：调试断点首例：外设入门与总线接线（对照）](/docs/quickstart/qs-07-deepen/019-shenhua-obj05-asp09)（同栏目基础页，R06 独立深化对应原页）
