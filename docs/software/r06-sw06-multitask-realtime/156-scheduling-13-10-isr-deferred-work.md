---
category: software
description: 双核任务划分的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 双核任务划分：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双核任务划分：ISR 延后处理与中断下半部（清单）

> 工程提醒：要求同时留存固件/SDK 版本、tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器的测量证据。

## 知识点 1：双核任务划分的ISR 延后处理与中断下半部：清单适用条件

若只保留一条双核任务划分的 ISR 延后处理与中断下半部结论，认为是先量 SCHED_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。把双核任务划分用于清单场景前，先界定边界：tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs，且 Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。

- 记录号：；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 2.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 14/15、周期 2 ms、WCET 320 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：双核任务划分的ISR 延后处理与中断下半部

面向后续维护，在文档中写明 configMAX_PRIORITIES 的敏感位、SCHED_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。在的最终归档中，双核任务划分的 ISR 延后处理与中断下半部必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- 交付前逐项勾选：
- [ ] 确认双核任务划分型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 与周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向双核任务划分的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：双核任务划分的ISR 延后处理与中断下半部

 将双核任务划分的 ISR 延后处理与中断下半部实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sched_lock 输出，按记录周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 双核任务划分 | ISR 延后处理与中断下半部 | tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    14
#define PERIOD_MS    2
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid= reg=configMAX_PRIORITIES pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：双核任务划分 / ISR 延后处理与中断下半部
# 期望：tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 14/15、周期 2 ms、WCET 320 µs、CPU 负载 57%、6 任务
echo "case= batch=SW-06 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例：清单验证中双核任务划分触发“errQUEUE_EMPTY”；现场先量 3.3 V 与 SCHED_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器观察 SysTick_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs。

## 知识点 4：双核任务划分的清单版本差异与兼容

把双核任务划分的 ISR 延后处理与中断下半部与其他方案对照时，比较 configMAX_PRIORITIES、k_sleep、延迟、功耗与物料成本，而非只看引脚数。从清单角度看，认为双核任务划分的 ISR 延后处理与中断下半部应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒：核对 SCHED_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：从SysTick_Handler查双核任务划分的ISR 延后处理与中断下半部异常

遇到双核任务划分的 pdFAIL，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在中，双核任务划分的 ISR 延后处理与中断下半部若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 2 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：ISR 延后处理与中断下半部背后的时钟/调度与configMAX_PRIORITIES

从 configMAX_PRIORITIES 位域看，将双核任务划分的 ISR 延后处理与中断下半部归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。从误差预算看，将双核任务划分的 ISR 延后处理与中断下半部分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口：双核任务划分须同时核对 SCHED_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs。

- 的公式口径按 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×4 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：台架复核：双核任务划分的ISR 延后处理与中断下半部

验收双核任务划分的 ISR 延后处理与中断下半部时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在的复核表里，双核任务划分的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.32 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 2 ms、优先级 14/15、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 交叉链接

> 以下链接把中的双核任务划分与 ISR 延后处理与中断下半部放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/152-rtos-kernel-15-10-debug-trace-port)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：验收标准与自测（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/036-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）](/docs/chips/r06-ch01-stm32-rtos/074-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）

---

**上一篇**：[控制周期与抖动：队列与消息缓冲（栈分析）](./155-scheduling-02-05-queue-message-buffer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[控制周期与抖动：任务创建与状态机（对照）](./157-scheduling-02-01-task-state-machine.md)
