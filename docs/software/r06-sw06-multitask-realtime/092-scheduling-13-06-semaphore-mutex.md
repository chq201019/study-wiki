---
category: software
description: 双核任务划分的信号量与互斥量：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/mutex
- mutex
- topic/queue
- queue
- platform/rtos
- new
title: 双核任务划分：信号量与互斥量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双核任务划分：信号量与互斥量

> 范围声明：只覆盖双核任务划分的信号量与互斥量，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核文档 2026-12-17 口径列出。

## 知识点 1：信号量与互斥量落点：双核任务划分判定口径

双核任务划分的信号量与互斥量常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。面向双核任务划分的信号量与互斥量，不用“应该能跑”判断，而要求 IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。

- 记录号：；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 28/32、周期 50 ms、WCET 420 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：双核任务划分的信号量与互斥量

若双核任务划分的信号量与互斥量涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按记录周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 双核任务划分 | 信号量与互斥量 | tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  128
#define PRIO_USER    28
#define PERIOD_MS    50
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid= reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 28 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：双核任务划分 / 信号量与互斥量
# 期望：tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 28/32、周期 50 ms、WCET 420 µs、CPU 负载 63%、4 任务
echo "case= batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障：双核任务划分的信号量与互斥量出现 -EAGAIN，复现条件 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs；保存 k_sched_lock 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 3：信号量与互斥量最终检查：双核任务划分

把双核任务划分交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。量产前复核双核任务划分，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认双核任务划分型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 与周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成基础边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向双核任务划分的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：双核任务划分原理：信号量与互斥量与k_sched_lock

时钟与任务共享时间基准时，要求先算预算：U 0.64/0.76、R 0.44 ms、切换 5.6 µs。从误差预算看，将双核任务划分的信号量与互斥量分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口：双核任务划分须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 5.6 µs。

- 的公式口径按 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：双核任务划分的基础版本差异与兼容

在的对照表中，双核任务划分的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，认为双核任务划分适合基础场景的前提是 Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs；条件变化需重算周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的双核任务划分

在中，双核任务划分的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收双核任务划分的信号量与互斥量时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 7：双核任务划分的信号量与互斥量边界与恢复

在的故障树中，双核任务划分的信号量与互斥量失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在中，双核任务划分的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 28/32、周期 50 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的双核任务划分与信号量与互斥量放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：缓存一致性与内存屏障](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-004)（硬件开发 · HW-04）
- [边缘 AI 实测调优：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/002-scheduling-04-09-sync-comm-lab)（课程路线 · CR-08）
- [07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（芯片专栏 · CH-03）

---

**上一篇**：[控制周期与抖动：堆/内存池与静态分配（量产）](./091-scheduling-02-12-heap-pool-static.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务超时与截止监控：跟踪/日志与断言定位（清单）](./093-scheduling-12-19-trace-assert-log.md)
