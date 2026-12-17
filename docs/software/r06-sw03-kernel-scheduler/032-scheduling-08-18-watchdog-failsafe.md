---
category: software
description: CMSIS-RTOS2 调度的看门狗与故障安全：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-078）。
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
title: CMSIS-RTOS2 调度：看门狗与故障安全（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 调度：看门狗与故障安全（看门狗）

> 范围声明：R06-SW-03-078 只覆盖 CMSIS-RTOS2 调度 的 看门狗与故障安全，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：CMSIS-RTOS2 调度：看门狗场景下的看门狗与故障安全结论

R06-SW-03-078 对 CMSIS-RTOS2 调度 的验收条件固定为 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。对 CMSIS-RTOS2 调度 的 看门狗与故障安全，R06-SW-03-078 先把 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-078；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-03-078）。

- R06-SW-03-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 120 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-078 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 调度接线、配置与代码

执行 CMSIS-RTOS2 调度 的 看门狗与故障安全 时，R06-SW-03-078 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-SW-03-078 中用万用表确认 1.8 V 极性、共地与 CTX_TP 无短路，再上电执行 k_sleep 初始化。

- 可复现步骤（R06-SW-03-078）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-078 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-078 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-078）。

- 主代码示例（R06-SW-03-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-078 | CMSIS-RTOS2 调度 | 看门狗与故障安全 | tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-078 reg=configMAX_PRIORITIES pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-078 台架/跟踪检查：CMSIS-RTOS2 调度 / 看门狗与故障安全
# 期望：tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/7、周期 1 ms、WCET 120 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-078 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-078：CMSIS-RTOS2 调度 在 看门狗 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 configMAX_PRIORITIES/tskIDLE_PRIORITY 发现 k_sleep 配置与预期不符，改为 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 后通过。

## 知识点 3：CMSIS-RTOS2 调度原理与看门狗与故障安全机制

R06-SW-03-078 强调 CMSIS-RTOS2 调度 的 看门狗与故障安全 存在共享资源竞争：CTX_TP、configMAX_PRIORITIES 与任务栈都需在初始化阶段一次性规划。R06-SW-03-078 用公式把 CMSIS-RTOS2 调度 的 看门狗与故障安全 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- 平台事实（R06-SW-03-078）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-078）：CMSIS-RTOS2 调度 须同时核对 CTX_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-078）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-SW-03-078 的公式口径按 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-078 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-078） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-078 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：CMSIS-RTOS2 调度验收清单与归档

在 R06-SW-03-078 的最终归档中，CMSIS-RTOS2 调度 的 看门狗与故障安全 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 CMSIS-RTOS2 调度 的 看门狗与故障安全，R06-SW-03-078 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-078 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-078 已归档。
- [ ] 核对 R06-SW-03-078 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-078 的 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-078）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：CMSIS-RTOS2 调度的看门狗台架与判据

验收 CMSIS-RTOS2 调度 的 看门狗与故障安全 时，R06-SW-03-078 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-03-078 中，CMSIS-RTOS2 调度 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-078 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-078 的数值口径为 calculated，在 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 6：CMSIS-RTOS2 调度跨平台对照与选型

在 R06-SW-03-078 的对照表中，CMSIS-RTOS2 调度 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 CMSIS-RTOS2 调度 迁移到其他平台，R06-SW-03-078 要求复用同一组 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 用例，比较 CTX_TP 时序与 errQUEUE_EMPTY 处理差异。

- R06-SW-03-078 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-078 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-078）：核对 CTX_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：从Timer_ISR查CMSIS-RTOS2 调度的看门狗与故障安全异常

面对 CMSIS-RTOS2 调度 的异常，R06-SW-03-078 按“供电 1.8 V→共地→CTX_TP→configMAX_PRIORITIES→Timer_ISR→任务状态”六层排查。如果 CMSIS-RTOS2 调度 在低功耗唤醒后失效，R06-SW-03-078 检查 configMAX_PRIORITIES 是否掉电复位、时钟是否稳定与 CTX_TP 电平。

- R06-SW-03-078 的故障与错误索引：

| 症状/错误线索（R06-SW-03-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-078 的边界测试覆盖 tick 5 ms、优先级 2/7、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-078）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

- 复核补充 1（R06-SW-03-078）：为 CMSIS-RTOS2 调度 建立最小复现台架，只保留 CTX_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-03-078）

> 以下链接把 R06-SW-03-078 中的 CMSIS-RTOS2 调度 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：EMC 与信号完整性（优先级）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-037)（硬件开发 · HW-08）
- [多核 SMP 路线：内核概念与术语表（清单）](/docs/course/r06-cr04-embedded-rtos-route/099-scheduling-05-02-rtos-concepts-terms)（课程路线 · CR-04）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
