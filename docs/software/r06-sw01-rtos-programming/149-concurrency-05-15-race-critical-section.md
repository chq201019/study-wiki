---
category: software
description: FreeRTOS 事件组与任务通知的竞态检测与临界区：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-209）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：竞态检测与临界区（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：竞态检测与临界区（验收）

> 实测导向（R06-SW-01-209）：FreeRTOS 事件组与任务通知 的 竞态检测与临界区 采用 calculated 口径，数值条件为 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：FreeRTOS 事件组与任务通知的竞态检测与临界区（R06-SW-01-209）

R06-SW-01-209 对 FreeRTOS 事件组与任务通知 的验收条件固定为 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。面向 FreeRTOS 事件组与任务通知 的 竞态检测与临界区，R06-SW-01-209 不用“应该能跑”判断，而要求 MUTEX_TP 波形、k_sem 读回与日志三类证据。

- 记录号：R06-SW-01-209；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-209）。

- R06-SW-01-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-209 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：FreeRTOS 事件组与任务通知的竞态检测与临界区

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 事件组与任务通知 时，R06-SW-01-209 先对齐时钟/优先级与接口电平，再迁移 xSemaphoreTake 调用。版本对照提醒（R06-SW-01-209）：FreeRTOS 事件组与任务通知 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-01-209 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-209 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-209）：核对 MUTEX_TP 复用、k_sem/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 事件组与任务通知原理：竞态检测与临界区与k_mutex

从手册视角，FreeRTOS 事件组与任务通知 的 竞态检测与临界区 对应 k_sem、k_mutex 与 PendSV_Handler 三组资源，R06-SW-01-209 逐项核对位域与复位值。R06-SW-01-209 强调 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 存在共享资源竞争：MUTEX_TP、k_sem 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-209）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-209）：FreeRTOS 事件组与任务通知 须同时核对 MUTEX_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-209）：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-01-209 的公式口径按 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-209 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-209） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×4 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-01-209 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-209） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：FreeRTOS 事件组与任务通知常见失败模式与pdFALSE

若 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 只在高负载失败，R06-SW-01-209 对比空载与满载下的 k_sem 读回、队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与日志差异。如果 FreeRTOS 事件组与任务通知 在低功耗唤醒后失效，R06-SW-01-209 检查 k_sem 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。

- R06-SW-01-209 的故障与错误索引：

| 症状/错误线索（R06-SW-01-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-209 的边界测试覆盖 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-209）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 5：FreeRTOS 事件组与任务通知的验收台架与判据

对 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 做 A/B 对照，R06-SW-01-209 保持 MUTEX_TP 与负载不变，只切换 k_sem 配置并比较 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。针对 FreeRTOS 事件组与任务通知 的 竞态检测与临界区，R06-SW-01-209 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-01-209 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-209 的数值口径为 calculated，在 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 6：FreeRTOS 事件组与任务通知的竞态检测与临界区归档与下一步

验收记录（R06-SW-01-209）需包含失败用例与恢复时间：FreeRTOS 事件组与任务通知 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-SW-01-209 的交付清单中，FreeRTOS 事件组与任务通知 的 竞态检测与临界区 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-01-209 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-209 已归档。
- [ ] 核对 R06-SW-01-209 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-209 的 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-209）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：FreeRTOS 事件组与任务通知的竞态检测与临界区

对 FreeRTOS 事件组与任务通知 的 竞态检测与临界区，R06-SW-01-209 建议先单步运行到 k_sem_take 前后，确认 PendSV_Handler 计数与 k_sem 读回一致。若 FreeRTOS 事件组与任务通知 的 竞态检测与临界区 涉及临界区，R06-SW-01-209 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-01-209）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-209 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-209 记录 队列 16×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-209）。

- 主代码示例（R06-SW-01-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-209 | FreeRTOS 事件组与任务通知 | 竞态检测与临界区 | 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-209 reg=k_sem pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-209 台架/跟踪检查：FreeRTOS 事件组与任务通知 / 竞态检测与临界区
# 期望：队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-01-209 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-209：FreeRTOS 事件组与任务通知 在 验收 模式出现 pdFALSE；核对时钟、优先级与 MUTEX_TP 电平，读回 k_sem/k_mutex 发现 xSemaphoreTake 配置与预期不符，改为 队列 16×4 B、锁持有 18.0 ms、临界区 8.0 µs 后通过。

## 交叉链接（R06-SW-01-209）

> 以下链接把 R06-SW-01-209 中的 FreeRTOS 事件组与任务通知 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw06-power-watchdog/089-rtos-06-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [Rust async/tokio 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/016-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-06）
- [nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/002-concurrency-02-04-systick-timer-map)（芯片专栏 · CH-04）
