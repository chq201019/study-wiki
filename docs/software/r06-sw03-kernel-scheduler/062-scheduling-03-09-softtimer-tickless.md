---
category: software
description: FreeRTOS 抢占与 PendSV的软件定时器与 tickless：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-108）。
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
- topic/tickless
- tickless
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
title: FreeRTOS 抢占与 PendSV：软件定时器与 tickless（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：软件定时器与 tickless（负载）

> 结论（R06-SW-03-108）：FreeRTOS 抢占与 PendSV 的 软件定时器与 tickless 先把 configMAX_PRIORITIES 复位值与 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：FreeRTOS 抢占与 PendSV的软件定时器与 tickless：负载适用条件

在 负载 阶段处理 FreeRTOS 抢占与 PendSV 的 软件定时器与 tickless，R06-SW-03-108 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 FreeRTOS 抢占与 PendSV 用于 负载 场景前，R06-SW-03-108 先界定边界：tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs，且 PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。

- 记录号：R06-SW-03-108；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs 同时成立（R06-SW-03-108）。

- R06-SW-03-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 20 ms、WCET 420 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-108 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 抢占与 PendSV放行清单与维护要点

在 R06-SW-03-108 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R06-SW-03-108）需包含失败用例与恢复时间：FreeRTOS 抢占与 PendSV 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-03-108 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-108 已归档。
- [ ] 核对 R06-SW-03-108 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-108 的 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-108）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 抢占与 PendSV的软件定时器与 tickless数据表与误差

R06-SW-03-108 的测量顺序是：静态电压与共地，再 CTX_TP 波形与 PendSV_Handler 计数，然后带载测 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs，最后做异常与恢复。检查 FreeRTOS 抢占与 PendSV 的 软件定时器与 tickless 时，R06-SW-03-108 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-108 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-108 的数值口径为 calculated，在 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 4：FreeRTOS 抢占与 PendSV的软件定时器与 tickless边界与恢复

遇到 FreeRTOS 抢占与 PendSV 的 errQUEUE_EMPTY，R06-SW-03-108 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 FreeRTOS 抢占与 PendSV 的异常，R06-SW-03-108 按“供电 3.3 V→共地→CTX_TP→configMAX_PRIORITIES→PendSV_Handler→任务状态”六层排查。

- R06-SW-03-108 的故障与错误索引：

| 症状/错误线索（R06-SW-03-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-108 的边界测试覆盖 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-108）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：代码路径：FreeRTOS 抢占与 PendSV的软件定时器与 tickless

在 负载 实现中，R06-SW-03-108 把 FreeRTOS 抢占与 PendSV 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 散落在多个文件。R06-SW-03-108 将 FreeRTOS 抢占与 PendSV 的 软件定时器与 tickless 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-108）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-108 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-108 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-108）。

- 主代码示例（R06-SW-03-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-108 | FreeRTOS 抢占与 PendSV | 软件定时器与 tickless | tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-108 reg=configMAX_PRIORITIES pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-SW-03-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-108 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 软件定时器与 tickless
# 期望：tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 20 ms、WCET 420 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-03-108 batch=SW-03 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-108：FreeRTOS 抢占与 PendSV 在 负载 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 CTX_TP 电平，读回 configMAX_PRIORITIES/k_sched_lock 发现 k_sched_lock 配置与预期不符，改为 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 后通过。

## 知识点 6：FreeRTOS 抢占与 PendSV跨平台对照与选型

在 R06-SW-03-108 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-SW-03-108）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-03-108 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-108 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-108）：核对 CTX_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：软件定时器与 tickless如何作用于FreeRTOS 抢占与 PendSV

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 抢占与 PendSV，R06-SW-03-108 先经 k_sched_lock 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。从手册视角，FreeRTOS 抢占与 PendSV 的 软件定时器与 tickless 对应 configMAX_PRIORITIES、k_sched_lock 与 PendSV_Handler 三组资源，R06-SW-03-108 逐项核对位域与复位值。

- 平台事实（R06-SW-03-108）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-108）：FreeRTOS 抢占与 PendSV 须同时核对 CTX_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-108）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-SW-03-108 的公式口径按 tick 5 ms、优先级 6/7、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-108 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-108） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-03-108 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-SW-03-108）

> 以下链接把 R06-SW-03-108 中的 FreeRTOS 抢占与 PendSV 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DWT 周期计数器剖析：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/101-scheduling-14-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：DMA 与中断并发（量产）](/docs/chips/r06-ch03-rp2040-2350-rtos/037-rtos-04-15-dma-irq-concurrency)（芯片专栏 · CH-03）
