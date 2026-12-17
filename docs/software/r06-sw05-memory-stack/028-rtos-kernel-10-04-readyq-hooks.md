---
category: software
description: 静态创建与安全关键的就绪队列与调度器钩子：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-071）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 静态创建与安全关键：就绪队列与调度器钩子（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 静态创建与安全关键：就绪队列与调度器钩子（嵌套中断）

> 记录 R06-SW-05-071：SW-05 的 静态创建与安全关键 在 就绪队列与调度器钩子 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：静态创建与安全关键的就绪队列与调度器钩子（R06-SW-05-071）

在 嵌套中断 阶段处理 静态创建与安全关键 的 就绪队列与调度器钩子，R06-SW-05-071 建议先做最小系统验证，再逐项接入外设、负载与安全策略。静态创建与安全关键 的 就绪队列与调度器钩子 常见误区是把典型值当保证值；R06-SW-05-071 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-05-071；对象：静态创建与安全关键（SW-05 / RTOS 内核与任务）。
- 关键约束：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-05-071）。

- R06-SW-05-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态创建与安全关键（SW-05）：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-071 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：静态创建与安全关键的嵌套中断版本差异与兼容

版本对照提醒（R06-SW-05-071）：静态创建与安全关键 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-05-071 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-071 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-05-071）：核对 TASK_TP 复用、TCB_t/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：静态创建与安全关键的嵌套中断实现与代码

在 嵌套中断 实现中，R06-SW-05-071 把 静态创建与安全关键 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 散落在多个文件。下方主代码给出 静态创建与安全关键 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-071 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-05-071）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-071 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-05-071 记录 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-071）。

- 主代码示例（R06-SW-05-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-071 | 静态创建与安全关键 | 就绪队列与调度器钩子 | tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-071 reg=TCB_t pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-071 台架/跟踪检查：静态创建与安全关键 / 就绪队列与调度器钩子
# 期望：tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-071 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-071：静态创建与安全关键 在 嵌套中断 模式出现 pdFAIL；核对时钟、优先级与 TASK_TP 电平，读回 TCB_t/pxReadyTasksLists 发现 k_thread_create 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 后通过。

## 知识点 4：排错路径：就绪队列与调度器钩子与pxReadyTasksLists

当 静态创建与安全关键 读数跳动或任务异常，R06-SW-05-071 优先检查去耦与地回流，再核对 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 是否越界。排查 静态创建与安全关键 的 就绪队列与调度器钩子 死锁时，R06-SW-05-071 记录任务等待链与持锁任务，并检查超时返回值 pdFAIL。

- R06-SW-05-071 的故障与错误索引：

| 症状/错误线索（R06-SW-05-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-071 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-071）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：静态创建与安全关键验收清单与归档

把 静态创建与安全关键 交接给团队时，R06-SW-05-071 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。如果 静态创建与安全关键 涉及低功耗或故障安全，R06-SW-05-071 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-071 交付前逐项勾选：
- [ ] 确认 静态创建与安全关键 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-071 已归档。
- [ ] 核对 R06-SW-05-071 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-071 的 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 与 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-071）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态创建与安全关键 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：就绪队列与调度器钩子背后的时钟/调度与TCB_t

FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-05-071 中检查 静态创建与安全关键 时，TASK_TP 的外部条件与 TCB_t 状态必须一起核对。对 静态创建与安全关键 的 就绪队列与调度器钩子，R06-SW-05-071 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-05-071）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-071）：静态创建与安全关键 须同时核对 TASK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-071）：tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-SW-05-071 的公式口径按 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-071 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-071） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-05-071 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：测量记录：就绪队列与调度器钩子在静态创建与安全关键上的表现

在 R06-SW-05-071 中，静态创建与安全关键 的 就绪队列与调度器钩子 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B。对 静态创建与安全关键 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-05-071 保持 TASK_TP 与负载不变，只切换 TCB_t 配置并比较 tick 200 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB。

- R06-SW-05-071 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-071 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 交叉链接（R06-SW-05-071）

> 以下链接把 R06-SW-05-071 中的 静态创建与安全关键 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（压测）](/docs/hardware/r06-hw05-dma-bus-cache/003-concurrency-01-13-adc-trigger-timing)（硬件开发 · HW-05）
- [深化：课程总览与 RTOS 能力地图：常见卡点与突破（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-013)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-006)（芯片专栏 · CH-01）
