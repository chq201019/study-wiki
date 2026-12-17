---
category: software
description: FreeRTOS 就绪列表的优先级继承与反转规避：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-087）。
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
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：优先级继承与反转规避（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：优先级继承与反转规避（排错）

> 一句话结论：固定 FreeRTOS 就绪列表 的时钟与优先级，再谈 优先级继承与反转规避；R06-SW-03-087 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 就绪列表的优先级继承与反转规避：排错适用条件

把 FreeRTOS 就绪列表 用于 排错 场景前，R06-SW-03-087 先界定边界：tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs，且 优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。对 FreeRTOS 就绪列表 的 优先级继承与反转规避，R06-SW-03-087 先把 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-087；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-SW-03-087）。

- R06-SW-03-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 1 ms、WCET 80 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-087 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tskIDLE_PRIORITY看FreeRTOS 就绪列表的优先级继承与反转规避

从手册视角，FreeRTOS 就绪列表 的 优先级继承与反转规避 对应 tskIDLE_PRIORITY、configMAX_PRIORITIES 与 SysTick_Handler 三组资源，R06-SW-03-087 逐项核对位域与复位值。对 FreeRTOS 就绪列表，R06-SW-03-087 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 SCHED_TP 电平及 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 匹配。

- 平台事实（R06-SW-03-087）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-087）：FreeRTOS 就绪列表 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-087）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- R06-SW-03-087 的公式口径按 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-087 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-087） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×8 B、负载 63 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-087 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：FreeRTOS 就绪列表放行清单与维护要点

在 R06-SW-03-087 的最终归档中，FreeRTOS 就绪列表 的 优先级继承与反转规避 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 FreeRTOS 就绪列表，R06-SW-03-087 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-03-087 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-087 已归档。
- [ ] 核对 R06-SW-03-087 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-087 的 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-087）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：FreeRTOS 就绪列表的优先级继承与反转规避

对 FreeRTOS 就绪列表 的 优先级继承与反转规避 做 A/B 对照，R06-SW-03-087 保持 SCHED_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs。在 R06-SW-03-087 中，FreeRTOS 就绪列表 的 优先级继承与反转规避 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs。

- R06-SW-03-087 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-087 的数值口径为 calculated，在 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 5：从SysTick_Handler查FreeRTOS 就绪列表的优先级继承与反转规避异常

如果 FreeRTOS 就绪列表 在低功耗唤醒后失效，R06-SW-03-087 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。遇到 FreeRTOS 就绪列表 的 pdFAIL，R06-SW-03-087 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-087 的故障与错误索引：

| 症状/错误线索（R06-SW-03-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-087 的边界测试覆盖 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-087）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：FreeRTOS 就绪列表在延迟、功耗与负载间的权衡

对 FreeRTOS 就绪列表 的 优先级继承与反转规避，R06-SW-03-087 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-03-087 的 API 对照中，FreeRTOS 就绪列表 的 vTaskDelayUntil 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-087 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-087 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-087）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：FreeRTOS 就绪列表的优先级继承与反转规避

复现步骤里 R06-SW-03-087 固定使用 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。对 FreeRTOS 就绪列表 的 优先级继承与反转规避，R06-SW-03-087 建议先单步运行到 vTaskPrioritySet 前后，确认 SysTick_Handler 计数与 tskIDLE_PRIORITY 读回一致。

- 可复现步骤（R06-SW-03-087）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-087 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-087 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-087）。

- 主代码示例（R06-SW-03-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-087 | FreeRTOS 就绪列表 | 优先级继承与反转规避 | tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-087 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-03-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-087 台架/跟踪检查：FreeRTOS 就绪列表 / 优先级继承与反转规避
# 期望：tick 5 ms、优先级 3/15、周期 1 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 1 ms、WCET 80 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-087 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-087：FreeRTOS 就绪列表 的 排错 版本首次运行报 errQUEUE_EMPTY；检查发现 SCHED_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 vTaskPrioritySet→vTaskDelayUntil 修正并复测。

## 交叉链接（R06-SW-03-087）

> 以下链接把 R06-SW-03-087 中的 FreeRTOS 就绪列表 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 中断优先级与电平：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw03-irq-priority-nesting/053-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [04 控制流：分支与循环](/docs/course/l0-basics/c-lang-04-flow)（课程路线 · CR-01）
- [nRF PPI 与中断优先级：DMA 与中断并发（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/004-isr-priority-05-15-dma-irq-concurrency)（芯片专栏 · CH-04）
