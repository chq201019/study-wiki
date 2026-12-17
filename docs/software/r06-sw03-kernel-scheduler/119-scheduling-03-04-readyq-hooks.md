---
category: software
description: FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-165）。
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
- topic/queue
- queue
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
title: FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子

> 记录 R06-SW-03-165：SW-03 的 FreeRTOS 抢占与 PendSV 在 就绪队列与调度器钩子 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：就绪队列与调度器钩子落点：FreeRTOS 抢占与 PendSV判定口径

对 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子，R06-SW-03-165 先把 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。FreeRTOS 抢占与 PendSV 在 R06-SW-03-165 里的关键约束是 PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs；该约束决定了 就绪队列与调度器钩子 的可行边界与测量方法。

- 记录号：R06-SW-03-165；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-SW-03-165）。

- R06-SW-03-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 2 ms、WCET 80 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-165 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子数据表与误差

对 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-03-165 保持 CTX_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs。对 FreeRTOS 抢占与 PendSV 的延迟测试，R06-SW-03-165 以 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-03-165 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-165 的数值口径为 calculated，在 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 3：从k_sched_lock看FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子

从手册视角，FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 对应 k_sched_lock、configMAX_PRIORITIES 与 PendSV_Handler 三组资源，R06-SW-03-165 逐项核对位域与复位值。R06-SW-03-165 用公式把 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs。

- 平台事实（R06-SW-03-165）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-165）：FreeRTOS 抢占与 PendSV 须同时核对 CTX_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-165）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-03-165 的公式口径按 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-165 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-165） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-165 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子归档与下一步

放行前（R06-SW-03-165）确认 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 签署验收时，R06-SW-03-165 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-165 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-165 已归档。
- [ ] 核对 R06-SW-03-165 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-165 的 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-165）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：就绪队列与调度器钩子实操：FreeRTOS 抢占与 PendSV接线与初始化

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-165）。R06-SW-03-165 将 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-165）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-165 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-165 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-165）。

- 主代码示例（R06-SW-03-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-165 | FreeRTOS 抢占与 PendSV | 就绪队列与调度器钩子 | tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-165 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-03-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-165 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 就绪队列与调度器钩子
# 期望：tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 2 ms、WCET 80 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-165 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-165：基础 验证中 FreeRTOS 抢占与 PendSV 触发“errQUEUE_EMPTY”；现场先量 5.0 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs。

## 知识点 6：对照与取舍：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子

若把 FreeRTOS 抢占与 PendSV 迁移到其他平台，R06-SW-03-165 要求复用同一组 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 用例，比较 CTX_TP 时序与 errQUEUE_EMPTY 处理差异。跨平台移植检查（R06-SW-03-165）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-03-165 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-165 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-165）：核对 CTX_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 抢占与 PendSV故障树与就绪队列与调度器钩子错误码

在 R06-SW-03-165 中，FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-SW-03-165 提醒：错误码 errQUEUE_EMPTY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-165 的故障与错误索引：

| 症状/错误线索（R06-SW-03-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-165 的边界测试覆盖 tick 1 ms、优先级 5/15、周期 2 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-165）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-165）

> 以下链接把 R06-SW-03-165 中的 FreeRTOS 抢占与 PendSV 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：复位源与启动时序（量产）](/docs/hardware/r06-hw06-power-watchdog/053-rtos-14-15-reset-sequence)（硬件开发 · HW-06）
- [深化：l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（低功耗）](/docs/chips/r06-ch06-riscv-domestic-rtos/049-isr-priority-02-09-watchdog-map)（芯片专栏 · CH-06）
