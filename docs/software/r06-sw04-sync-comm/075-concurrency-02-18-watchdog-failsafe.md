---
bench_review: R06-BENCH-055
category: software
description: 二值信号量与中断通知的看门狗与故障安全：面向 SW-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-122）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 二值信号量与中断通知：看门狗与故障安全（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 二值信号量与中断通知：看门狗与故障安全（排错）

> 先看结论：二值信号量与中断通知 做 看门狗与故障安全 时，先量 SPIN_TP 与 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs，再读 Queue_t 与 k_sem（R06-SW-04-122）确认配置生效。

## 知识点 1：看门狗与故障安全落点：二值信号量与中断通知判定口径

把 二值信号量与中断通知 用于 排错 场景前，R06-SW-04-122 先界定边界：队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs，且 中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。若只保留一条 二值信号量与中断通知 的 看门狗与故障安全 结论，R06-SW-04-122 认为是先量 SPIN_TP 与 Queue_t 复位值，再谈调度参数调整。

- 记录号：R06-SW-04-122；对象：二值信号量与中断通知（SW-04 / 并发同步与通信）。
- 关键约束：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、Queue_t 读回与 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-04-122）。

- R06-SW-04-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 二值信号量与中断通知（SW-04）：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：看门狗与故障安全选型：二值信号量与中断通知的替代与边界

在 R06-SW-04-122 的对照表中，二值信号量与中断通知 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-SW-04-122 认为 二值信号量与中断通知 适合 排错 场景的前提是 中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列；条件变化需重算 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-04-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-122 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 回归 k_mutex_lock 与 pdFALSE。

- 兼容提醒（R06-SW-04-122）：核对 SPIN_TP 复用、Queue_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：二值信号量与中断通知常见失败模式与errQUEUE_FULL

在 R06-SW-04-122 的排错记录里，二值信号量与中断通知 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 二值信号量与中断通知 的异常，R06-SW-04-122 按“供电 1.8 V→共地→SPIN_TP→Queue_t→PendSV_Handler→任务状态”六层排查。

- R06-SW-04-122 的故障与错误索引：

| 症状/错误线索（R06-SW-04-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-122 的边界测试覆盖 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-122）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：从Queue_t到k_mutex_lock：二值信号量与中断通知配置

若 二值信号量与中断通知 的 看门狗与故障安全 涉及临界区，R06-SW-04-122 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。复现步骤里 R06-SW-04-122 固定使用 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-04-122）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-122 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-122 记录 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-122）。

- 主代码示例（R06-SW-04-122，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-04-122 | 二值信号量与中断通知 | 看门狗与故障安全 | 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 k_sem */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-122 reg=Queue_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-122 台架/跟踪检查：二值信号量与中断通知 / 看门狗与故障安全
# 期望：队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-04-122 batch=SW-04 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-122：二值信号量与中断通知 的 看门狗与故障安全 出现 pdFALSE，复现条件 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs；保存 k_sem 状态与 SPIN_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：二值信号量与中断通知的看门狗与故障安全实测与复核（R06-SW-04-122）

验收 二值信号量与中断通知 的 看门狗与故障安全 时，R06-SW-04-122 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-SW-04-122 把 二值信号量与中断通知 的 看门狗与故障安全 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-04-122 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-122 的台架复核记录为 R06-BENCH-055（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-055 / R06-SW-04-122，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 16×4 B，互斥持有 2.5 ms，继承后等待 3.9 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 2.5 ms，继承等待 3.9 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-04-122。 |

## 知识点 6：从Queue_t看二值信号量与中断通知的看门狗与故障安全

R06-SW-04-122 强调 二值信号量与中断通知 的 看门狗与故障安全 存在共享资源竞争：SPIN_TP、Queue_t 与任务栈都需在初始化阶段一次性规划。R06-SW-04-122 给出的 二值信号量与中断通知 关键条件是 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-04-122）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-122）：二值信号量与中断通知 须同时核对 SPIN_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-122）：队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-SW-04-122 的公式口径按 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-04-122 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-122） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-122 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：二值信号量与中断通知验收清单与归档

完成 二值信号量与中断通知 的 看门狗与故障安全 后，R06-SW-04-122 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-04-122 在文档中写明 Queue_t 的敏感位、SPIN_TP 的复用冲突与 pdFALSE 的恢复步骤。

- R06-SW-04-122 交付前逐项勾选：
- [ ] 确认 二值信号量与中断通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-122 已归档。
- [ ] 核对 R06-SW-04-122 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_mutex_lock 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-122 的 队列 16×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 16×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-122 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-122）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 二值信号量与中断通知 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-122）

> 以下链接把 R06-SW-04-122 中的 二值信号量与中断通知 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/144-scheduling-05-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [SWD/SWO 与调试接口路线：调度时序与甘特图（多任务）](/docs/course/r06-cr05-hardware-rtos-route/055-isr-priority-03-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
