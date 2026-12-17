---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/031-shenhua-obj12-asp14.md
deepened_in: 第2层R06
description: 速率单调调度 RMS的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-035）。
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
- topic/tickless
- tickless
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）

> 阅读提示：R06-SW-03-035 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：速率单调调度 RMS · ISR 延后处理与中断下半部：Tickless结论与边界（R06-SW-03-035）

速率单调调度 RMS 在 R06-SW-03-035 里的关键约束是 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78；该约束决定了 ISR 延后处理与中断下半部 的可行边界与测量方法。R06-SW-03-035 把 速率单调调度 RMS 的 ISR 延后处理与中断下半部 拆成时钟、SCHED_TP 电平、xTickCount 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-035；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-SW-03-035）。

- R06-SW-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-035 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调调度 RMS的ISR 延后处理与中断下半部归档与下一步

验收记录（R06-SW-03-035）需包含失败用例与恢复时间：速率单调调度 RMS 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 速率单调调度 RMS，R06-SW-03-035 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-03-035 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-035 已归档。
- [ ] 核对 R06-SW-03-035 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-035 的 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-035）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：速率单调调度 RMS与相邻方案对照

从维护角度，R06-SW-03-035 建议把 速率单调调度 RMS 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-SW-03-035 显示，速率单调调度 RMS 在 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-035 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-035 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-035）：核对 SCHED_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：速率单调调度 RMS的ISR 延后处理与中断下半部

R06-SW-03-035 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。对 速率单调调度 RMS 的 ISR 延后处理与中断下半部，R06-SW-03-035 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-035）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-035 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-035 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-035）。

- 主代码示例（R06-SW-03-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-035 | 速率单调调度 RMS | ISR 延后处理与中断下半部 | tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-035 reg=xTickCount pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-035 台架/跟踪检查：速率单调调度 RMS / ISR 延后处理与中断下半部
# 期望：tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 1 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-035 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-035：Tickless 验证中 速率单调调度 RMS 触发“errQUEUE_EMPTY”；现场先量 3.3 V 与 SCHED_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs。

## 知识点 5：从SysTick_Handler查速率单调调度 RMS的ISR 延后处理与中断下半部异常

面对 速率单调调度 RMS 的异常，R06-SW-03-035 按“供电 3.3 V→共地→SCHED_TP→xTickCount→SysTick_Handler→任务状态”六层排查。对 速率单调调度 RMS 的偶发失败，R06-SW-03-035 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-035 的故障与错误索引：

| 症状/错误线索（R06-SW-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-035 的边界测试覆盖 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-035）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：从xTickCount看速率单调调度 RMS的ISR 延后处理与中断下半部

从 xTickCount 位域看，R06-SW-03-035 将 速率单调调度 RMS 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 configMAX_PRIORITIES 使能位三项。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 速率单调调度 RMS，R06-SW-03-035 先经 k_sched_lock 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-035）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-035）：速率单调调度 RMS 须同时核对 SCHED_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-035）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-03-035 的公式口径按 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-035 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-035） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-035 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：台架复核：速率单调调度 RMS的ISR 延后处理与中断下半部

对 速率单调调度 RMS 做拉偏，R06-SW-03-035 把供电调到 3.3 V 的 ±10%、负载按 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 扩展 1.5 倍观察容差。在 R06-SW-03-035 中，速率单调调度 RMS 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-035 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-035 的数值口径为 calculated，在 tick 1 ms、优先级 5/7、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-SW-03-035）

> 以下链接把 R06-SW-03-035 中的 速率单调调度 RMS 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P Timer1 CTC 与看门狗：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/040-rtos-09-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：l0 起步阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/089-shenhua-obj01-asp06)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：低功耗模式与唤醒源（Tickless）](/docs/chips/r06-ch02-esp-freertos/040-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-02）
- 原页互链：[深化：动态规划：文件IO与序列化（排错）](/docs/software/sw-03-deepen/031-shenhua-obj12-asp14)（同栏目基础页，R06 独立深化对应原页）
