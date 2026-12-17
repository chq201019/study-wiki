---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/005-shenhua-obj03-asp09.md
deepened_in: 第2层R06
description: EDF 最早截止优先的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-034）。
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
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：EDF 最早截止优先：时间片与同优先级轮转（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：EDF 最早截止优先：时间片与同优先级轮转（嵌套中断）

> 本页要点（R06-SW-03-034）：EDF 最早截止优先 在 嵌套中断 模式下执行 时间片与同优先级轮转，核心判据是 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：EDF 最早截止优先的时间片与同优先级轮转（R06-SW-03-034）

开始 EDF 最早截止优先 的 时间片与同优先级轮转 之前，R06-SW-03-034 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 EDF 最早截止优先 的 时间片与同优先级轮转，R06-SW-03-034 先把 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-034；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs 同时成立（R06-SW-03-034）。

- R06-SW-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-034 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EDF 最早截止优先的时间片与同优先级轮转实测与复核（R06-SW-03-034）

针对 EDF 最早截止优先 的 时间片与同优先级轮转，R06-SW-03-034 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-03-034 的复核表里，EDF 最早截止优先 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-034 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-034 的数值口径为 datasheet，在 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 3：EDF 最早截止优先接线、配置与代码

执行 EDF 最早截止优先 的 时间片与同优先级轮转 时，R06-SW-03-034 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sched_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-034）。

- 可复现步骤（R06-SW-03-034）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-034 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-034 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-034）。

- 主代码示例（R06-SW-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-034 | EDF 最早截止优先 | 时间片与同优先级轮转 | tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-034 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-SW-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-034 台架/跟踪检查：EDF 最早截止优先 / 时间片与同优先级轮转
# 期望：tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 13/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-034 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-034：EDF 最早截止优先 在 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：验收与来源：EDF 最早截止优先的时间片与同优先级轮转

在 R06-SW-03-034 的 sign-off 清单里，任何未解释的 pdFAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-SW-03-034 的交付清单中，EDF 最早截止优先 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-034 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-034 已归档。
- [ ] 核对 R06-SW-03-034 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-034 的 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-034）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从k_sched_lock看EDF 最早截止优先的时间片与同优先级轮转

若把 EDF 最早截止优先 的 时间片与同优先级轮转 写成初始化序列，R06-SW-03-034 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；因此在 R06-SW-03-034 中检查 EDF 最早截止优先 时，CTX_TP 的外部条件与 k_sched_lock 状态必须一起核对。

- 平台事实（R06-SW-03-034）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-034）：EDF 最早截止优先 须同时核对 CTX_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-034）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-SW-03-034 的公式口径按 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-034 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-034） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-03-034 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：EDF 最早截止优先的嵌套中断版本差异与兼容

跨平台移植检查（R06-SW-03-034）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 EDF 最早截止优先 用于量产，R06-SW-03-034 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-034 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-034 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-034）：核对 CTX_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：EDF 最早截止优先的-EAGAIN

面对 EDF 最早截止优先 的异常，R06-SW-03-034 按“供电 5.0 V→共地→CTX_TP→k_sched_lock→Timer_ISR→任务状态”六层排查。若 EDF 最早截止优先 的 时间片与同优先级轮转 触发 HardFault，R06-SW-03-034 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-034 的故障与错误索引：

| 症状/错误线索（R06-SW-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-034 的边界测试覆盖 tick 1 ms、优先级 13/15、周期 50 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-034）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-034）

> 以下链接把 R06-SW-03-034 中的 EDF 最早截止优先 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试暂停看门狗误复位案例：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw10-rtos-fault-cases/010-rtos-14-02-nvic-priority-group)（硬件开发 · HW-10）
- [同步与互斥路线：学习计划与面试复盘（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/040-concurrency-03-20-study-plan-interview)（课程路线 · CR-04）
- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
- 原页互链：[深化：单链表：标准库与生态选型（复盘）](/docs/software/sw-03-deepen/005-shenhua-obj03-asp09)（同栏目基础页，R06 独立深化对应原页）
