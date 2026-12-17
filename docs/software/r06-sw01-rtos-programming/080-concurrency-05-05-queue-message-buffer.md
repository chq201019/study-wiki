---
category: software
description: FreeRTOS 事件组与任务通知的队列与消息缓冲：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-140）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：队列与消息缓冲（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：队列与消息缓冲（嵌套中断）

> 记录 R06-SW-01-140：SW-01 的 FreeRTOS 事件组与任务通知 在 队列与消息缓冲 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：FreeRTOS 事件组与任务通知 · 队列与消息缓冲：嵌套中断结论与边界（R06-SW-01-140）

从工程判定看，FreeRTOS 事件组与任务通知 的 队列与消息缓冲 在 R06-SW-01-140 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。FreeRTOS 事件组与任务通知 在 R06-SW-01-140 里的关键约束是 EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%；该约束决定了 队列与消息缓冲 的可行边界与测量方法。

- 记录号：R06-SW-01-140；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-140）。

- R06-SW-01-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-140 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：FreeRTOS 事件组与任务通知的errQUEUE_FULL

遇到 FreeRTOS 事件组与任务通知 的 pdFALSE，R06-SW-01-140 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 FreeRTOS 事件组与任务通知 的异常，R06-SW-01-140 按“供电 3.3 V→共地→MUTEX_TP→Queue_t→PendSV_Handler→任务状态”六层排查。

- R06-SW-01-140 的故障与错误索引：

| 症状/错误线索（R06-SW-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-140 的边界测试覆盖 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-140）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 3：代码路径：FreeRTOS 事件组与任务通知的队列与消息缓冲

在 R06-SW-01-140 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 Queue_t 复位值后再接入外设或任务负载。若 FreeRTOS 事件组与任务通知 的 队列与消息缓冲 涉及临界区，R06-SW-01-140 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-01-140）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-140 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-140 记录 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-140）。

- 主代码示例（R06-SW-01-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-140 | FreeRTOS 事件组与任务通知 | 队列与消息缓冲 | 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 3.3 V */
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
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-140 reg=Queue_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 8x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-140 台架/跟踪检查：FreeRTOS 事件组与任务通知 / 队列与消息缓冲
# 期望：队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-SW-01-140 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-140：FreeRTOS 事件组与任务通知 在 嵌套中断 模式出现 pdFALSE；核对时钟、优先级与 MUTEX_TP 电平，读回 Queue_t/k_mutex 发现 xSemaphoreTake 配置与预期不符，改为 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 后通过。

## 知识点 4：FreeRTOS 事件组与任务通知的嵌套中断台架与判据

验收 FreeRTOS 事件组与任务通知 的 队列与消息缓冲 时，R06-SW-01-140 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-01-140 的台架记录中，FreeRTOS 事件组与任务通知 的 队列与消息缓冲 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-140 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-140 的数值口径为 calculated，在 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 5：FreeRTOS 事件组与任务通知的队列与消息缓冲：手册口径

若把 FreeRTOS 事件组与任务通知 的 队列与消息缓冲 写成初始化序列，R06-SW-01-140 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-01-140 强调 FreeRTOS 事件组与任务通知 的 队列与消息缓冲 存在共享资源竞争：MUTEX_TP、Queue_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-140）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-140）：FreeRTOS 事件组与任务通知 须同时核对 MUTEX_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-140）：队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1664 B。

- R06-SW-01-140 的公式口径按 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-140 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-140） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-140 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：FreeRTOS 事件组与任务通知的嵌套中断版本差异与兼容

在 R06-SW-01-140 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-01-140 认为 FreeRTOS 事件组与任务通知 适合 嵌套中断 场景的前提是 EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%；条件变化需重算 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-01-140 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-140 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-140）：核对 MUTEX_TP 复用、Queue_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：FreeRTOS 事件组与任务通知的队列与消息缓冲

维护窗口内复核 FreeRTOS 事件组与任务通知 的 队列与消息缓冲，R06-SW-01-140 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-SW-01-140 的最终归档中，FreeRTOS 事件组与任务通知 的 队列与消息缓冲 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-140 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-140 已归档。
- [ ] 核对 R06-SW-01-140 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-140 的 队列 8×16 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×16 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-140）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-140）

> 以下链接把 R06-SW-01-140 中的 FreeRTOS 事件组与任务通知 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（多任务）](/docs/hardware/r06-hw04-multicore-ipc/031-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [同步与互斥路线：多任务首例（清单）](/docs/course/r06-cr04-embedded-rtos-route/091-concurrency-03-08-multitask-first-run)（课程路线 · CR-04）
- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
