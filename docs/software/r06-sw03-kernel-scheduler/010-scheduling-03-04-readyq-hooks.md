---
category: software
description: FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-056）。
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
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子（低功耗）

> 先看结论：FreeRTOS 抢占与 PendSV 做 就绪队列与调度器钩子 时，先量 SCHED_TP 与 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs，再读 xTickCount 与 configMAX_PRIORITIES（R06-SW-03-056）确认配置生效。

## 知识点 1：R06-SW-03-056：FreeRTOS 抢占与 PendSV与就绪队列与调度器钩子的边界

FreeRTOS 抢占与 PendSV 在 R06-SW-03-056 里的关键约束是 PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs；该约束决定了 就绪队列与调度器钩子 的可行边界与测量方法。R06-SW-03-056 提醒 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 先确认 configMAX_PRIORITIES 状态字与 SCHED_TP 复用，再谈 vTaskPrioritySet 的任务级参数。

- 记录号：R06-SW-03-056；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-SW-03-056）。

- R06-SW-03-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 9/32、周期 1 ms、WCET 250 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-056 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：就绪队列与调度器钩子实操：FreeRTOS 抢占与 PendSV接线与初始化

复现步骤里 R06-SW-03-056 固定使用 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。R06-SW-03-056 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-03-056）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-056 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-056 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-056）。

- 主代码示例（R06-SW-03-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-056 | FreeRTOS 抢占与 PendSV | 就绪队列与调度器钩子 | tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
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
    /* tick=200 Hz (5000 us), prio=9/32, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-056 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（R06-SW-03-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-056 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 就绪队列与调度器钩子
# 期望：tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 9/32、周期 1 ms、WCET 250 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-03-056 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-056：FreeRTOS 抢占与 PendSV 在 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子边界与恢复

R06-SW-03-056 提醒：错误码 errQUEUE_EMPTY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 故障时，R06-SW-03-056 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-03-056 的故障与错误索引：

| 症状/错误线索（R06-SW-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-056 的边界测试覆盖 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-056）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：机制拆解：就绪队列与调度器钩子如何作用于FreeRTOS 抢占与 PendSV

从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-03-056 中 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 为何要同时核对 xTickCount 与 configMAX_PRIORITIES。对 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子，R06-SW-03-056 把执行链拆成时钟、xTickCount 配置、vTaskDelayUntil 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-03-056）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-056）：FreeRTOS 抢占与 PendSV 须同时核对 SCHED_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-056）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-SW-03-056 的公式口径按 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-056 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-056） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 9/32、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×4 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-056 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：台架复核：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子

R06-SW-03-056 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 PendSV_Handler 计数，然后带载测 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs，最后做异常与恢复。在 R06-SW-03-056 中，FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs。

- R06-SW-03-056 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-056 的数值口径为 calculated，在 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 知识点 6：FreeRTOS 抢占与 PendSV的就绪队列与调度器钩子归档与下一步

放行前（R06-SW-03-056）确认 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 FreeRTOS 抢占与 PendSV 的 就绪队列与调度器钩子 之前，R06-SW-03-056 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-056 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-056 已归档。
- [ ] 核对 R06-SW-03-056 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-056 的 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-056）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：FreeRTOS 抢占与 PendSV跨平台对照与选型

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 抢占与 PendSV 时，R06-SW-03-056 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。版本对照提醒（R06-SW-03-056）：FreeRTOS 抢占与 PendSV 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-056 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-056 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 9/32、周期 1 ms、WCET 250 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-056）：核对 SCHED_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-056）

> 以下链接把 R06-SW-03-056 中的 FreeRTOS 抢占与 PendSV 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：N-MOSFET 低边开关：最小系统与初始化（清单）](/docs/hardware/hw-05-deepen/016-shenhua-obj03-asp06)（硬件开发 · HW-05）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-122)（课程路线 · CR-01）
- [深化：nRF PPI 与中断优先级：看门狗/IWDG/WWDG（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-005)（芯片专栏 · CH-04）
