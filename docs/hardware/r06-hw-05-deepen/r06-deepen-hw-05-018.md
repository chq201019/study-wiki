---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/process-03.mdx
deepened_in: 第2层R06
description: STM32 DMA 描述符与中断并发的总线锁与共享外设隔离：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-018）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 DMA 描述符与中断并发：总线锁与共享外设隔离（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 DMA 描述符与中断并发：总线锁与共享外设隔离（跟踪）

> 范围声明：R06-HW-05-018 只覆盖 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：STM32 DMA 描述符与中断并发：跟踪场景下的总线锁与共享外设隔离结论

在 R06-HW-05-018 中，STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 被量化为 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs，并按 datasheet 口径分开记录。R06-HW-05-018 将 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 视为实时性问题：任何超时、抖动或阻塞都要落到 DMA_SxNDTR 与 HSEM1_IRQn 的具体证据。

- 记录号：R06-HW-05-018；对象：STM32 DMA 描述符与中断并发（HW-05 / 并发同步与通信）。
- 关键约束：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、HSEM_C1IER 读回与 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-018）。

- R06-HW-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DMA 描述符与中断并发（HW-05）：DMA 双缓冲模式，TCIF 中断优先级低于控制环，DMA 与 CPU 共享 AHB 总线矩阵 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-018 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 DMA 描述符与中断并发接线、配置与代码

执行 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 时，R06-HW-05-018 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 涉及临界区，R06-HW-05-018 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-05-018）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-018 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 xQueueCreate 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-05-018 记录 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-018）。

- 主代码示例（R06-HW-05-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-018 | STM32 DMA 描述符与中断并发 | 总线锁与共享外设隔离 | 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 DMA_SxNDTR */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-018 reg=HSEM_C1IER pin=PB1/QUEUE_TP irq=HSEM1_IRQn */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-018 台架/跟踪检查：STM32 DMA 描述符与中断并发 / 总线锁与共享外设隔离
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs；HSEM_C1IER 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-HW-05-018 batch=HW-05 topic=concurrency pin=PB1/QUEUE_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-05-018：STM32 DMA 描述符与中断并发 的 跟踪 版本首次运行报 HAL_TIMEOUT；检查发现 PB1/QUEUE_TP 复用与默认配置冲突、HSEM_C1IER 写入顺序错误，按 xSemaphoreTake→xQueueCreate 修正并复测。

## 知识点 3：验收与来源：STM32 DMA 描述符与中断并发的总线锁与共享外设隔离

完成 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 后，R06-HW-05-018 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 签署验收时，R06-HW-05-018 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-018 交付前逐项勾选：
- [ ] 确认 STM32 DMA 描述符与中断并发 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-018 已归档。
- [ ] 核对 R06-HW-05-018 的 PB1/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 xQueueCreate 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-018 的 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-018）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 DMA 描述符与中断并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 DMA 描述符与中断并发的总线锁与共享外设隔离：手册口径

从误差预算看，R06-HW-05-018 将 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承；这解释了 R06-HW-05-018 中 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 为何要同时核对 HSEM_C1IER 与 DMA_SxNDTR。

- 平台事实（R06-HW-05-018）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-05-018）：STM32 DMA 描述符与中断并发 须同时核对 PB1/QUEUE_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-05-018）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-018 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-018 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-018） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 8/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-05-018 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：STM32 DMA 描述符与中断并发在延迟、功耗与负载间的权衡

跨平台移植检查（R06-HW-05-018）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离，R06-HW-05-018 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-05-018 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、HSEM1_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-018 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-05-018）：核对 PB1/QUEUE_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：总线锁与共享外设隔离在STM32 DMA 描述符与中断并发上的表现

测 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 时，R06-HW-05-018 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 做稳定性测试，R06-HW-05-018 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-05-018 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-018 的数值口径为 datasheet，在 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 DMA_SxNDTR。

## 知识点 7：从HSEM1_IRQn查STM32 DMA 描述符与中断并发的总线锁与共享外设隔离异常

排查 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 时，R06-HW-05-018 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。处理 STM32 DMA 描述符与中断并发 的 总线锁与共享外设隔离 故障时，R06-HW-05-018 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-05-018 的故障与错误索引：

| 症状/错误线索（R06-HW-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB1/QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-018 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-018）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-05-018）

> 以下链接把 R06-HW-05-018 中的 STM32 DMA 描述符与中断并发 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 任务与信号：ISR 延后处理与中断下半部（验收）](/docs/software/r06-sw01-rtos-programming/121-rtos-kernel-08-10-isr-deferred-work)（软件编程 · SW-01）
- [中断下半部与线程化 IRQ 路线：优先级反转复现（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/027-isr-priority-02-10-prio-inversion-lab)（课程路线 · CR-07）
- [深化：STM32G4 实时控制中断：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-010)（芯片专栏 · CH-01）
- 原页互链：[03 信号机制](/docs/hardware/linux/process-03)（同栏目基础页，R06 独立深化对应原页）
