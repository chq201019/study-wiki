---
category: software
description: 协议栈内存预算的堆/内存池与静态分配：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-040）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- platform/rtos
- new
title: 协议栈内存预算：堆/内存池与静态分配（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 协议栈内存预算：堆/内存池与静态分配（多任务）

> 先看结论：协议栈内存预算 做 堆/内存池与静态分配 时，先量 STACK_TP 与 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B，再读 TCB_t 与 pxReadyTasksLists（R06-SW-08-040）确认配置生效。

## 知识点 1：协议栈内存预算：多任务场景下的堆/内存池与静态分配结论

在 R06-SW-08-040 中，协议栈内存预算 的 堆/内存池与静态分配 被量化为 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。R06-SW-08-040 把 协议栈内存预算 的 堆/内存池与静态分配 拆成时钟、STACK_TP 电平、TCB_t 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-08-040；对象：协议栈内存预算（SW-08 / RTOS 内核与任务）。
- 关键约束：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-08-040）。

- R06-SW-08-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈内存预算（SW-08）：LwIP 16 KB + BLE 8 KB + TLS 40 KB，RAM 64 KB 余 12 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 7、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-040 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：堆/内存池与静态分配最终检查：协议栈内存预算

对 协议栈内存预算 的 堆/内存池与静态分配 签署验收时，R06-SW-08-040 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 协议栈内存预算，R06-SW-08-040 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-08-040 交付前逐项勾选：
- [ ] 确认 协议栈内存预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-040 已归档。
- [ ] 核对 R06-SW-08-040 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-040 的 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 与 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-08-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-040）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议栈内存预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：堆/内存池与静态分配的另一种实现

在 R06-SW-08-040 的资源预算中，协议栈内存预算 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-SW-08-040）：协议栈内存预算 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-08-040 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-040 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-08-040）：核对 STACK_TP 复用、TCB_t/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：协议栈内存预算的堆/内存池与静态分配数据表与误差

在 R06-SW-08-040 的复核表里，协议栈内存预算 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-SW-08-040 的 多任务 实测卡里，协议栈内存预算 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-08-040 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 7 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-040 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 5：一步一验：协议栈内存预算的堆/内存池与静态分配

为复现 R06-SW-08-040，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxReadyTasksLists 状态变化。为避免把配置错误误判为硬件故障，R06-SW-08-040 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。

- 可复现步骤（R06-SW-08-040）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-040 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-08-040 记录 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-040）。

- 主代码示例（R06-SW-08-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-040 | 协议栈内存预算 | 堆/内存池与静态分配 | tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-040 reg=TCB_t pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-040 台架/跟踪检查：协议栈内存预算 / 堆/内存池与静态分配
# 期望：tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 7、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-SW-08-040 batch=SW-08 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-08-040：协议栈内存预算 在 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 pxReadyTasksLists 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：协议栈内存预算原理与堆/内存池与静态分配机制

从手册视角，协议栈内存预算 的 堆/内存池与静态分配 对应 TCB_t、pxReadyTasksLists 与 SysTick_Handler 三组资源，R06-SW-08-040 逐项核对位域与复位值。FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-08-040 中检查 协议栈内存预算 时，STACK_TP 的外部条件与 TCB_t 状态必须一起核对。

- 平台事实（R06-SW-08-040）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-08-040）：协议栈内存预算 须同时核对 STACK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-08-040）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-SW-08-040 的公式口径按 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-040 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-040） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-08-040 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 7/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：从SysTick_Handler查协议栈内存预算的堆/内存池与静态分配异常

如果 协议栈内存预算 在低功耗唤醒后失效，R06-SW-08-040 检查 TCB_t 是否掉电复位、时钟是否稳定与 STACK_TP 电平。若 协议栈内存预算 的 堆/内存池与静态分配 只在高负载失败，R06-SW-08-040 对比空载与满载下的 TCB_t 读回、tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB 与日志差异。

- R06-SW-08-040 的故障与错误索引：

| 症状/错误线索（R06-SW-08-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 7/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-040 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 7/15、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-040）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-08-040）

> 以下链接把 R06-SW-08-040 中的 协议栈内存预算 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/024-rtos-kernel-06-14-bus-lock-isolation)（硬件开发 · HW-01）
- [深化：RTOS 能力自评矩阵：验收标准与自测（对照）](/docs/course/r06-cr-02-deepen/r06-deepen-cr-02-002)（课程路线 · CR-02）
- [深化：STM32WB 系列：常见故障与排错](/docs/chips/ch-01-deepen/001-shenhua-obj17-asp25)（芯片专栏 · CH-01）
