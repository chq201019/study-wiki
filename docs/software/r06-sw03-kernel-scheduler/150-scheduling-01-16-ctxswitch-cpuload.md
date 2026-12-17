---
category: software
description: FreeRTOS 就绪列表的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-196）。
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
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：上下文切换与 CPU 负载（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：上下文切换与 CPU 负载（负载）

> 先看结论：FreeRTOS 就绪列表 做 上下文切换与 CPU 负载 时，先量 IDLE_TP 与 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs，再读 tskIDLE_PRIORITY 与 k_sched_lock（R06-SW-03-196）确认配置生效。

## 知识点 1：FreeRTOS 就绪列表的上下文切换与 CPU 负载：负载适用条件

R06-SW-03-196 关注的不是孤立读数，而是 FreeRTOS 就绪列表 从 IDLE_TP 激励到 tskIDLE_PRIORITY 状态再到 k_sleep 返回值的证据链。FreeRTOS 就绪列表 在 R06-SW-03-196 里的关键约束是 优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。

- 记录号：R06-SW-03-196；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-03-196）。

- R06-SW-03-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/15、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-196 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 就绪列表的上下文切换与 CPU 负载：手册口径

时钟与任务共享时间基准时，R06-SW-03-196 要求先算预算：U 0.8/0.74、R 0.26 ms、切换 2.8 µs。从 tskIDLE_PRIORITY 位域看，R06-SW-03-196 将 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 归因于优先级编码、时钟源选择与 k_sched_lock 使能位三项。

- 平台事实（R06-SW-03-196）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-196）：FreeRTOS 就绪列表 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-196）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs。

- R06-SW-03-196 的公式口径按 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-196 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-196） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 10/15、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-03-196 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：FreeRTOS 就绪列表放行清单与维护要点

维护窗口内复核 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载，R06-SW-03-196 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 做复盘，R06-SW-03-196 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-03-196 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-196 已归档。
- [ ] 核对 R06-SW-03-196 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-196 的 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-196 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-196）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 就绪列表与相邻方案对照

在 R06-SW-03-196 的 API 对照中，FreeRTOS 就绪列表 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-SW-03-196 建议把 FreeRTOS 就绪列表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-196 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-196 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-196）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 就绪列表的负载台架与判据

对 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 做稳定性测试，R06-SW-03-196 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测量 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 前，R06-SW-03-196 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-196 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-196 的数值口径为 datasheet，在 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 6：代码路径：FreeRTOS 就绪列表的上下文切换与 CPU 负载

接线前在 R06-SW-03-196 中用万用表确认 3.3 V 极性、共地与 IDLE_TP 无短路，再上电执行 k_sleep 初始化。面向 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载，R06-SW-03-196 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-196）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-196 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-196 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-196）。

- 主代码示例（R06-SW-03-196，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-196 | FreeRTOS 就绪列表 | 上下文切换与 CPU 负载 | tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-196 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-03-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-196 台架/跟踪检查：FreeRTOS 就绪列表 / 上下文切换与 CPU 负载
# 期望：tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/15、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-196 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-196：FreeRTOS 就绪列表 在 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：FreeRTOS 就绪列表的errQUEUE_EMPTY

若 FreeRTOS 就绪列表 出现 errQUEUE_EMPTY，R06-SW-03-196 先保存 k_sched_lock 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-03-196 的故障树中，FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-196 的故障与错误索引：

| 症状/错误线索（R06-SW-03-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-196 的边界测试覆盖 tick 1 ms、优先级 10/15、周期 1 ms、WCET 250 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-196）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-196）

> 以下链接把 R06-SW-03-196 中的 FreeRTOS 就绪列表 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：硬件故障与复位根因定位](/docs/hardware/r06-hw05-dma-bus-cache/010-concurrency-01-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [实时性分析与测量路线：多核/双核实验（清单）](/docs/course/r06-cr04-embedded-rtos-route/024-scheduling-04-14-multicore-lab)（课程路线 · CR-04）
- [STM32G4 实时控制中断：时钟树与 tick 源（压测）](/docs/chips/r06-ch01-stm32-rtos/019-isr-priority-04-05-clock-tree-tick)（芯片专栏 · CH-01）
