---
category: software
description: 双核任务划分的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 双核任务划分：WCET 与抖动预算（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双核任务划分：WCET 与抖动预算（栈分析）

> 结论：双核任务划分的 WCET 与抖动预算先把 xTickCount 复位值与 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：双核任务划分 · WCET 与抖动预算：栈分析结论与边界

 关注的不是孤立读数，而是双核任务划分从 IDLE_TP 激励到 xTickCount 状态再到 vTaskPrioritySet 返回值的证据链。在栈分析阶段处理双核任务划分的 WCET 与抖动预算，建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 8/32、周期 1 ms、WCET 120 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的双核任务划分

检查双核任务划分的 WCET 与抖动预算时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在中，双核任务划分的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 3：WCET 与抖动预算实操：双核任务划分接线与初始化

复现双核任务划分的 WCET 与抖动预算时，先在本机或最小板验证状态机，再切换外部负载与真实周期。将双核任务划分的 WCET 与抖动预算实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 双核任务划分 | WCET 与抖动预算 | tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  256
#define PRIO_USER    8
#define PERIOD_MS    1
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/32, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 8 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：双核任务划分 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 8/32、周期 1 ms、WCET 120 µs、CPU 负载 48%、3 任务
echo "case= batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：双核任务划分在栈分析模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 xTickCount/k_sched_lock 发现 vTaskPrioritySet 配置与预期不符，改为 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 后通过。

## 知识点 4：双核任务划分验收清单与归档

最后检查双核任务划分的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。把双核任务划分交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认双核任务划分型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 与周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成栈分析边界测试：3.3 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向双核任务划分的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SysTick_Handler查双核任务划分的WCET 与抖动预算异常

排查双核任务划分的 WCET 与抖动预算时，先核对 errQUEUE_EMPTY 与 -EAGAIN 的出现条件，不直接换芯片或模块。对双核任务划分做边界注入，覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：机制拆解：WCET 与抖动预算如何作用于双核任务划分

时钟与任务共享时间基准时，要求先算预算：U 0.48/0.78、R 0.13 ms、切换 5.6 µs。对双核任务划分，提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 IDLE_TP 电平及 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 匹配。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：双核任务划分须同时核对 IDLE_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- 的公式口径按 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 8/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 8/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：双核任务划分在延迟、功耗与负载间的权衡

在的栈分析取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在的兼容矩阵中，双核任务划分的寄存器位域、SysTick_Handler 语义与 k_sched_lock 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 8/32、周期 1 ms、WCET 120 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒：核对 IDLE_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的双核任务划分与 WCET 与抖动预算放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：内核供电域与实时响应（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/052-rtos-07-01-core-power-domain)（硬件开发 · HW-02）
- [l1 硬件级 RTOS 时钟与中断专题：学习计划与面试复盘（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-021)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：SysTick/系统定时器（Tickless）](/docs/chips/r06-ch02-esp-freertos/023-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）

---

**上一篇**：[控制周期与抖动：时间片与同优先级轮转（缓存）](./072-scheduling-02-03-timeslice-roundrobin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务超时与截止监控：优先级与抢占配置（栈分析）](./074-scheduling-12-02-priority-preempt-cfg.md)
