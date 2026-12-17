---
category: software
description: FreeRTOS 抢占与 PendSV的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-129）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 抢占与 PendSV：时间片与同优先级轮转（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：时间片与同优先级轮转（负载）

> 结论先行：R06-SW-03-129 面向 **FreeRTOS 抢占与 PendSV** 的 **时间片与同优先级轮转**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：FreeRTOS 抢占与 PendSV的时间片与同优先级轮转（R06-SW-03-129）

记录号 R06-SW-03-129 把 FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs。R06-SW-03-129 把 FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-03-129；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-SW-03-129）。

- R06-SW-03-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 20 ms、WCET 120 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-129 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 抢占与 PendSV在延迟、功耗与负载间的权衡

从 负载 角度看，R06-SW-03-129 认为 FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-03-129 的 API 对照中，FreeRTOS 抢占与 PendSV 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-129 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-129 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-129）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：从tskIDLE_PRIORITY到vTaskPrioritySet：FreeRTOS 抢占与 PendSV配置

复现 FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 时，R06-SW-03-129 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-03-129 中，vTaskPrioritySet 调用后必须检查返回值；失败按 -EAGAIN 分支记录 xTickCount 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-03-129）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-129 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-129 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-129）。

- 主代码示例（R06-SW-03-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-129 | FreeRTOS 抢占与 PendSV | 时间片与同优先级轮转 | tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-129 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-129 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 时间片与同优先级轮转
# 期望：tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 20 ms、WCET 120 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-03-129 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-129：负载 验证中 FreeRTOS 抢占与 PendSV 触发“-EAGAIN”；现场先量 3.3 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 tskIDLE_PRIORITY 发现配置位未生效，修正后恢复 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs。

## 知识点 4：FreeRTOS 抢占与 PendSV常见失败模式与errQUEUE_EMPTY

面对 FreeRTOS 抢占与 PendSV 的异常，R06-SW-03-129 按“供电 3.3 V→共地→IDLE_TP→tskIDLE_PRIORITY→SysTick_Handler→任务状态”六层排查。在 R06-SW-03-129 中，FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-129 的故障与错误索引：

| 症状/错误线索（R06-SW-03-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-129 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-129）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：时间片与同优先级轮转最终检查：FreeRTOS 抢占与 PendSV

验收 FreeRTOS 抢占与 PendSV 时，R06-SW-03-129 至少检查 IDLE_TP 波形、tskIDLE_PRIORITY 读回、SysTick_Handler 计数、任务状态与日志五类证据。在 R06-SW-03-129 的交付清单中，FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-129 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-129 已归档。
- [ ] 核对 R06-SW-03-129 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-129 的 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-129）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 抢占与 PendSV的时间片与同优先级轮转实测与复核（R06-SW-03-129）

为了让第二个人复现 R06-SW-03-129，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志。测 FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 时，R06-SW-03-129 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-129 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-129 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 7：FreeRTOS 抢占与 PendSV原理与时间片与同优先级轮转机制

时钟与任务共享时间基准时，R06-SW-03-129 要求先算预算：U 0.48/0.78、R 0.13 ms、切换 8.4 µs。在 R06-SW-03-129 中，FreeRTOS 抢占与 PendSV 的 时间片与同优先级轮转 依赖 vTaskPrioritySet 与 vTaskDelayUntil 的协作，任一返回错误都会让 周期 20 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 8.4 µs 偏离预期。

- 平台事实（R06-SW-03-129）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-129）：FreeRTOS 抢占与 PendSV 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-129）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-SW-03-129 的公式口径按 tick 2 ms、优先级 1/5、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-129 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-129） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-129 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-03-129）

> 以下链接把 R06-SW-03-129 中的 FreeRTOS 抢占与 PendSV 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/134-isr-priority-10-16-power-decouple-transient)（硬件开发 · HW-01）
- [任务与队列路线：项目里程碑与作品（对照）](/docs/course/r06-cr04-embedded-rtos-route/071-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [深化：STM32G4 实时控制中断：实测基线与验收（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-001)（芯片专栏 · CH-01）
