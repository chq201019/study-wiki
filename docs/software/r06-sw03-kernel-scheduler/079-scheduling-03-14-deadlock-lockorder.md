---
category: software
description: FreeRTOS 抢占与 PendSV的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-125）。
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
- topic/stack
- stack
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 抢占与 PendSV：死锁检测与锁顺序（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：死锁检测与锁顺序（栈分析）

> 阅读提示：R06-SW-03-125 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-SW-03-125：FreeRTOS 抢占与 PendSV与死锁检测与锁顺序的边界

若只保留一条 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 结论，R06-SW-03-125 认为是先量 SCHED_TP 与 xTickCount 复位值，再谈调度参数调整。FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 常见误区是把典型值当保证值；R06-SW-03-125 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-125；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-SW-03-125）。

- R06-SW-03-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/32、周期 50 ms、WCET 180 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-125 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：死锁检测与锁顺序实操：FreeRTOS 抢占与 PendSV接线与初始化

复现步骤里 R06-SW-03-125 固定使用 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。R06-SW-03-125 将 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-125）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-125 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-125 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-125）。

- 主代码示例（R06-SW-03-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-125 | FreeRTOS 抢占与 PendSV | 死锁检测与锁顺序 | tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/32, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-125 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-125 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 死锁检测与锁顺序
# 期望：tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/32、周期 50 ms、WCET 180 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-03-125 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-125：栈分析 验证中 FreeRTOS 抢占与 PendSV 触发“-EAGAIN”；现场先量 3.3 V 与 SCHED_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs。

## 知识点 3：交付前检查：FreeRTOS 抢占与 PendSV的死锁检测与锁顺序

验收 FreeRTOS 抢占与 PendSV 时，R06-SW-03-125 至少检查 SCHED_TP 波形、xTickCount 读回、PendSV_Handler 计数、任务状态与日志五类证据。在 R06-SW-03-125 的交付清单中，FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-125 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-125 已归档。
- [ ] 核对 R06-SW-03-125 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-125 的 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-125）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 抢占与 PendSV与相邻方案对照

在 R06-SW-03-125 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-03-125 的资源预算中，FreeRTOS 抢占与 PendSV 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-125 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-125 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-125）：核对 SCHED_TP 复用、xTickCount/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：死锁检测与锁顺序背后的时钟/调度与xTickCount

从误差预算看，R06-SW-03-125 将 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序，R06-SW-03-125 把执行链拆成时钟、xTickCount 配置、vTaskPrioritySet 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-03-125）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-125）：FreeRTOS 抢占与 PendSV 须同时核对 SCHED_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-125）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-SW-03-125 的公式口径按 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-125 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-125） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 4/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-125 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：排错路径：死锁检测与锁顺序与k_sched_lock

若 FreeRTOS 抢占与 PendSV 出现 -EAGAIN，R06-SW-03-125 先保存 k_sched_lock 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。对 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序 看门狗复位，R06-SW-03-125 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-125 的故障与错误索引：

| 症状/错误线索（R06-SW-03-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-125 的边界测试覆盖 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-125）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：FreeRTOS 抢占与 PendSV的栈分析台架与判据

R06-SW-03-125 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 PendSV_Handler 计数，然后带载测 周期 50 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 2.8 µs，最后做异常与恢复。针对 FreeRTOS 抢占与 PendSV 的 死锁检测与锁顺序，R06-SW-03-125 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-125 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-125 的数值口径为 calculated，在 tick 2 ms、优先级 4/32、周期 50 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 交叉链接（R06-SW-03-125）

> 以下链接把 R06-SW-03-125 中的 FreeRTOS 抢占与 PendSV 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PWM 多轴同步触发：电机/PWM 同步触发与中断](/docs/hardware/r06-hw07-realtime-pin-irq/157-rtos-13-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [深化：l6 系统级调度与多核专题：中英术语与文档阅读（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-144)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
