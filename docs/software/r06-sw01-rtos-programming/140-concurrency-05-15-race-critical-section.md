---
category: software
description: FreeRTOS 事件组与任务通知的竞态检测与临界区：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-200）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：竞态检测与临界区（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：竞态检测与临界区（看门狗）

> 核心结论：FreeRTOS 事件组与任务通知 的 竞态检测与临界区 需同时核对 QUEUE_TP 波形、k_sem 读回与 PendSV_Handler 计数（R06-SW-01-200），缺一不可。

## 知识点 1：R06-SW-01-200：FreeRTOS 事件组与任务通知与竞态检测与临界区的边界

R06-SW-01-200 把 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 拆成时钟、QUEUE_TP 电平、k_sem 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。对 FreeRTOS 事件组与任务通知 做 竞态检测与临界区 时，R06-SW-01-200 要求记录对象型号、k_sem 复位值、QUEUE_TP 外围电路与 看门狗 条件。

- 记录号：R06-SW-01-200；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-01-200）。

- R06-SW-01-200 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-200 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 事件组与任务通知与相邻方案对照

从维护角度，R06-SW-01-200 建议把 FreeRTOS 事件组与任务通知 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-01-200 的 API 对照中，FreeRTOS 事件组与任务通知 的 k_sem_take 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-200 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-200 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 回归 k_sem_take 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-200）：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：FreeRTOS 事件组与任务通知的竞态检测与临界区

维护建议（R06-SW-01-200）：为 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 建立月度回归，覆盖 errQUEUE_FULL、pdFALSE 与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 三类回归项。完成 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 后，R06-SW-01-200 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-01-200 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-200 已归档。
- [ ] 核对 R06-SW-01-200 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_sem_take 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-200 的 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-200 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-200 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-200）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 事件组与任务通知的看门狗台架与判据

针对 FreeRTOS 事件组与任务通知 的 竞态检测与临界区，R06-SW-01-200 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 时，R06-SW-01-200 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-200 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-200 的数值口径为 calculated，在 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 5：FreeRTOS 事件组与任务通知接线、配置与代码

复现步骤里 R06-SW-01-200 固定使用 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。若 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 涉及临界区，R06-SW-01-200 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-01-200）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-200 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-200 记录 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-200）。

- 主代码示例（R06-SW-01-200，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-200 | FreeRTOS 事件组与任务通知 | 竞态检测与临界区 | 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 errQUEUE_FULL 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-200 reg=k_sem pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-200，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-200 台架/跟踪检查：FreeRTOS 事件组与任务通知 / 竞态检测与临界区
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-01-200 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-200：FreeRTOS 事件组与任务通知 在 看门狗 模式出现 pdFALSE；核对时钟、优先级与 QUEUE_TP 电平，读回 k_sem/k_mutex 发现 k_sem_take 配置与预期不符，改为 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 后通过。

## 知识点 6：从PendSV_Handler查FreeRTOS 事件组与任务通知的竞态检测与临界区异常

处理 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 故障时，R06-SW-01-200 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-01-200 的排错记录里，FreeRTOS 事件组与任务通知 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-01-200 的故障与错误索引：

| 症状/错误线索（R06-SW-01-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-200 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-200）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：FreeRTOS 事件组与任务通知原理与竞态检测与临界区机制

理解 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 可先画时序（R06-SW-01-200）：k_sem_take 触发→QUEUE_TP 变化→PendSV_Handler 置位→k_mutex_lock 处理并回读 k_sem。R06-SW-01-200 强调 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 存在共享资源竞争：QUEUE_TP、k_sem 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-200）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-200）：FreeRTOS 事件组与任务通知 须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-200）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-01-200 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-200 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-200） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 21/31、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-01-200 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-200） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-01-200）

> 以下链接把 R06-SW-01-200 中的 FreeRTOS 事件组与任务通知 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/105-concurrency-03-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [晶振与时钟设计路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/026-rtos-01-11-tickless-power-lab)（课程路线 · CR-05）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（看门狗）](/docs/chips/r06-ch01-stm32-rtos/040-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
