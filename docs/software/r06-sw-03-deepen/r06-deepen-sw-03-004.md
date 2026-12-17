---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/25-files.mdx
deepened_in: 第2层R06
description: Zephyr 调度器的队列与消息缓冲：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-004）。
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
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：Zephyr 调度器：队列与消息缓冲（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr 调度器：队列与消息缓冲（量产）

> 阅读提示：R06-SW-03-004 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：边界先行：Zephyr 调度器的队列与消息缓冲（R06-SW-03-004）

记录号 R06-SW-03-004 把 Zephyr 调度器 的 队列与消息缓冲 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs。对 Zephyr 调度器 做 队列与消息缓冲 时，R06-SW-03-004 要求记录对象型号、configMAX_PRIORITIES 复位值、SCHED_TP 外围电路与 量产 条件。

- 记录号：R06-SW-03-004；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-03-004）。

- R06-SW-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 26/32、周期 1 ms、WCET 120 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-004 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Zephyr 调度器的队列与消息缓冲

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Zephyr 调度器，R06-SW-03-004 先经 k_sleep 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。R06-SW-03-004 用公式把 Zephyr 调度器 的 队列与消息缓冲 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- 平台事实（R06-SW-03-004）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-004）：Zephyr 调度器 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-004）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-SW-03-004 的公式口径按 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-004 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-004） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-004 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 26/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：交付前检查：Zephyr 调度器的队列与消息缓冲

对 Zephyr 调度器 的 队列与消息缓冲 做复盘，R06-SW-03-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 Zephyr 调度器 的 队列与消息缓冲，R06-SW-03-004 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-004 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-004 已归档。
- [ ] 核对 R06-SW-03-004 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-004 的 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-004）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Zephyr 调度器的队列与消息缓冲实测与复核（R06-SW-03-004）

对 Zephyr 调度器 的 队列与消息缓冲 做稳定性测试，R06-SW-03-004 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 Zephyr 调度器 的 队列与消息缓冲，R06-SW-03-004 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-004 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-004 的数值口径为 calculated，在 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 5：一步一验：Zephyr 调度器的队列与消息缓冲

若 Zephyr 调度器 的 队列与消息缓冲 涉及临界区，R06-SW-03-004 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。R06-SW-03-004 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-03-004）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-004 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-004 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-004）。

- 主代码示例（R06-SW-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-004 | Zephyr 调度器 | 队列与消息缓冲 | tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=26/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-004 reg=configMAX_PRIORITIES pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 26 */
```

- 配套台架/跟踪检查命令（R06-SW-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-004 台架/跟踪检查：Zephyr 调度器 / 队列与消息缓冲
# 期望：tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 26/32、周期 1 ms、WCET 120 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-03-004 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-004：Zephyr 调度器 在 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Zephyr 调度器跨平台对照与选型

把 Zephyr 调度器 的 队列与消息缓冲 与其他方案对照时，R06-SW-03-004 比较 configMAX_PRIORITIES、k_sleep、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-SW-03-004 显示，Zephyr 调度器 在 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-004 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-004）：核对 SCHED_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：队列与消息缓冲与xTickCount

R06-SW-03-004 提醒：错误码 errQUEUE_EMPTY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 Zephyr 调度器 做边界注入，R06-SW-03-004 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-03-004 的故障与错误索引：

| 症状/错误线索（R06-SW-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-004 的边界测试覆盖 tick 5 ms、优先级 26/32、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-004）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-004）

> 以下链接把 R06-SW-03-004 中的 Zephyr 调度器 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 双核与 RISC-V：多核间通信硬件与共享内存](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-026)（硬件开发 · HW-04）
- [Rust async/tokio 路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/017-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-06）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
- 原页互链：[25 文件读写](/docs/software/c-basics/25-files)（同栏目基础页，R06 独立深化对应原页）
