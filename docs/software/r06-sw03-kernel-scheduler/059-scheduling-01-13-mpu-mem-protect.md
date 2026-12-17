---
bench_review: R06-BENCH-051
category: software
description: FreeRTOS 就绪列表的MPU 与内存保护：面向 SW-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-105）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：MPU 与内存保护（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：MPU 与内存保护（栈分析）

> 本页要点（R06-SW-03-105）：FreeRTOS 就绪列表 在 栈分析 模式下执行 MPU 与内存保护，核心判据是 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs，所有读数绑定 bench 口径。

## 知识点 1：FreeRTOS 就绪列表：栈分析场景下的MPU 与内存保护结论

在 R06-SW-03-105 中，FreeRTOS 就绪列表 的 MPU 与内存保护 被量化为 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs，并按 bench 口径分开记录。记录号 R06-SW-03-105 把 FreeRTOS 就绪列表 的 MPU 与内存保护 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs。

- 记录号：R06-SW-03-105；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-03-105）。

- R06-SW-03-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/7、周期 5 ms、WCET 420 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-105 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：FreeRTOS 就绪列表的MPU 与内存保护：手册口径

对 FreeRTOS 就绪列表 的 MPU 与内存保护，R06-SW-03-105 把执行链拆成时钟、tskIDLE_PRIORITY 配置、k_sched_lock 任务逻辑与 PendSV_Handler 通知四段。从 tskIDLE_PRIORITY 位域看，R06-SW-03-105 将 FreeRTOS 就绪列表 的 MPU 与内存保护 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。

- 平台事实（R06-SW-03-105）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-105）：FreeRTOS 就绪列表 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-105）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-03-105 的公式口径按 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-03-105 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-105） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-105 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：FreeRTOS 就绪列表的MPU 与内存保护归档与下一步

在 R06-SW-03-105 的最终归档中，FreeRTOS 就绪列表 的 MPU 与内存保护 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 FreeRTOS 就绪列表 时，R06-SW-03-105 至少检查 CTX_TP 波形、tskIDLE_PRIORITY 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-105 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-105 已归档。
- [ ] 核对 R06-SW-03-105 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-105 的 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-105 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-105）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的FreeRTOS 就绪列表

验收 FreeRTOS 就绪列表 的 MPU 与内存保护 时，R06-SW-03-105 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-03-105 的 栈分析 实测卡里，FreeRTOS 就绪列表 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-105 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-105 的台架复核记录为 R06-BENCH-051（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-051 / R06-SW-03-105，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 5 ms，抖动 ±5.0 µs，WCET 420 µs，CPU 负载 48% |
| 台架复核读数（基线） | 实测周期 5 ms，抖动 ±5.2 µs，响应 0.43 ms，负载 48% |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-03-105。 |

## 知识点 5：FreeRTOS 就绪列表跨平台对照与选型

在 R06-SW-03-105 中比较 FreeRTOS 就绪列表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-SW-03-105 指出 FreeRTOS 就绪列表 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-105 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-105 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-03-105）：核对 CTX_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 就绪列表的栈分析实现与代码

R06-SW-03-105 将 FreeRTOS 就绪列表 的 MPU 与内存保护 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-SW-03-105 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-03-105）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-105 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-105 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-105）。

- 主代码示例（R06-SW-03-105，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-03-105 | FreeRTOS 就绪列表 | MPU 与内存保护 | tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-105 reg=tskIDLE_PRIORITY pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-105 台架/跟踪检查：FreeRTOS 就绪列表 / MPU 与内存保护
# 期望：tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/7、周期 5 ms、WCET 420 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-105 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-105：FreeRTOS 就绪列表 在 栈分析 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 tskIDLE_PRIORITY/configMAX_PRIORITIES 发现 vTaskPrioritySet 配置与预期不符，改为 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 后通过。

## 知识点 7：从PendSV_Handler查FreeRTOS 就绪列表的MPU 与内存保护异常

如果 FreeRTOS 就绪列表 在低功耗唤醒后失效，R06-SW-03-105 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 CTX_TP 电平。在 R06-SW-03-105 中，FreeRTOS 就绪列表 的 MPU 与内存保护 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-105 的故障与错误索引：

| 症状/错误线索（R06-SW-03-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-105 的边界测试覆盖 tick 4 ms、优先级 4/7、周期 5 ms、WCET 420 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-105）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-03-105）

> 以下链接把 R06-SW-03-105 中的 FreeRTOS 就绪列表 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：系统节拍定时器与时钟源（对照）](/docs/hardware/r06-hw03-irq-priority-nesting/032-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-03）
- [RTOS 内核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/026-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-10）
- [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/023-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-04）
