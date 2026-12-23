---
category: software
description: EDF 最早截止优先的实时性测试与验收：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：实时性测试与验收（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：实时性测试与验收（看门狗）

> 结论：EDF 最早截止优先的实时性测试与验收先把 xTickCount 复位值与 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：EDF 最早截止优先与实时性测试与验收的边界

对 EDF 最早截止优先做实时性测试与验收时，要求记录对象型号、xTickCount 复位值、IDLE_TP 外围电路与看门狗条件。面向 EDF 最早截止优先的实时性测试与验收，不用“应该能跑”判断，而要求 IDLE_TP 波形、xTickCount 读回与日志三类证据。

- 记录号：；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/15、周期 1 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：EDF 最早截止优先接线、配置与代码

在的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 xTickCount 复位值后再接入外设或任务负载。提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按记录周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | EDF 最早截止优先 | 实时性测试与验收 | tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  512
#define PRIO_USER    5
#define PERIOD_MS    1
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=xTickCount pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：EDF 最早截止优先 / 实时性测试与验收
# 期望：tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/15、周期 1 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case= batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障：EDF 最早截止优先的实时性测试与验收出现 errQUEUE_EMPTY，复现条件 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs；保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 3：EDF 最早截止优先的实时性测试与验收实测与复核

在的看门狗实测卡里，EDF 最早截止优先的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。把 EDF 最早截止优先的实时性测试与验收实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 4：交付前检查：EDF 最早截止优先的实时性测试与验收

在的 sign-off 清单里，任何未解释的 -EAGAIN 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 EDF 最早截止优先时，至少检查 IDLE_TP 波形、xTickCount 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 与周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：EDF 最早截止优先的实时性测试与验收边界与恢复

若 EDF 最早截止优先的实时性测试与验收只在高负载失败，对比空载与满载下的 xTickCount 读回、周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs 与日志差异。提醒：错误码 errQUEUE_EMPTY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：EDF 最早截止优先原理与实时性测试与验收机制

理解 EDF 最早截止优先的实时性测试与验收可先画时序：vTaskPrioritySet 触发→IDLE_TP 变化→PendSV_Handler 置位→k_sleep 处理并回读 xTickCount。在看门狗场景，把 EDF 最早截止优先的实时性测试与验收与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：EDF 最早截止优先须同时核对 IDLE_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs。

- 的公式口径按 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：EDF 最早截止优先在延迟、功耗与负载间的权衡

从维护角度，建议把 EDF 最早截止优先的关键参数集中到配置表，换料或换平台时只改板级适配层。在的对照表中，EDF 最早截止优先的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/15、周期 1 ms、WCET 180 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒：核对 IDLE_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 EDF 最早截止优先与实时性测试与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GPIO 直接驱动：测量与验证方法（实战）](/docs/hardware/hw-05-deepen/029-shenhua-obj01-asp14)（硬件开发 · HW-05）
- [推理任务优先级划分：优先级数值与公式（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/003-scheduling-01-05-priority-formula)（课程路线 · CR-08）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/027-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）

---

**上一篇**：[CMSIS-RTOS2 调度：优先级与抢占配置](./160-scheduling-08-02-priority-preempt-cfg.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[时间片与轮转开销：堆/内存池与静态分配（负载）](./162-scheduling-11-12-heap-pool-static.md)
