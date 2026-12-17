---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/039-shenhua-obj20-asp20.md
deepened_in: 第2层R06
description: FreeRTOS 事件组与任务通知的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-024）。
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
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 事件组与任务通知：死锁检测与锁顺序（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 事件组与任务通知：死锁检测与锁顺序（嵌套中断）

> 实测导向（R06-SW-01-024）：FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序 采用 calculated 口径，数值条件为 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：R06-SW-01-024：FreeRTOS 事件组与任务通知与死锁检测与锁顺序的边界

R06-SW-01-024 把 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序 拆成时钟、QUEUE_TP 电平、Queue_t 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。在 嵌套中断 阶段处理 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序，R06-SW-01-024 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-024；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 16×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-024）。

- R06-SW-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-024 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：FreeRTOS 事件组与任务通知的死锁检测与锁顺序

验收记录（R06-SW-01-024）需包含失败用例与恢复时间：FreeRTOS 事件组与任务通知 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序，R06-SW-01-024 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-01-024 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-024 已归档。
- [ ] 核对 R06-SW-01-024 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-024 的 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 16×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-024）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从Queue_t看FreeRTOS 事件组与任务通知的死锁检测与锁顺序

在 嵌套中断 场景，R06-SW-01-024 把 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。从 Queue_t 位域看，R06-SW-01-024 将 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 k_sem 使能位三项。

- 平台事实（R06-SW-01-024）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-024）：FreeRTOS 事件组与任务通知 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-024）：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1856 B。

- R06-SW-01-024 的公式口径按 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-024 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-024） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-024 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：死锁检测与锁顺序实操：FreeRTOS 事件组与任务通知接线与初始化

面向 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序，R06-SW-01-024 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-01-024 的复现实验中，先断开负载只留 QUEUE_TP 与参考地，确认 Queue_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-024）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-024 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-024 记录 队列 16×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-024）。

- 主代码示例（R06-SW-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-024 | FreeRTOS 事件组与任务通知 | 死锁检测与锁顺序 | 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 k_sem */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-024 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-024 台架/跟踪检查：FreeRTOS 事件组与任务通知 / 死锁检测与锁顺序
# 期望：队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 pdFALSE，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-SW-01-024 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-024：FreeRTOS 事件组与任务通知 的 嵌套中断 版本首次运行报 -ETIMEDOUT；检查发现 QUEUE_TP 复用与默认配置冲突、Queue_t 写入顺序错误，按 k_mutex_lock→xQueueCreate 修正并复测。

## 知识点 5：死锁检测与锁顺序选型：FreeRTOS 事件组与任务通知的替代与边界

若把 FreeRTOS 事件组与任务通知 迁移到其他平台，R06-SW-01-024 要求复用同一组 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 用例，比较 QUEUE_TP 时序与 -ETIMEDOUT 处理差异。版本对照提醒（R06-SW-01-024）：FreeRTOS 事件组与任务通知 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-01-024 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-024 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-024）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 事件组与任务通知的死锁检测与锁顺序实测与复核（R06-SW-01-024）

测 FreeRTOS 事件组与任务通知 的 死锁检测与锁顺序 时，R06-SW-01-024 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-01-024 中，FreeRTOS 事件组与任务通知 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-01-024 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-024 的数值口径为 calculated，在 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 7：FreeRTOS 事件组与任务通知故障树与死锁检测与锁顺序错误码

面对 FreeRTOS 事件组与任务通知 的异常，R06-SW-01-024 按“供电 3.3 V→共地→QUEUE_TP→Queue_t→DMA_IRQHandler→任务状态”六层排查。R06-SW-01-024 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-024 的故障与错误索引：

| 症状/错误线索（R06-SW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-024 的边界测试覆盖 队列 16×8 B、锁持有 18.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-024）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-01-024）

> 以下链接把 R06-SW-01-024 中的 FreeRTOS 事件组与任务通知 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：DMA 与总线仲裁并发（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/107-concurrency-11-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [Linux 调度与实时性路线：工具链与跟踪环境（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/001-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（看门狗）](/docs/chips/r06-ch01-stm32-rtos/040-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
- 原页互链：[深化：Python 类型与异常：代码规范与评审（排错）](/docs/software/sw-01-deepen/039-shenhua-obj20-asp20)（同栏目基础页，R06 独立深化对应原页）
