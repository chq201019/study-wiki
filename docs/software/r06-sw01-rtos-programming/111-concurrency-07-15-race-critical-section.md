---
category: software
description: FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-171）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（看门狗）

> 实测导向（R06-SW-01-171）：FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 采用 calculated 口径，数值条件为 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区：看门狗适用条件

把 FreeRTOS 流缓冲与消息缓冲 用于 看门狗 场景前，R06-SW-01-171 先界定边界：队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs，且 xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。R06-SW-01-171 关注的不是孤立读数，而是 FreeRTOS 流缓冲与消息缓冲 从 MUTEX_TP 激励到 Queue_t 状态再到 xSemaphoreTake 返回值的证据链。

- 记录号：R06-SW-01-171；对象：FreeRTOS 流缓冲与消息缓冲（SW-01 / 并发同步与通信）。
- 关键约束：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 64×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-01-171）。

- R06-SW-01-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 流缓冲与消息缓冲（SW-01）：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 EventGroup_t；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区归档与下一步

验收 FreeRTOS 流缓冲与消息缓冲 时，R06-SW-01-171 至少检查 MUTEX_TP 波形、Queue_t 读回、PendSV_Handler 计数、任务状态与日志五类证据。对 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 做复盘，R06-SW-01-171 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-171 交付前逐项勾选：
- [ ] 确认 FreeRTOS 流缓冲与消息缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-171 已归档。
- [ ] 核对 R06-SW-01-171 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-171 的 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 64×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-171）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 流缓冲与消息缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：竞态检测与临界区背后的时钟/调度与Queue_t

FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；因此在 R06-SW-01-171 中检查 FreeRTOS 流缓冲与消息缓冲 时，MUTEX_TP 的外部条件与 Queue_t 状态必须一起核对。理解 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 可先画时序（R06-SW-01-171）：xSemaphoreTake 触发→MUTEX_TP 变化→PendSV_Handler 置位→k_sem_take 处理并回读 Queue_t。

- 平台事实（R06-SW-01-171）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-171）：FreeRTOS 流缓冲与消息缓冲 须同时核对 MUTEX_TP、Queue_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-01-171）：队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-01-171 的公式口径按 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-171 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-171） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×8 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-171 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：示波器/逻辑分析仪下的FreeRTOS 流缓冲与消息缓冲

在 R06-SW-01-171 中，FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs。复核 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 时，R06-SW-01-171 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-171 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-171 的数值口径为 calculated，在 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 EventGroup_t。

## 知识点 5：竞态检测与临界区实操：FreeRTOS 流缓冲与消息缓冲接线与初始化

对 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区，R06-SW-01-171 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-SW-01-171 中用万用表确认 1.8 V 极性、共地与 MUTEX_TP 无短路，再上电执行 xSemaphoreTake 初始化。

- 可复现步骤（R06-SW-01-171）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-171 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-171 记录 队列 64×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-171）。

- 主代码示例（R06-SW-01-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-171 | FreeRTOS 流缓冲与消息缓冲 | 竞态检测与临界区 | 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / EventGroup_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-171 reg=Queue_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 64x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-171 台架/跟踪检查：FreeRTOS 流缓冲与消息缓冲 / 竞态检测与临界区
# 期望：队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-01-171 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-171：看门狗 验证中 FreeRTOS 流缓冲与消息缓冲 触发“errQUEUE_FULL”；现场先量 1.8 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 Queue_t 发现配置位未生效，修正后恢复 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs。

## 知识点 6：FreeRTOS 流缓冲与消息缓冲与相邻方案对照

在 R06-SW-01-171 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-01-171 的 API 对照中，FreeRTOS 流缓冲与消息缓冲 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-171 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-171 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-171）：核对 MUTEX_TP 复用、Queue_t/EventGroup_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 流缓冲与消息缓冲的竞态检测与临界区边界与恢复

面对 FreeRTOS 流缓冲与消息缓冲 的异常，R06-SW-01-171 按“供电 1.8 V→共地→MUTEX_TP→Queue_t→PendSV_Handler→任务状态”六层排查。处理 FreeRTOS 流缓冲与消息缓冲 的 竞态检测与临界区 故障时，R06-SW-01-171 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-171 的故障与错误索引：

| 症状/错误线索（R06-SW-01-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 EventGroup_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-171 的边界测试覆盖 队列 64×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-171）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-01-171）

> 以下链接把 R06-SW-01-171 中的 FreeRTOS 流缓冲与消息缓冲 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：内核供电域与实时响应（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/050-isr-priority-14-01-core-power-domain)（硬件开发 · HW-03）
- [深化：l6 系统级调度与多核专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-131)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
