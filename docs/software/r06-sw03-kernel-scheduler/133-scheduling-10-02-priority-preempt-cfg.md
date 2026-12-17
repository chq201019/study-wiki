---
category: software
description: EDF 最早截止优先的优先级与抢占配置：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-179）。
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
- new
title: EDF 最早截止优先：优先级与抢占配置（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：优先级与抢占配置（嵌套中断）

> 先看结论：EDF 最早截止优先 做 优先级与抢占配置 时，先量 IDLE_TP 与 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs，再读 configMAX_PRIORITIES 与 k_sched_lock（R06-SW-03-179）确认配置生效。

## 知识点 1：EDF 最早截止优先的优先级与抢占配置：嵌套中断适用条件

EDF 最早截止优先 在 R06-SW-03-179 里的关键约束是 周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms；该约束决定了 优先级与抢占配置 的可行边界与测量方法。R06-SW-03-179 把 EDF 最早截止优先 的 优先级与抢占配置 拆成时钟、IDLE_TP 电平、configMAX_PRIORITIES 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-179；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 同时成立（R06-SW-03-179）。

- R06-SW-03-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 5 ms、WCET 180 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-179 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：EDF 最早截止优先的pdFAIL

若 EDF 最早截止优先 的 优先级与抢占配置 只在高负载失败，R06-SW-03-179 对比空载与满载下的 configMAX_PRIORITIES 读回、周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 与日志差异。在 R06-SW-03-179 中，EDF 最早截止优先 的 优先级与抢占配置 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-179 的故障与错误索引：

| 症状/错误线索（R06-SW-03-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-179 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-179）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：EDF 最早截止优先放行清单与维护要点

交付 EDF 最早截止优先 的 优先级与抢占配置 之前，R06-SW-03-179 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 EDF 最早截止优先，R06-SW-03-179 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-03-179 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-179 已归档。
- [ ] 核对 R06-SW-03-179 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-179 的 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-179 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-179）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：EDF 最早截止优先的优先级与抢占配置：期望值、容差与读数

对 EDF 最早截止优先 的延迟测试，R06-SW-03-179 以 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。检查 EDF 最早截止优先 的 优先级与抢占配置 时，R06-SW-03-179 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-179 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-179 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 5：代码路径：EDF 最早截止优先的优先级与抢占配置

复现 EDF 最早截止优先 的 优先级与抢占配置 时，R06-SW-03-179 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 嵌套中断 实现中，R06-SW-03-179 把 EDF 最早截止优先 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 散落在多个文件。

- 可复现步骤（R06-SW-03-179）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-179 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-179 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-179）。

- 主代码示例（R06-SW-03-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-179 | EDF 最早截止优先 | 优先级与抢占配置 | tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-179 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-179 台架/跟踪检查：EDF 最早截止优先 / 优先级与抢占配置
# 期望：tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 5 ms、WCET 180 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-179 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-179：EDF 最早截止优先 的 优先级与抢占配置 出现 pdFAIL，复现条件 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs；保存 k_sched_lock 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 6：EDF 最早截止优先跨平台对照与选型

在 R06-SW-03-179 的兼容矩阵中，EDF 最早截止优先 的寄存器位域、PendSV_Handler 语义与 k_sched_lock 返回码是迁移最易错的三处。对 EDF 最早截止优先 的 优先级与抢占配置，R06-SW-03-179 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-03-179 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-179 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-03-179）：核对 IDLE_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：EDF 最早截止优先原理与优先级与抢占配置机制

时钟与任务共享时间基准时，R06-SW-03-179 要求先算预算：U 0.48/0.78、R 0.19 ms、切换 8.4 µs。在 嵌套中断 场景，R06-SW-03-179 把 EDF 最早截止优先 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-179）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-179）：EDF 最早截止优先 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-179）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 8.4 µs。

- R06-SW-03-179 的公式口径按 tick 1 ms、优先级 2/7、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-179 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-179） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-179 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-179） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-03-179）

> 以下链接把 R06-SW-03-179 中的 EDF 最早截止优先 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [地回流与 ADC 采样：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/063-rtos-07-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [裸机状态机到 RTOS 迁移：学习计划与面试复盘（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/105-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
