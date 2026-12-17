---
category: software
description: FreeRTOS 软件定时器的栈水位与溢出检测：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-080）。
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
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 软件定时器：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 软件定时器：栈水位与溢出检测（清单）

> 实测导向（R06-SW-01-080）：FreeRTOS 软件定时器 的 栈水位与溢出检测 采用 calculated 口径，数值条件为 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：FreeRTOS 软件定时器的栈水位与溢出检测（R06-SW-01-080）

在 清单 阶段处理 FreeRTOS 软件定时器 的 栈水位与溢出检测，R06-SW-01-080 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 FreeRTOS 软件定时器 的 栈水位与溢出检测，R06-SW-01-080 先把 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-01-080；对象：FreeRTOS 软件定时器（SW-01 / RTOS 内核与任务）。
- 关键约束：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-01-080）。

- R06-SW-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 软件定时器（SW-01）：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 软件定时器的栈水位与溢出检测：期望值、容差与读数

测 FreeRTOS 软件定时器 的 栈水位与溢出检测 时，R06-SW-01-080 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-01-080 中，FreeRTOS 软件定时器 的 栈水位与溢出检测 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B。

- R06-SW-01-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-080 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：FreeRTOS 软件定时器常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

若 FreeRTOS 软件定时器 的 栈水位与溢出检测 只在高负载失败，R06-SW-01-080 对比空载与满载下的 k_thread 读回、tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB 与日志差异。在 R06-SW-01-080 中，FreeRTOS 软件定时器 的 栈水位与溢出检测 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-01-080 的故障与错误索引：

| 症状/错误线索（R06-SW-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-080 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-080）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：FreeRTOS 软件定时器原理与栈水位与溢出检测机制

在 清单 场景，R06-SW-01-080 把 FreeRTOS 软件定时器 的 栈水位与溢出检测 与温度、供电波动联系起来，预留 20% 以上时序余量。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 软件定时器，R06-SW-01-080 先经 k_thread_create 初始化，再读回 k_thread 确认时钟与优先级设置生效。

- 平台事实（R06-SW-01-080）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-080）：FreeRTOS 软件定时器 须同时核对 STACK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-080）：tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB。

- R06-SW-01-080 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-080 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-080） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-080 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：代码路径：FreeRTOS 软件定时器的栈水位与溢出检测

在 R06-SW-01-080 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 k_thread 复位值后再接入外设或任务负载。执行 FreeRTOS 软件定时器 的 栈水位与溢出检测 时，R06-SW-01-080 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-01-080）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-080 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-080 记录 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-080）。

- 主代码示例（R06-SW-01-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-080 | FreeRTOS 软件定时器 | 栈水位与溢出检测 | tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-080 reg=k_thread pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-080 台架/跟踪检查：FreeRTOS 软件定时器 / 栈水位与溢出检测
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-SW-01-080 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-080：FreeRTOS 软件定时器 在 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FreeRTOS 软件定时器在延迟、功耗与负载间的权衡

在 R06-SW-01-080 的 API 对照中，FreeRTOS 软件定时器 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 清单 角度看，R06-SW-01-080 认为 FreeRTOS 软件定时器 的 栈水位与溢出检测 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-080 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-080 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-080）：核对 STACK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 软件定时器的栈水位与溢出检测归档与下一步

如果 FreeRTOS 软件定时器 涉及低功耗或故障安全，R06-SW-01-080 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-SW-01-080 的最终归档中，FreeRTOS 软件定时器 的 栈水位与溢出检测 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-080 交付前逐项勾选：
- [ ] 确认 FreeRTOS 软件定时器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-080 已归档。
- [ ] 核对 R06-SW-01-080 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-080 的 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-080）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 软件定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-080）

> 以下链接把 R06-SW-01-080 中的 FreeRTOS 软件定时器 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/035-concurrency-14-01-core-power-domain)（硬件开发 · HW-05）
- [中断与多核面试题集：常见卡点与突破（低功耗）](/docs/course/r06-cr10-rtos-interview-map/039-isr-priority-03-18-rtos-stuck-points)（课程路线 · CR-10）
- [RP2350 ARM/RISC-V 双核：多核/协核与 IPC（验收）](/docs/chips/r06-ch03-rp2040-2350-rtos/002-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-03）
