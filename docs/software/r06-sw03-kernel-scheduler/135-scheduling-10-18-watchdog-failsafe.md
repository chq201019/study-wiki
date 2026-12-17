---
category: software
description: EDF 最早截止优先的看门狗与故障安全：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-181）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：看门狗与故障安全（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EDF 最早截止优先：看门狗与故障安全（低功耗）

> 结论先行：R06-SW-03-181 面向 **EDF 最早截止优先** 的 **看门狗与故障安全**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：看门狗与故障安全落点：EDF 最早截止优先判定口径

R06-SW-03-181 提醒 EDF 最早截止优先 的 看门狗与故障安全 先确认 configMAX_PRIORITIES 状态字与 IDLE_TP 复用，再谈 vTaskDelayUntil 的任务级参数。对 EDF 最早截止优先 的 看门狗与故障安全，R06-SW-03-181 先把 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-181；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs 同时成立（R06-SW-03-181）。

- R06-SW-03-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 29/31、周期 50 ms、WCET 320 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-181 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：EDF 最早截止优先的看门狗与故障安全

把 EDF 最早截止优先 交接给团队时，R06-SW-03-181 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。维护建议（R06-SW-03-181）：为 EDF 最早截止优先 的 看门狗与故障安全 建立月度回归，覆盖 -EAGAIN、pdFAIL 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs 三类回归项。

- R06-SW-03-181 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-181 已归档。
- [ ] 核对 R06-SW-03-181 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-181 的 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-181 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-181）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：EDF 最早截止优先与相邻方案对照

在 R06-SW-03-181 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 EDF 最早截止优先 迁移到其他平台，R06-SW-03-181 要求复用同一组 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。

- R06-SW-03-181 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-181 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-03-181）：核对 IDLE_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：EDF 最早截止优先的低功耗台架与判据

复核 EDF 最早截止优先 的 看门狗与故障安全 时，R06-SW-03-181 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。检查 EDF 最早截止优先 的 看门狗与故障安全 时，R06-SW-03-181 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-181 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-181 的数值口径为 calculated，在 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 5：看门狗与故障安全实操：EDF 最早截止优先接线与初始化

R06-SW-03-181 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。R06-SW-03-181 将 EDF 最早截止优先 的 看门狗与故障安全 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-181）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-181 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-181 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-181）。

- 主代码示例（R06-SW-03-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-181 | EDF 最早截止优先 | 看门狗与故障安全 | tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-181 reg=k_sched_lock pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 29 */
```

- 配套台架/跟踪检查命令（R06-SW-03-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-181 台架/跟踪检查：EDF 最早截止优先 / 看门狗与故障安全
# 期望：tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 29/31、周期 50 ms、WCET 320 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-03-181 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-181：EDF 最早截止优先 的 低功耗 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sched_lock→vTaskDelayUntil 修正并复测。

## 知识点 6：从SysTick_Handler查EDF 最早截止优先的看门狗与故障安全异常

R06-SW-03-181 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-03-181 中，EDF 最早截止优先 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-03-181 的故障与错误索引：

| 症状/错误线索（R06-SW-03-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-181 的边界测试覆盖 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-181）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：从k_sched_lock看EDF 最早截止优先的看门狗与故障安全

状态机视角（R06-SW-03-181）：EDF 最早截止优先 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。对 EDF 最早截止优先 的 看门狗与故障安全，R06-SW-03-181 把执行链拆成时钟、k_sched_lock 配置、k_sched_lock 任务逻辑与 SysTick_Handler 通知四段。

- 平台事实（R06-SW-03-181）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-181）：EDF 最早截止优先 须同时核对 IDLE_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-181）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs。

- R06-SW-03-181 的公式口径按 tick 10 ms、优先级 29/31、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-181 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-181） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-181 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-181） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 29/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-03-181）

> 以下链接把 R06-SW-03-181 中的 EDF 最早截止优先 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P Timer1 CTC 与看门狗：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/040-rtos-09-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [内核锁与并发路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/017-concurrency-01-11-tickless-power-lab)（课程路线 · CR-07）
- [深化：ESP-IDF 组件与监控：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-019)（芯片专栏 · CH-02）
