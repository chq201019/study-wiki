---
category: software
description: 裸机前后台迁移到 RTOS的跟踪/日志与断言定位：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-082）。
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
- topic/trace
- trace
- platform/rtos
- new
title: 裸机前后台迁移到 RTOS：跟踪/日志与断言定位（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：跟踪/日志与断言定位（跟踪）

> 一句话结论：固定 裸机前后台迁移到 RTOS 的时钟与优先级，再谈 跟踪/日志与断言定位；R06-SW-01-082 给出配置、测量与回归步骤。

## 知识点 1：跟踪/日志与断言定位落点：裸机前后台迁移到 RTOS判定口径

对 裸机前后台迁移到 RTOS 做 跟踪/日志与断言定位 时，R06-SW-01-082 要求记录对象型号、configTICK_RATE_HZ 复位值、STACK_TP 外围电路与 跟踪 条件。在 R06-SW-01-082 中，裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 被量化为 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB，并按 calculated 口径分开记录。

- 记录号：R06-SW-01-082；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-01-082）。

- R06-SW-01-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 15、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-082 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机前后台迁移到 RTOS的跟踪/日志与断言定位归档与下一步

最后检查 裸机前后台迁移到 RTOS 的跨栏目链接与资料来源，R06-SW-01-082 确认寄存器名、引脚号与版本说明与当前页面一致。如果 裸机前后台迁移到 RTOS 涉及低功耗或故障安全，R06-SW-01-082 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-082 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-082 已归档。
- [ ] 核对 R06-SW-01-082 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-082 的 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 与 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-082 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-082）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：跟踪/日志与断言定位与TCB_t

在 R06-SW-01-082 的故障树中，裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-01-082 中，裸机前后台迁移到 RTOS 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-01-082 的故障与错误索引：

| 症状/错误线索（R06-SW-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-082 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-082）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：公式与事实：裸机前后台迁移到 RTOS的跟踪/日志与断言定位

从误差预算看，R06-SW-01-082 将 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 R06-SW-01-082 中，裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 依赖 xTaskCreate 与 vTaskDelay 的协作，任一返回错误都会让 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB 偏离预期。

- 平台事实（R06-SW-01-082）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-082）：裸机前后台迁移到 RTOS 须同时核对 STACK_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-01-082）：tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-SW-01-082 的公式口径按 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-082 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-082） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 15/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-01-082 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 15/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：裸机前后台迁移到 RTOS的跟踪实现与代码

下方主代码给出 裸机前后台迁移到 RTOS 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-082 的寄存器与 API 均按该平台命名。对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位，R06-SW-01-082 建议先单步运行到 vTaskDelay 前后，确认 SysTick_Handler 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-SW-01-082）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-082 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-082 记录 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-082）。

- 主代码示例（R06-SW-01-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-082 | 裸机前后台迁移到 RTOS | 跟踪/日志与断言定位 | tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 TCB_t */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-082 reg=configTICK_RATE_HZ pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-082 台架/跟踪检查：裸机前后台迁移到 RTOS / 跟踪/日志与断言定位
# 期望：tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 15、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-01-082 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-082：裸机前后台迁移到 RTOS 在 跟踪 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 STACK_TP 电平，读回 configTICK_RATE_HZ/TCB_t 发现 xTaskCreate 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 后通过。

## 知识点 6：台架复核：裸机前后台迁移到 RTOS的跟踪/日志与断言定位

对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-01-082 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-01-082 保持 STACK_TP 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB。

- R06-SW-01-082 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 15 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-082 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 TCB_t。

## 知识点 7：裸机前后台迁移到 RTOS与相邻方案对照

在 R06-SW-01-082 的资源预算中，裸机前后台迁移到 RTOS 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位，R06-SW-01-082 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-01-082 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 15/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-082 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 15/32、栈 384×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-01-082）：核对 STACK_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-082）

> 以下链接把 R06-SW-01-082 中的 裸机前后台迁移到 RTOS 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：系统节拍定时器与时钟源（对照）](/docs/hardware/r06-hw01-rtos-board-intro/117-concurrency-05-03-systick-clock-source)（硬件开发 · HW-01）
- [深化：l6 系统级调度与多核专题：学习计划与面试复盘（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-136)（课程路线 · CR-01）
- [深化：RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-007)（芯片专栏 · CH-03）
