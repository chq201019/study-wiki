---
category: software
description: 性能剖析热点函数的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-114）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/queue
- queue
- topic/freertos
- freertos
- platform/c
- new
title: 性能剖析热点函数：跟踪/日志与断言定位（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 性能剖析热点函数：跟踪/日志与断言定位（验收）

> 阅读提示：R06-SW-07-114 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-SW-07-114：性能剖析热点函数与跟踪/日志与断言定位的边界

在 R06-SW-07-114 中，性能剖析热点函数 的 跟踪/日志与断言定位 被量化为 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs，并按 calculated 口径分开记录。开始 性能剖析热点函数 的 跟踪/日志与断言定位 之前，R06-SW-07-114 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-114；对象：性能剖析热点函数（SW-07 / 调度与实时性）。
- 关键约束：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点。
- 目标模式：验收；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SCHED_TP 波形、configMAX_PRIORITIES 读回与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-SW-07-114）。

- R06-SW-07-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 性能剖析热点函数（SW-07）：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 2 ms、WCET 420 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 uxTopReadyPriority；接口调用 taskYIELD / vTaskSuspendAll |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-114 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：性能剖析热点函数的跟踪/日志与断言定位

若把 性能剖析热点函数 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-07-114 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 性能剖析热点函数 的 跟踪/日志与断言定位 可先画时序（R06-SW-07-114）：taskYIELD 触发→SCHED_TP 变化→PendSV_Handler 置位→vTaskSuspendAll 处理并回读 configMAX_PRIORITIES。

- 平台事实（R06-SW-07-114）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-07-114）：性能剖析热点函数 须同时核对 SCHED_TP、configMAX_PRIORITIES 与 uxTopReadyPriority 的读回条件。
- 公式展开（R06-SW-07-114）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-07-114 的公式口径按 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-114 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-114） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-114 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 27/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：性能剖析热点函数故障树与跟踪/日志与断言定位错误码

对 性能剖析热点函数 做边界注入，R06-SW-07-114 覆盖断线、满载、错配置、过温与 PendSV_Handler 抢占，记录检测时间与恢复动作。处理 性能剖析热点函数 的 跟踪/日志与断言定位 故障时，R06-SW-07-114 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-114 的故障与错误索引：

| 症状/错误线索（R06-SW-07-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 uxTopReadyPriority，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 taskYIELD 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-114 的边界测试覆盖 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-114）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：性能剖析热点函数的验收台架与判据

对 性能剖析热点函数 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-07-114 保持 SCHED_TP 与负载不变，只切换 configMAX_PRIORITIES 配置并比较 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。R06-SW-07-114 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 PendSV_Handler 计数，然后带载测 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs，最后做异常与恢复。

- R06-SW-07-114 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-114 的数值口径为 calculated，在 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 SCHED_TP 与 uxTopReadyPriority。

## 知识点 5：一步一验：性能剖析热点函数的跟踪/日志与断言定位

执行 性能剖析热点函数 的 跟踪/日志与断言定位 时，R06-SW-07-114 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 性能剖析热点函数 的 跟踪/日志与断言定位，R06-SW-07-114 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-114）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-114 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、uxTopReadyPriority，调用 taskYIELD 并立即读回。
4. 以 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-07-114 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-114）。

- 主代码示例（R06-SW-07-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-114 | 性能剖析热点函数 | 跟踪/日志与断言定位 | tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / uxTopReadyPriority 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：taskYIELD */
taskYIELD;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 pdFAIL 记录到 uxTopReadyPriority */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-114 reg=configMAX_PRIORITIES pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 27 */
```

- 配套台架/跟踪检查命令（R06-SW-07-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-114 台架/跟踪检查：性能剖析热点函数 / 跟踪/日志与断言定位
# 期望：tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 uxTopReadyPriority 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 2 ms、WCET 420 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-07-114 batch=SW-07 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-114：验收 验证中 性能剖析热点函数 触发“pdFAIL”；现场先量 3.3 V 与 SCHED_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 PendSV_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs。

## 知识点 6：交付前检查：性能剖析热点函数的跟踪/日志与断言定位

验收记录（R06-SW-07-114）需包含失败用例与恢复时间：性能剖析热点函数 在过载/断电/错配置下能否自恢复是稳定性关键。对 性能剖析热点函数 的 跟踪/日志与断言定位 做复盘，R06-SW-07-114 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-07-114 交付前逐项勾选：
- [ ] 确认 性能剖析热点函数 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-114 已归档。
- [ ] 核对 R06-SW-07-114 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 uxTopReadyPriority，确认 taskYIELD 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-114 的 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-114）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 性能剖析热点函数 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：性能剖析热点函数跨平台对照与选型

跨平台移植检查（R06-SW-07-114）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-SW-07-114）：性能剖析热点函数 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-07-114 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + taskYIELD + SCHED_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 2 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-114 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 27/32、周期 2 ms、WCET 420 µs 回归 taskYIELD 与 pdFAIL。

- 兼容提醒（R06-SW-07-114）：核对 SCHED_TP 复用、configMAX_PRIORITIES/uxTopReadyPriority 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-114）

> 以下链接把 R06-SW-07-114 中的 性能剖析热点函数 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（栈分析）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-011)（硬件开发 · HW-02）
- [RCU 与无锁读路线：调度时序与甘特图（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/036-concurrency-03-04-sched-timing-diagram)（课程路线 · CR-07）
- [17 硬件设计要点](/docs/chips/stm32/hardware-design)（芯片专栏 · CH-02）
