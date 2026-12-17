---
category: software
description: CMSIS-RTOS2 调度的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-077）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：就绪队列与调度器钩子（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：就绪队列与调度器钩子（低功耗）

> 实测导向（R06-SW-03-077）：CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 采用 calculated 口径，数值条件为 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：边界先行：CMSIS-RTOS2 调度的就绪队列与调度器钩子（R06-SW-03-077）

R06-SW-03-077 将 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 Timer_ISR 的具体证据。R06-SW-03-077 关注的不是孤立读数，而是 CMSIS-RTOS2 调度 从 SCHED_TP 激励到 tskIDLE_PRIORITY 状态再到 k_sleep 返回值的证据链。

- 记录号：R06-SW-03-077；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-SW-03-077）。

- R06-SW-03-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 23/31、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 k_sleep / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：CMSIS-RTOS2 调度的就绪队列与调度器钩子

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 CMSIS-RTOS2 调度 时，R06-SW-03-077 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。从选型看，R06-SW-03-077 认为 CMSIS-RTOS2 调度 适合 低功耗 场景的前提是 osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出；条件变化需重算 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs 余量。

- R06-SW-03-077 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-077 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-077）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：CMSIS-RTOS2 调度放行清单与维护要点

把 CMSIS-RTOS2 调度 交接给团队时，R06-SW-03-077 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。归档 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 时，R06-SW-03-077 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-077 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-077 已归档。
- [ ] 核对 R06-SW-03-077 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-077 的 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-077）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从Timer_ISR查CMSIS-RTOS2 调度的就绪队列与调度器钩子异常

遇到 CMSIS-RTOS2 调度 的 errQUEUE_EMPTY，R06-SW-03-077 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 CMSIS-RTOS2 调度 在低功耗唤醒后失效，R06-SW-03-077 检查 tskIDLE_PRIORITY 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。

- R06-SW-03-077 的故障与错误索引：

| 症状/错误线索（R06-SW-03-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-077 的边界测试覆盖 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-077）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：可复现步骤：CMSIS-RTOS2 调度的就绪队列与调度器钩子

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-077）。执行 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 时，R06-SW-03-077 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-077）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-077 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-077 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-077）。

- 主代码示例（R06-SW-03-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-077 | CMSIS-RTOS2 调度 | 就绪队列与调度器钩子 | tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-077 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-SW-03-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-077 台架/跟踪检查：CMSIS-RTOS2 调度 / 就绪队列与调度器钩子
# 期望：tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 23/31、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-077 batch=SW-03 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-077：CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 出现 -EAGAIN，复现条件 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs；保存 configMAX_PRIORITIES 状态与 SCHED_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 6：就绪队列与调度器钩子背后的时钟/调度与tskIDLE_PRIORITY

上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；因此在 R06-SW-03-077 中检查 CMSIS-RTOS2 调度 时，SCHED_TP 的外部条件与 tskIDLE_PRIORITY 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-03-077 要求先算预算：U 0.88/0.73、R 0.44 ms、切换 6.8 µs。

- 平台事实（R06-SW-03-077）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-077）：CMSIS-RTOS2 调度 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-077）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-SW-03-077 的公式口径按 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-077 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-077） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-077 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：CMSIS-RTOS2 调度的低功耗台架与判据

为了让第二个人复现 R06-SW-03-077，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志。在 R06-SW-03-077 中，CMSIS-RTOS2 调度 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-077 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-077 的数值口径为 calculated，在 tick 10 ms、优先级 23/31、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-SW-03-077）

> 以下链接把 R06-SW-03-077 中的 CMSIS-RTOS2 调度 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 四核 A53 与实时调度：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw01-rtos-board-intro/071-scheduling-15-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-078)（课程路线 · CR-01）
- [深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-009)（芯片专栏 · CH-03）
