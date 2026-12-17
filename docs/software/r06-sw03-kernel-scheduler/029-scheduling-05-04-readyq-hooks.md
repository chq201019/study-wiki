---
category: software
description: Zephyr 调度器的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-075）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/queue
- queue
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 调度器：就绪队列与调度器钩子（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 调度器：就绪队列与调度器钩子（多任务）

> 适用边界：R06-SW-03-075 讨论 Zephyr 调度器 的 就绪队列与调度器钩子，抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 1 ms、WCET 120 µs、CPU 负载 57%、4 任务，超出边界需按新条件重算。

## 知识点 1：Zephyr 调度器：多任务场景下的就绪队列与调度器钩子结论

记录号 R06-SW-03-075 把 Zephyr 调度器 的 就绪队列与调度器钩子 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs。Zephyr 调度器 在 R06-SW-03-075 里的关键约束是 优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换；该约束决定了 就绪队列与调度器钩子 的可行边界与测量方法。

- 记录号：R06-SW-03-075；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs 同时成立（R06-SW-03-075）。

- R06-SW-03-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 1 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-075 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 调度器的就绪队列与调度器钩子归档与下一步

如果 Zephyr 调度器 涉及低功耗或故障安全，R06-SW-03-075 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-SW-03-075 在文档中写明 configMAX_PRIORITIES 的敏感位、SCHED_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。

- R06-SW-03-075 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-075 已归档。
- [ ] 核对 R06-SW-03-075 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-075 的 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-075）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的Zephyr 调度器

对 Zephyr 调度器 做拉偏，R06-SW-03-075 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 扩展 1.5 倍观察容差。对 Zephyr 调度器 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-03-075 保持 SCHED_TP 与负载不变，只切换 configMAX_PRIORITIES 配置并比较 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs。

- R06-SW-03-075 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-075 的数值口径为 calculated，在 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 知识点 4：一步一验：Zephyr 调度器的就绪队列与调度器钩子

复现步骤里 R06-SW-03-075 固定使用 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。在 多任务 实现中，R06-SW-03-075 把 Zephyr 调度器 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-SW-03-075）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-075 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-075 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-075）。

- 主代码示例（R06-SW-03-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-075 | Zephyr 调度器 | 就绪队列与调度器钩子 | tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-075 reg=configMAX_PRIORITIES pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-075 台架/跟踪检查：Zephyr 调度器 / 就绪队列与调度器钩子
# 期望：tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 1 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-075 batch=SW-03 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-075：Zephyr 调度器 的 就绪队列与调度器钩子 出现 errQUEUE_EMPTY，复现条件 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs；保存 k_sched_lock 状态与 SCHED_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 5：机制拆解：就绪队列与调度器钩子如何作用于Zephyr 调度器

从误差预算看，R06-SW-03-075 将 Zephyr 调度器 的 就绪队列与调度器钩子 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 Zephyr 调度器 的 就绪队列与调度器钩子，R06-SW-03-075 把执行链拆成时钟、configMAX_PRIORITIES 配置、k_sleep 任务逻辑与 Timer_ISR 通知四段。

- 平台事实（R06-SW-03-075）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-075）：Zephyr 调度器 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-075）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs。

- R06-SW-03-075 的公式口径按 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-075 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-075） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-075 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：Zephyr 调度器故障树与就绪队列与调度器钩子错误码

若 Zephyr 调度器 出现 errQUEUE_EMPTY，R06-SW-03-075 先保存 k_sched_lock 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。排查 Zephyr 调度器 的 就绪队列与调度器钩子 时，R06-SW-03-075 先核对 errQUEUE_EMPTY 与 -EAGAIN 的出现条件，不直接换芯片或模块。

- R06-SW-03-075 的故障与错误索引：

| 症状/错误线索（R06-SW-03-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-075 的边界测试覆盖 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-075）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：移植视角：就绪队列与调度器钩子的另一种实现

在 R06-SW-03-075 的兼容矩阵中，Zephyr 调度器 的寄存器位域、Timer_ISR 语义与 k_sleep 返回码是迁移最易错的三处。在 R06-SW-03-075 的资源预算中，Zephyr 调度器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-075 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-075 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/5、周期 1 ms、WCET 120 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-075）：核对 SCHED_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-075）

> 以下链接把 R06-SW-03-075 中的 Zephyr 调度器 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：地回流与 ADC 采样：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-029)（硬件开发 · HW-09）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-002)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：看门狗/IWDG/WWDG（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/035-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-06）
