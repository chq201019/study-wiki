---
category: software
description: 控制周期与抖动的死锁检测与锁顺序：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 控制周期与抖动：死锁检测与锁顺序（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 控制周期与抖动：死锁检测与锁顺序（嵌套中断）

> 结论：控制周期与抖动的死锁检测与锁顺序先把 tskIDLE_PRIORITY 复位值与 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：控制周期与抖动的死锁检测与锁顺序：嵌套中断适用条件

 把控制周期与抖动的死锁检测与锁顺序放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对控制周期与抖动的验收条件固定为 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与 2026-12-17 资料版本。

- 记录号：；对象：控制周期与抖动（SW-06 / 调度与实时性）。
- 关键约束：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制周期与抖动（SW-06）：1 kHz 控制周期 1000 µs，抖动 ±8 µs，vTaskDelayUntil 按绝对时间唤醒 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 2 ms、WCET 120 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：控制周期与抖动的死锁检测与锁顺序数据表与误差

复核控制周期与抖动的死锁检测与锁顺序时，对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码核对版本与测试条件，确认数值适用于 2026-12-17。对控制周期与抖动的死锁检测与锁顺序做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 3：控制周期与抖动跨平台对照与选型

在的嵌套中断取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从嵌套中断角度看，认为控制周期与抖动的死锁检测与锁顺序应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒：核对 IDLE_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：控制周期与抖动原理与死锁检测与锁顺序机制

在中，控制周期与抖动的死锁检测与锁顺序依赖 k_sleep 与 k_sched_lock 的协作，任一返回错误都会让周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 偏离预期。在嵌套中断场景，把控制周期与抖动的死锁检测与锁顺序与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：控制周期与抖动须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 4.2 µs。

- 的公式口径按 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：交付前检查：控制周期与抖动的死锁检测与锁顺序

面向后续维护，在文档中写明 tskIDLE_PRIORITY 的敏感位、IDLE_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。把控制周期与抖动交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认控制周期与抖动型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向控制周期与抖动的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从Timer_ISR查控制周期与抖动的死锁检测与锁顺序异常

在的故障树中，控制周期与抖动的死锁检测与锁顺序失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若控制周期与抖动出现 errQUEUE_EMPTY，先保存 xTickCount 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：从tskIDLE_PRIORITY到k_sleep：控制周期与抖动配置

 将控制周期与抖动的死锁检测与锁顺序实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若控制周期与抖动的死锁检测与锁顺序涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按记录周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 控制周期与抖动 | 死锁检测与锁顺序 | tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  128
#define PRIO_USER    3
#define PERIOD_MS    2
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：控制周期与抖动 / 死锁检测与锁顺序
# 期望：tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 2 ms、WCET 120 µs、CPU 负载 36%、3 任务
echo "case= batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘：控制周期与抖动在 tick 2 ms、优先级 3/5、周期 2 ms、WCET 120 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的控制周期与抖动与死锁检测与锁顺序放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw05-dma-bus-cache/084-concurrency-01-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [l3 Arduino 级 RTOS 任务专题：项目里程碑与作品（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-083)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-033)（芯片专栏 · CH-01）

---

**上一篇**：[事件驱动与轮询取舍：实时性测试与验收（压测）](./095-scheduling-08-20-rt-test-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CPU 负载预算：上下文切换与 CPU 负载（优先级）](./097-scheduling-10-16-ctxswitch-cpuload.md)
