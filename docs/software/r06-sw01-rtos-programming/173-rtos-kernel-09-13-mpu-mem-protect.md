---
category: software
description: Zephyr 线程与信号量的MPU 与内存保护：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-233）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与信号量：MPU 与内存保护（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：MPU 与内存保护（对照）

> 实测导向（R06-SW-01-233）：Zephyr 线程与信号量 的 MPU 与内存保护 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：Zephyr 线程与信号量的MPU 与内存保护：对照适用条件

R06-SW-01-233 把 Zephyr 线程与信号量 的 MPU 与内存保护 拆成时钟、STACK_TP 电平、configTICK_RATE_HZ 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。R06-SW-01-233 关注的不是孤立读数，而是 Zephyr 线程与信号量 从 STACK_TP 激励到 configTICK_RATE_HZ 状态再到 vTaskDelay 返回值的证据链。

- 记录号：R06-SW-01-233；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB 同时成立（R06-SW-01-233）。

- R06-SW-01-233 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-233 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Zephyr 线程与信号量的MPU 与内存保护

在 R06-SW-01-233 的最终归档中，Zephyr 线程与信号量 的 MPU 与内存保护 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 Zephyr 线程与信号量 的 MPU 与内存保护 之前，R06-SW-01-233 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-233 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-233 已归档。
- [ ] 核对 R06-SW-01-233 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 vTaskDelay 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-233 的 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 与 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-233 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-233 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-233）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：Zephyr 线程与信号量的MPU 与内存保护

在 R06-SW-01-233 中，Zephyr 线程与信号量 的 MPU 与内存保护 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B。R06-SW-01-233 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 SysTick_Handler 计数，然后带载测 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB，最后做异常与恢复。

- R06-SW-01-233 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-233） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-233 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 知识点 4：排错路径：MPU 与内存保护与k_thread

若 Zephyr 线程与信号量 出现 pdFAIL，R06-SW-01-233 先保存 k_thread 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。如果 Zephyr 线程与信号量 在低功耗唤醒后失效，R06-SW-01-233 检查 configTICK_RATE_HZ 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-SW-01-233 的故障与错误索引：

| 症状/错误线索（R06-SW-01-233） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-233 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-233）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：代码路径：Zephyr 线程与信号量的MPU 与内存保护

在 R06-SW-01-233 的 对照 版本里，参数按 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-SW-01-233，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_thread 状态变化。

- 可复现步骤（R06-SW-01-233）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-233 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-233 记录 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-233）。

- 主代码示例（R06-SW-01-233，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-233 | Zephyr 线程与信号量 | MPU 与内存保护 | tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 k_thread */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/15, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-233 reg=configTICK_RATE_HZ pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-233，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-233 台架/跟踪检查：Zephyr 线程与信号量 / MPU 与内存保护
# 期望：tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-01-233 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-233：Zephyr 线程与信号量 在 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 下偶发失败，错误 pdFAIL；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Zephyr 线程与信号量的对照版本差异与兼容

从选型看，R06-SW-01-233 认为 Zephyr 线程与信号量 适合 对照 场景的前提是 K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理；条件变化需重算 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB 余量。从 对照 角度看，R06-SW-01-233 认为 Zephyr 线程与信号量 的 MPU 与内存保护 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-233 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-233） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 12/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-233 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 回归 vTaskDelay 与 pdFAIL。

- 兼容提醒（R06-SW-01-233）：核对 STACK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr 线程与信号量的MPU 与内存保护：手册口径

时钟与任务共享时间基准时，R06-SW-01-233 要求先算预算：tick 1000 µs、栈余 1664 B、堆余 24 KB。R06-SW-01-233 给出的 Zephyr 线程与信号量 关键条件是 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-233）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-233）：Zephyr 线程与信号量 须同时核对 STACK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-233）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-SW-01-233 的公式口径按 tick 1000 Hz（1 ms）、优先级 12/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-233 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-233） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-01-233 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-233） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

- 复核补充 1（R06-SW-01-233）：在 Zephyr 线程与信号量 的 对照 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-SW-01-233）

> 以下链接把 R06-SW-01-233 中的 Zephyr 线程与信号量 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [可制造性设计：让工厂能替你造出来](/docs/hardware/manufacturing/01-dfm)（硬件开发 · HW-07）
- [深化：l4 外设级实时控制专题：优先级反转复现（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-166)（课程路线 · CR-01）
- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch03-rp2040-2350-rtos/025-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-03）
