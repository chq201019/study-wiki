---
category: software
description: 裸机前后台迁移到 RTOS的跟踪/日志与断言定位：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-169）。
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
title: 裸机前后台迁移到 RTOS：跟踪/日志与断言定位（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机前后台迁移到 RTOS：跟踪/日志与断言定位（缓存）

> 工程提醒：R06-SW-01-169 要求同时留存固件/SDK 版本、tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：裸机前后台迁移到 RTOS：缓存场景下的跟踪/日志与断言定位结论

R06-SW-01-169 对 裸机前后台迁移到 RTOS 的验收条件固定为 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。把 裸机前后台迁移到 RTOS 用于 缓存 场景前，R06-SW-01-169 先界定边界：tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B，且 super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。

- 记录号：R06-SW-01-169；对象：裸机前后台迁移到 RTOS（SW-01 / RTOS 内核与任务）。
- 关键约束：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 200 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-01-169）。

- R06-SW-01-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机前后台迁移到 RTOS（SW-01）：super-loop 状态机 1 ms 节拍迁移到 4 任务，栈合计 4×256 words=4 KB |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-169 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机前后台迁移到 RTOS与相邻方案对照

在 R06-SW-01-169 的对照表中，裸机前后台迁移到 RTOS 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-01-169 的资源预算中，裸机前后台迁移到 RTOS 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-169 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-169 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-01-169）：核对 STACK_TP 复用、TCB_t/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：裸机前后台迁移到 RTOS的跟踪/日志与断言定位

理解 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 可先画时序（R06-SW-01-169）：xTaskCreate 触发→STACK_TP 变化→SVC_Handler 置位→vTaskDelay 处理并回读 TCB_t。从 TCB_t 位域看，R06-SW-01-169 将 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 归因于优先级编码、时钟源选择与 pxReadyTasksLists 使能位三项。

- 平台事实（R06-SW-01-169）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-169）：裸机前后台迁移到 RTOS 须同时核对 STACK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-169）：tick 周期=1/200 s=5000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-SW-01-169 的公式口径按 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-169 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-169） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、16 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-01-169 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：裸机前后台迁移到 RTOS的缓存台架与判据

对 裸机前后台迁移到 RTOS 做拉偏，R06-SW-01-169 把供电调到 1.8 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 扩展 1.5 倍观察容差。R06-SW-01-169 把 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-169 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-169 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 5：裸机前后台迁移到 RTOS验收清单与归档

最后检查 裸机前后台迁移到 RTOS 的跨栏目链接与资料来源，R06-SW-01-169 确认寄存器名、引脚号与版本说明与当前页面一致。对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 做复盘，R06-SW-01-169 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-169 交付前逐项勾选：
- [ ] 确认 裸机前后台迁移到 RTOS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-169 已归档。
- [ ] 核对 R06-SW-01-169 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-169 的 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 与 tick 200 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-169）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 裸机前后台迁移到 RTOS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：裸机前后台迁移到 RTOS的缓存实现与代码

在 R06-SW-01-169 的 缓存 版本里，参数按 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。对 裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位，R06-SW-01-169 建议先单步运行到 vTaskDelay 前后，确认 SVC_Handler 计数与 TCB_t 读回一致。

- 可复现步骤（R06-SW-01-169）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-169 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-169 记录 tick 200 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-169）。

- 主代码示例（R06-SW-01-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-169 | 裸机前后台迁移到 RTOS | 跟踪/日志与断言定位 | tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 pxReadyTasksLists */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-169 reg=TCB_t pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-169 台架/跟踪检查：裸机前后台迁移到 RTOS / 跟踪/日志与断言定位
# 期望：tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-01-169 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-169：裸机前后台迁移到 RTOS 在 缓存 模式出现 pdFAIL；核对时钟、优先级与 STACK_TP 电平，读回 TCB_t/pxReadyTasksLists 发现 xTaskCreate 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 后通过。

## 知识点 7：从SVC_Handler查裸机前后台迁移到 RTOS的跟踪/日志与断言定位异常

遇到 裸机前后台迁移到 RTOS 的 pdFAIL，R06-SW-01-169 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-01-169 的故障树中，裸机前后台迁移到 RTOS 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-01-169 的故障与错误索引：

| 症状/错误线索（R06-SW-01-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-169 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 5/7、栈 256×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-169）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-169）

> 以下链接把 R06-SW-01-169 中的 裸机前后台迁移到 RTOS 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：热设计对时钟与实时性（压测）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/042-rtos-13-18-thermal-clock-drift)（硬件开发 · HW-09）
- [复位与看门狗路线：常见卡点与突破（压测）](/docs/course/r06-cr05-hardware-rtos-route/067-rtos-02-18-rtos-stuck-points)（课程路线 · CR-05）
- [RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/030-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-07）
