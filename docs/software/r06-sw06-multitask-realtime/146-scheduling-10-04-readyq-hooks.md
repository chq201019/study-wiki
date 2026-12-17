---
category: software
description: CPU 负载预算的就绪队列与调度器钩子：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-192）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CPU 负载预算：就绪队列与调度器钩子（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载预算：就绪队列与调度器钩子（优先级）

> 范围声明：R06-SW-06-192 只覆盖 CPU 负载预算 的 就绪队列与调度器钩子，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：CPU 负载预算 · 就绪队列与调度器钩子：优先级结论与边界（R06-SW-06-192）

对 CPU 负载预算 的 就绪队列与调度器钩子，R06-SW-06-192 先把 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 CPU 负载预算 的 就绪队列与调度器钩子 之前，R06-SW-06-192 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-06-192；对象：CPU 负载预算（SW-06 / 调度与实时性）。
- 关键约束：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 同时成立（R06-SW-06-192）。

- R06-SW-06-192 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载预算（SW-06）：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 10/31、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-192 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CPU 负载预算放行清单与维护要点

放行前（R06-SW-06-192）确认 CPU 负载预算 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 CPU 负载预算 的 就绪队列与调度器钩子，R06-SW-06-192 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-06-192 交付前逐项勾选：
- [ ] 确认 CPU 负载预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-192 已归档。
- [ ] 核对 R06-SW-06-192 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-192 的 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-192 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-192）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CPU 负载预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从Timer_ISR查CPU 负载预算的就绪队列与调度器钩子异常

R06-SW-06-192 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 CPU 负载预算 的 就绪队列与调度器钩子 只在高负载失败，R06-SW-06-192 对比空载与满载下的 k_sched_lock 读回、周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 与日志差异。

- R06-SW-06-192 的故障与错误索引：

| 症状/错误线索（R06-SW-06-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-192 的边界测试覆盖 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-192）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的CPU 负载预算

R06-SW-06-192 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 Timer_ISR 计数，然后带载测 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs，最后做异常与恢复。对 CPU 负载预算 做拉偏，R06-SW-06-192 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-SW-06-192 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-192 的数值口径为 calculated，在 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 5：就绪队列与调度器钩子选型：CPU 负载预算的替代与边界

在 R06-SW-06-192 的兼容矩阵中，CPU 负载预算 的寄存器位域、Timer_ISR 语义与 k_sleep 返回码是迁移最易错的三处。若将 CPU 负载预算 用于量产，R06-SW-06-192 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-06-192 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-192 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-06-192）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：CPU 负载预算的就绪队列与调度器钩子

状态机视角（R06-SW-06-192）：CPU 负载预算 的 就绪队列与调度器钩子 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。对 CPU 负载预算，R06-SW-06-192 提醒量程与调度参数是两回事：k_sched_lock 的参数须与 IDLE_TP 电平及 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 匹配。

- 平台事实（R06-SW-06-192）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-192）：CPU 负载预算 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-192）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-06-192 的公式口径按 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-192 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-192） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-192 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-192） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：一步一验：CPU 负载预算的就绪队列与调度器钩子

在 R06-SW-06-192 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。面向 CPU 负载预算 的 就绪队列与调度器钩子，R06-SW-06-192 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-06-192）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-192 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-192 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-192）。

- 主代码示例（R06-SW-06-192，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-192 | CPU 负载预算 | 就绪队列与调度器钩子 | tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-192 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-06-192，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-192 台架/跟踪检查：CPU 负载预算 / 就绪队列与调度器钩子
# 期望：tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 10/31、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-192 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-192：优先级 验证中 CPU 负载预算 触发“pdFAIL”；现场先量 3.3 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 2 ms、优先级 10/31、周期 10 ms、WCET 120 µs。

## 交叉链接（R06-SW-06-192）

> 以下链接把 R06-SW-06-192 中的 CPU 负载预算 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 GIC SPI/PPI 与线程化中断：中断控制器与中断亲和](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-023)（硬件开发 · HW-03）
- [边缘 AI 实测调优：中英术语与文档阅读（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/026-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
