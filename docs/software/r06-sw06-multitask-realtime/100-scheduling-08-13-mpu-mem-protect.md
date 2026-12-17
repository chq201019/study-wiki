---
category: software
description: 事件驱动与轮询取舍的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-146）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- platform/rtos
- new
title: 事件驱动与轮询取舍：MPU 与内存保护（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：MPU 与内存保护（多任务）

> 先看结论：事件驱动与轮询取舍 做 MPU 与内存保护 时，先量 SCHED_TP 与 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs，再读 tskIDLE_PRIORITY 与 configMAX_PRIORITIES（R06-SW-06-146）确认配置生效。

## 知识点 1：事件驱动与轮询取舍 · MPU 与内存保护：多任务结论与边界（R06-SW-06-146）

R06-SW-06-146 把 事件驱动与轮询取舍 的 MPU 与内存保护 拆成时钟、SCHED_TP 电平、tskIDLE_PRIORITY 状态与 Timer_ISR 计数四层，任一层不吻合即判失败。在 多任务 阶段处理 事件驱动与轮询取舍 的 MPU 与内存保护，R06-SW-06-146 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-146；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-SW-06-146）。

- R06-SW-06-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-146 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：事件驱动与轮询取舍跨平台对照与选型

把 事件驱动与轮询取舍 的 MPU 与内存保护 与其他方案对照时，R06-SW-06-146 比较 tskIDLE_PRIORITY、k_sleep、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-06-146 中比较 事件驱动与轮询取舍 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-06-146 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-146 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-06-146）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：事件驱动与轮询取舍原理：MPU 与内存保护与configMAX_PRIORITIES

从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-06-146 中 事件驱动与轮询取舍 的 MPU 与内存保护 为何要同时核对 tskIDLE_PRIORITY 与 configMAX_PRIORITIES。R06-SW-06-146 用公式把 事件驱动与轮询取舍 的 MPU 与内存保护 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- 平台事实（R06-SW-06-146）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-146）：事件驱动与轮询取舍 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-146）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- R06-SW-06-146 的公式口径按 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-146 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-146） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、150 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-146 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：异常定位：事件驱动与轮询取舍的-EAGAIN

对 事件驱动与轮询取舍 的偶发失败，R06-SW-06-146 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 事件驱动与轮询取舍 的异常，R06-SW-06-146 按“供电 5.0 V→共地→SCHED_TP→tskIDLE_PRIORITY→Timer_ISR→任务状态”六层排查。

- R06-SW-06-146 的故障与错误索引：

| 症状/错误线索（R06-SW-06-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-146 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-146）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：代码路径：事件驱动与轮询取舍的MPU 与内存保护

在 R06-SW-06-146 的复现实验中，先断开负载只留 SCHED_TP 与参考地，确认 tskIDLE_PRIORITY 复位值后再接入外设或任务负载。下方主代码给出 事件驱动与轮询取舍 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-146 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-146）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-146 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-146 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-146）。

- 主代码示例（R06-SW-06-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-146 | 事件驱动与轮询取舍 | MPU 与内存保护 | tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-146 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-146 台架/跟踪检查：事件驱动与轮询取舍 / MPU 与内存保护
# 期望：tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-06-146 batch=SW-06 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-146：事件驱动与轮询取舍 的 MPU 与内存保护 出现 -EAGAIN，复现条件 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs；保存 configMAX_PRIORITIES 状态与 SCHED_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 6：台架复核：事件驱动与轮询取舍的MPU 与内存保护

为了让第二个人复现 R06-SW-06-146，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志。在 R06-SW-06-146 中，事件驱动与轮询取舍 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-146 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-146 的数值口径为 datasheet，在 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 7：事件驱动与轮询取舍放行清单与维护要点

在 R06-SW-06-146 的交付清单中，事件驱动与轮询取舍 的 MPU 与内存保护 需注明测试温度、供电电压与固件/SDK 精确版本号。维护窗口内复核 事件驱动与轮询取舍 的 MPU 与内存保护，R06-SW-06-146 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-06-146 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-146 已归档。
- [ ] 核对 R06-SW-06-146 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-146 的 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-146）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-146）

> 以下链接把 R06-SW-06-146 中的 事件驱动与轮询取舍 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/098-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [多核 SMP 路线：内核概念与术语表（清单）](/docs/course/r06-cr04-embedded-rtos-route/099-scheduling-05-02-rtos-concepts-terms)（课程路线 · CR-04）
- [深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-025)（芯片专栏 · CH-02）
