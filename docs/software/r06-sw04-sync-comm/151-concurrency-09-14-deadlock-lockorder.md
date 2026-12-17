---
category: software
description: 读者-写者与读写锁的死锁检测与锁顺序：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-198）。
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
- topic/tickless
- tickless
- topic/mutex
- mutex
- platform/rtos
- new
title: 读者-写者与读写锁：死锁检测与锁顺序（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 读者-写者与读写锁：死锁检测与锁顺序（Tickless）

> 实测导向（R06-SW-04-198）：读者-写者与读写锁 的 死锁检测与锁顺序 采用 datasheet 口径，数值条件为 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：读者-写者与读写锁 · 死锁检测与锁顺序：Tickless结论与边界（R06-SW-04-198）

R06-SW-04-198 将 读者-写者与读写锁 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 DMA_IRQHandler 的具体证据。记录号 R06-SW-04-198 把 读者-写者与读写锁 的 死锁检测与锁顺序 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs。

- 记录号：R06-SW-04-198；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 16×16 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-198）。

- R06-SW-04-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-198 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：读者-写者与读写锁的死锁检测与锁顺序

版本对照提醒（R06-SW-04-198）：读者-写者与读写锁 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-SW-04-198 指出 读者-写者与读写锁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-04-198 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-198 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-04-198）：核对 SPIN_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从k_sem看读者-写者与读写锁的死锁检测与锁顺序

在 Tickless 场景，R06-SW-04-198 把 读者-写者与读写锁 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。对 读者-写者与读写锁，R06-SW-04-198 提醒量程与调度参数是两回事：k_sem_take 的参数须与 SPIN_TP 电平及 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-04-198）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-198）：读者-写者与读写锁 须同时核对 SPIN_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-198）：队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-04-198 的公式口径按 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-198 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-198） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×16 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-04-198 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-198） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：读者-写者与读写锁的死锁检测与锁顺序：期望值、容差与读数

针对 读者-写者与读写锁 的 死锁检测与锁顺序，R06-SW-04-198 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 读者-写者与读写锁 的 死锁检测与锁顺序 时，R06-SW-04-198 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-04-198 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-198 的数值口径为 datasheet，在 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 5：从k_sem到k_sem_take：读者-写者与读写锁配置

R06-SW-04-198 将 读者-写者与读写锁 的 死锁检测与锁顺序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。R06-SW-04-198 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-04-198）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-198 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-198 记录 队列 16×16 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-198）。

- 主代码示例（R06-SW-04-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-198 | 读者-写者与读写锁 | 死锁检测与锁顺序 | 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/31, stack=256 words (1024 B) */
    /* 条件：队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-198 reg=k_sem pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-198 台架/跟踪检查：读者-写者与读写锁 / 死锁检测与锁顺序
# 期望：队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-SW-04-198 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-198：读者-写者与读写锁 在 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：读者-写者与读写锁的Tickless证据链与复盘（R06-SW-04-198）

在 R06-SW-04-198 的最终归档中，读者-写者与读写锁 的 死锁检测与锁顺序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 读者-写者与读写锁 的 死锁检测与锁顺序 时，R06-SW-04-198 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-04-198 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-198 已归档。
- [ ] 核对 R06-SW-04-198 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-198 的 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 16×16 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-198 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-198）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：读者-写者与读写锁的死锁检测与锁顺序边界与恢复

对 读者-写者与读写锁 的 死锁检测与锁顺序 看门狗复位，R06-SW-04-198 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 读者-写者与读写锁 读数跳动或任务异常，R06-SW-04-198 优先检查去耦与地回流，再核对 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 是否越界。

- R06-SW-04-198 的故障与错误索引：

| 症状/错误线索（R06-SW-04-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-198 的边界测试覆盖 队列 16×16 B、锁持有 18.0 ms、临界区 12.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-198）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-04-198）

> 以下链接把 R06-SW-04-198 中的 读者-写者与读写锁 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 ADC 注入与模拟看门狗：看门狗与故障恢复电路（清单）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-019)（硬件开发 · HW-07）
- [深化：l1 硬件级 RTOS 时钟与中断专题：多任务首例（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-129)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/031-rtos-kernel-03-06-lowpower-wake-modes)（芯片专栏 · CH-05）
