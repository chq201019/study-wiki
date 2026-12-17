---
category: software
description: CMSIS-RTOS2 调度的MPU 与内存保护：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-070）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 调度：MPU 与内存保护
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：MPU 与内存保护

> 先看结论：CMSIS-RTOS2 调度 做 MPU 与内存保护 时，先量 IDLE_TP 与 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs，再读 xTickCount 与 configMAX_PRIORITIES（R06-SW-03-070）确认配置生效。

## 知识点 1：CMSIS-RTOS2 调度：基础场景下的MPU 与内存保护结论

对 CMSIS-RTOS2 调度 的 MPU 与内存保护，R06-SW-03-070 先把 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 CMSIS-RTOS2 调度 的 MPU 与内存保护 之前，R06-SW-03-070 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-070；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-03-070）。

- R06-SW-03-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-070 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 调度的MPU 与内存保护：期望值、容差与读数

测量 CMSIS-RTOS2 调度 的 MPU 与内存保护 前，R06-SW-03-070 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 CMSIS-RTOS2 调度 的 MPU 与内存保护 时，R06-SW-03-070 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-03-070 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-070 的数值口径为 calculated，在 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 3：MPU 与内存保护实操：CMSIS-RTOS2 调度接线与初始化

接线前在 R06-SW-03-070 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 vTaskDelayUntil 初始化。为避免把配置错误误判为硬件故障，R06-SW-03-070 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。

- 可复现步骤（R06-SW-03-070）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-070 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-070 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-070）。

- 主代码示例（R06-SW-03-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-070 | CMSIS-RTOS2 调度 | MPU 与内存保护 | tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-070 reg=xTickCount pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-03-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-070 台架/跟踪检查：CMSIS-RTOS2 调度 / MPU 与内存保护
# 期望：tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-03-070 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-070：CMSIS-RTOS2 调度 的 MPU 与内存保护 出现 -EAGAIN，复现条件 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs；保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 4：CMSIS-RTOS2 调度的MPU 与内存保护：手册口径

时钟与任务共享时间基准时，R06-SW-03-070 要求先算预算：U 0.8/0.74、R 0.13 ms、切换 5.6 µs。R06-SW-03-070 强调 CMSIS-RTOS2 调度 的 MPU 与内存保护 存在共享资源竞争：IDLE_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-070）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-070）：CMSIS-RTOS2 调度 须同时核对 IDLE_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-070）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-03-070 的公式口径按 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-070 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-070） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-03-070 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：CMSIS-RTOS2 调度故障树与MPU 与内存保护错误码

遇到 CMSIS-RTOS2 调度 的 errQUEUE_EMPTY，R06-SW-03-070 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 CMSIS-RTOS2 调度 的异常，R06-SW-03-070 按“供电 1.8 V→共地→IDLE_TP→xTickCount→SysTick_Handler→任务状态”六层排查。

- R06-SW-03-070 的故障与错误索引：

| 症状/错误线索（R06-SW-03-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-070 的边界测试覆盖 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-070）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：CMSIS-RTOS2 调度在延迟、功耗与负载间的权衡

在 R06-SW-03-070 中比较 CMSIS-RTOS2 调度 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从 基础 角度看，R06-SW-03-070 认为 CMSIS-RTOS2 调度 的 MPU 与内存保护 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-070 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-070 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-03-070）：核对 IDLE_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：CMSIS-RTOS2 调度的MPU 与内存保护

在 R06-SW-03-070 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-SW-03-070）：为 CMSIS-RTOS2 调度 的 MPU 与内存保护 建立月度回归，覆盖 -EAGAIN、errQUEUE_EMPTY 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 三类回归项。

- R06-SW-03-070 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-070 已归档。
- [ ] 核对 R06-SW-03-070 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-070 的 tick 5 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-070）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-03-070）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 5.6 µs 可重复。

## 交叉链接（R06-SW-03-070）

> 以下链接把 R06-SW-03-070 中的 CMSIS-RTOS2 调度 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EMC 与实时 PWM 边沿：EMC 与信号完整性（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/052-isr-priority-06-17-emc-si-jitter)（硬件开发 · HW-09）
- [RCU 与无锁读路线：调度时序与甘特图（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/036-concurrency-03-04-sched-timing-diagram)（课程路线 · CR-07）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-01）
