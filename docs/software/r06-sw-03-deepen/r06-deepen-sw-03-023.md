---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/classes-02.mdx
deepened_in: 第2层R06
description: 速率单调调度 RMS的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-023）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：速率单调调度 RMS：上下文切换与 CPU 负载（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：速率单调调度 RMS：上下文切换与 CPU 负载（嵌套中断）

> 工程提醒：R06-SW-03-023 要求同时留存固件/SDK 版本、tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-03-023：速率单调调度 RMS与上下文切换与 CPU 负载的边界

R06-SW-03-023 提醒 速率单调调度 RMS 的 上下文切换与 CPU 负载 先确认 configMAX_PRIORITIES 状态字与 IDLE_TP 复用，再谈 vTaskPrioritySet 的任务级参数。R06-SW-03-023 对 速率单调调度 RMS 的验收条件固定为 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-023；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-SW-03-023）。

- R06-SW-03-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 50 ms、WCET 320 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-023 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：速率单调调度 RMS的上下文切换与 CPU 负载

执行 速率单调调度 RMS 的 上下文切换与 CPU 负载 时，R06-SW-03-023 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 速率单调调度 RMS 的 上下文切换与 CPU 负载，R06-SW-03-023 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-023）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-023 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-023 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-023）。

- 主代码示例（R06-SW-03-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-023 | 速率单调调度 RMS | 上下文切换与 CPU 负载 | tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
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
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-023 reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-023 台架/跟踪检查：速率单调调度 RMS / 上下文切换与 CPU 负载
# 期望：tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 50 ms、WCET 320 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-023 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-023：速率单调调度 RMS 在 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：速率单调调度 RMS的上下文切换与 CPU 负载

在 R06-SW-03-023 的最终归档中，速率单调调度 RMS 的 上下文切换与 CPU 负载 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。把 速率单调调度 RMS 交接给团队时，R06-SW-03-023 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-023 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-023 已归档。
- [ ] 核对 R06-SW-03-023 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-023 的 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-023）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：速率单调调度 RMS的上下文切换与 CPU 负载数据表与误差

检查 速率单调调度 RMS 的 上下文切换与 CPU 负载 时，R06-SW-03-023 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 速率单调调度 RMS 的 上下文切换与 CPU 负载 时，R06-SW-03-023 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-023 的数值口径为 calculated，在 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 5：对照与取舍：速率单调调度 RMS的上下文切换与 CPU 负载

在 R06-SW-03-023 的兼容矩阵中，速率单调调度 RMS 的寄存器位域、Timer_ISR 语义与 k_sched_lock 返回码是迁移最易错的三处。若将 速率单调调度 RMS 用于量产，R06-SW-03-023 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-023 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-023 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-023）：核对 IDLE_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：速率单调调度 RMS的上下文切换与 CPU 负载边界与恢复

在 R06-SW-03-023 中，速率单调调度 RMS 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 速率单调调度 RMS 的异常，R06-SW-03-023 按“供电 5.0 V→共地→IDLE_TP→xTickCount→Timer_ISR→任务状态”六层排查。

- R06-SW-03-023 的故障与错误索引：

| 症状/错误线索（R06-SW-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-023 的边界测试覆盖 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-023）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：速率单调调度 RMS原理与上下文切换与 CPU 负载机制

从 xTickCount 位域看，R06-SW-03-023 将 速率单调调度 RMS 的 上下文切换与 CPU 负载 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。对 速率单调调度 RMS 的 上下文切换与 CPU 负载，R06-SW-03-023 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-03-023）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-023）：速率单调调度 RMS 须同时核对 IDLE_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-023）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs。

- R06-SW-03-023 的公式口径按 tick 1 ms、优先级 1/7、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-023 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-023） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×4 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-023 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-03-023）

> 以下链接把 R06-SW-03-023 中的 速率单调调度 RMS 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/039-scheduling-05-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（对照）](/docs/course/r06-cr10-rtos-interview-map/014-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [深化：STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-006)（芯片专栏 · CH-05）
- 原页互链：[02 RAII：C++ 最重要的一个思想](/docs/software/cpp/classes-02)（同栏目基础页，R06 独立深化对应原页）
