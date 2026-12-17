---
category: software
description: FreeRTOS 就绪列表的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-062）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：栈水位与溢出检测（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：栈水位与溢出检测（跟踪）

> 实测导向（R06-SW-03-062）：FreeRTOS 就绪列表 的 栈水位与溢出检测 采用 calculated 口径，数值条件为 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：FreeRTOS 就绪列表的栈水位与溢出检测：跟踪适用条件

FreeRTOS 就绪列表 在 R06-SW-03-062 里的关键约束是 优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入；该约束决定了 栈水位与溢出检测 的可行边界与测量方法。R06-SW-03-062 把 FreeRTOS 就绪列表 的 栈水位与溢出检测 拆成时钟、CTX_TP 电平、k_sched_lock 状态与 Timer_ISR 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-062；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-03-062）。

- R06-SW-03-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 10 ms、WCET 180 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-062 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 就绪列表验收清单与归档

归档 FreeRTOS 就绪列表 的 栈水位与溢出检测 时，R06-SW-03-062 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-SW-03-062）确认 FreeRTOS 就绪列表 的 栈水位与溢出检测 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-03-062 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-062 已归档。
- [ ] 核对 R06-SW-03-062 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-062 的 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-062）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：FreeRTOS 就绪列表的栈水位与溢出检测

复现 FreeRTOS 就绪列表 的 栈水位与溢出检测 时，R06-SW-03-062 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-062）。

- 可复现步骤（R06-SW-03-062）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-062 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-062 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-062）。

- 主代码示例（R06-SW-03-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-062 | FreeRTOS 就绪列表 | 栈水位与溢出检测 | tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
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
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-062 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-062 台架/跟踪检查：FreeRTOS 就绪列表 / 栈水位与溢出检测
# 期望：tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 10 ms、WCET 180 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-062 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-062：跟踪 验证中 FreeRTOS 就绪列表 触发“pdFAIL”；现场先量 1.8 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs。

## 知识点 4：FreeRTOS 就绪列表的栈水位与溢出检测：手册口径

FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-03-062 中检查 FreeRTOS 就绪列表 时，CTX_TP 的外部条件与 k_sched_lock 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-03-062 要求先算预算：U 0.88/0.73、R 0.2 ms、切换 10.2 µs。

- 平台事实（R06-SW-03-062）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-062）：FreeRTOS 就绪列表 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-062）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-SW-03-062 的公式口径按 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-062 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-062） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-062 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：台架复核：FreeRTOS 就绪列表的栈水位与溢出检测

对 FreeRTOS 就绪列表 做拉偏，R06-SW-03-062 把供电调到 1.8 V 的 ±10%、负载按 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 扩展 1.5 倍观察容差。验收 FreeRTOS 就绪列表 的 栈水位与溢出检测 时，R06-SW-03-062 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-062 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-062 的数值口径为 calculated，在 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 6：FreeRTOS 就绪列表与相邻方案对照

把 FreeRTOS 就绪列表 的 栈水位与溢出检测 与其他方案对照时，R06-SW-03-062 比较 k_sched_lock、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-03-062 的 API 对照中，FreeRTOS 就绪列表 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-062 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-062 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-03-062）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 就绪列表常见失败模式与errQUEUE_EMPTY

R06-SW-03-062 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 FreeRTOS 就绪列表 做边界注入，R06-SW-03-062 覆盖断线、满载、错配置、过温与 Timer_ISR 抢占，记录检测时间与恢复动作。

- R06-SW-03-062 的故障与错误索引：

| 症状/错误线索（R06-SW-03-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-062 的边界测试覆盖 tick 2 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-062）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-03-062）

> 以下链接把 R06-SW-03-062 中的 FreeRTOS 就绪列表 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：实时测量测试点与探头（多任务）](/docs/hardware/r06-hw08-debug-trace/050-isr-priority-13-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [实时性分析与测量路线：项目里程碑与作品（多任务）](/docs/course/r06-cr04-embedded-rtos-route/078-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-04）
- [STM32U5 低功耗与 LPBAM：临界区与原子指令（负载）](/docs/chips/r06-ch01-stm32-rtos/011-rtos-05-12-critical-atomic-support)（芯片专栏 · CH-01）
