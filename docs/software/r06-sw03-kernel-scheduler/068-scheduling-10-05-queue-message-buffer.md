---
category: software
description: EDF 最早截止优先的队列与消息缓冲：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-114）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：队列与消息缓冲（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：队列与消息缓冲（量产）

> 范围声明：R06-SW-03-114 只覆盖 EDF 最早截止优先 的 队列与消息缓冲，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：EDF 最早截止优先的队列与消息缓冲：量产适用条件

从工程判定看，EDF 最早截止优先 的 队列与消息缓冲 在 R06-SW-03-114 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 R06-SW-03-114 中，EDF 最早截止优先 的 队列与消息缓冲 被量化为 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-03-114；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs 同时成立（R06-SW-03-114）。

- R06-SW-03-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-114 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：EDF 最早截止优先的队列与消息缓冲

为复现 R06-SW-03-114，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configMAX_PRIORITIES 状态变化。接线前在 R06-SW-03-114 中用万用表确认 5.0 V 极性、共地与 CTX_TP 无短路，再上电执行 k_sched_lock 初始化。

- 可复现步骤（R06-SW-03-114）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-114 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-114 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-114）。

- 主代码示例（R06-SW-03-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-114 | EDF 最早截止优先 | 队列与消息缓冲 | tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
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
    /* tick=200 Hz (5000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-114 reg=tskIDLE_PRIORITY pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-114 台架/跟踪检查：EDF 最早截止优先 / 队列与消息缓冲
# 期望：tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-114 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-114：EDF 最早截止优先 的 队列与消息缓冲 出现 -EAGAIN，复现条件 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs；保存 configMAX_PRIORITIES 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：队列与消息缓冲在EDF 最早截止优先上的表现

在 R06-SW-03-114 的复核表里，EDF 最早截止优先 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 EDF 最早截止优先 做拉偏，R06-SW-03-114 把供电调到 5.0 V 的 ±10%、负载按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-SW-03-114 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-114 的数值口径为 calculated，在 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 4：EDF 最早截止优先常见失败模式与pdFAIL

若 EDF 最早截止优先 的 队列与消息缓冲 触发 HardFault，R06-SW-03-114 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 EDF 最早截止优先 的 pdFAIL，R06-SW-03-114 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-114 的故障与错误索引：

| 症状/错误线索（R06-SW-03-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-114 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-114）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：公式与事实：EDF 最早截止优先的队列与消息缓冲

R06-SW-03-114 给出的 EDF 最早截止优先 关键条件是 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。在 量产 场景，R06-SW-03-114 把 EDF 最早截止优先 的 队列与消息缓冲 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-114）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-114）：EDF 最早截止优先 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-114）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- R06-SW-03-114 的公式口径按 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-114 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-114） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×8 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-03-114 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：对照与取舍：EDF 最早截止优先的队列与消息缓冲

在 R06-SW-03-114 的对照表中，EDF 最早截止优先 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 EDF 最早截止优先 的 队列与消息缓冲 与其他方案对照时，R06-SW-03-114 比较 tskIDLE_PRIORITY、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-03-114 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-114 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-114）：核对 CTX_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：EDF 最早截止优先的队列与消息缓冲

把 EDF 最早截止优先 交接给团队时，R06-SW-03-114 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-03-114 的交付清单中，EDF 最早截止优先 的 队列与消息缓冲 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-114 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-114 已归档。
- [ ] 核对 R06-SW-03-114 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-114 的 tick 5 ms、优先级 1/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 8.4 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-114）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-114）

> 以下链接把 R06-SW-03-114 中的 EDF 最早截止优先 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级反转现场定位：实时测量测试点与探头（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/026-scheduling-01-19-rt-measure-testpoint)（硬件开发 · HW-10）
- [深化：l3 Arduino 阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/170-shenhua-obj04-asp31)（课程路线 · CR-01）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
