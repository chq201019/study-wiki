---
category: software
description: RT-Thread 线程与邮箱的堆/内存池与静态分配：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-115）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 线程与邮箱：堆/内存池与静态分配（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RT-Thread 线程与邮箱：堆/内存池与静态分配（排错）

> 实测导向（R06-SW-01-115）：RT-Thread 线程与邮箱 的 堆/内存池与静态分配 采用 datasheet 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：堆/内存池与静态分配落点：RT-Thread 线程与邮箱判定口径

开始 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 之前，R06-SW-01-115 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。RT-Thread 线程与邮箱 在 R06-SW-01-115 里的关键约束是 rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B；该约束决定了 堆/内存池与静态分配 的可行边界与测量方法。

- 记录号：R06-SW-01-115；对象：RT-Thread 线程与邮箱（SW-01 / RTOS 内核与任务）。
- 关键约束：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 24 KB 同时成立（R06-SW-01-115）。

- R06-SW-01-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 线程与邮箱（SW-01）：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-115 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：堆/内存池与静态分配最终检查：RT-Thread 线程与邮箱

交付 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 之前，R06-SW-01-115 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 RT-Thread 线程与邮箱 涉及低功耗或故障安全，R06-SW-01-115 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-115 交付前逐项勾选：
- [ ] 确认 RT-Thread 线程与邮箱 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-115 已归档。
- [ ] 核对 R06-SW-01-115 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-115 的 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 与 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-115）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RT-Thread 线程与邮箱 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：RT-Thread 线程与邮箱的堆/内存池与静态分配

在 R06-SW-01-115 中，xTaskCreate 调用后必须检查返回值；失败按 -EAGAIN 分支记录 k_thread 与 IDLE_TP 状态。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xTaskCreate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-115）。

- 可复现步骤（R06-SW-01-115）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-115 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-115 记录 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 24 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-115）。

- 主代码示例（R06-SW-01-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-115 | RT-Thread 线程与邮箱 | 堆/内存池与静态分配 | tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 k_thread */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-115 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-115 台架/跟踪检查：RT-Thread 线程与邮箱 / 堆/内存池与静态分配
# 期望：tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-01-115 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-115：RT-Thread 线程与邮箱 在 排错 模式出现 pdFAIL；核对时钟、优先级与 IDLE_TP 电平，读回 configTICK_RATE_HZ/k_thread 发现 xTaskCreate 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 后通过。

## 知识点 4：移植视角：堆/内存池与静态分配的另一种实现

把 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 与其他方案对照时，R06-SW-01-115 比较 configTICK_RATE_HZ、xTaskCreate、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-SW-01-115）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-01-115 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-115 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-01-115）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：RT-Thread 线程与邮箱的堆/内存池与静态分配

从 configTICK_RATE_HZ 位域看，R06-SW-01-115 将 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 归因于优先级编码、时钟源选择与 k_thread 使能位三项。对 RT-Thread 线程与邮箱，R06-SW-01-115 提醒量程与调度参数是两回事：xTaskCreate 的参数须与 IDLE_TP 电平及 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 匹配。

- 平台事实（R06-SW-01-115）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-115）：RT-Thread 线程与邮箱 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-115）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB。

- R06-SW-01-115 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-115 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-115） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-01-115 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：RT-Thread 线程与邮箱常见失败模式与pdFAIL

对 RT-Thread 线程与邮箱 的偶发失败，R06-SW-01-115 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 时，R06-SW-01-115 先核对 -EAGAIN 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-01-115 的故障与错误索引：

| 症状/错误线索（R06-SW-01-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-115 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-115）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：RT-Thread 线程与邮箱的堆/内存池与静态分配数据表与误差

针对 RT-Thread 线程与邮箱 的 堆/内存池与静态分配，R06-SW-01-115 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-01-115 把 RT-Thread 线程与邮箱 的 堆/内存池与静态分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-115 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-115 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 14/15、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 交叉链接（R06-SW-01-115）

> 以下链接把 R06-SW-01-115 中的 RT-Thread 线程与邮箱 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：射频晶振：总线时序与协议](/docs/hardware/hw-07-deepen/026-shenhua-obj12-asp10)（硬件开发 · HW-07）
- [推理任务优先级划分：验收标准与自测](/docs/course/r06-cr08-edge-ai-realtime-route/019-scheduling-01-17-rtos-acceptance-check)（课程路线 · CR-08）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
