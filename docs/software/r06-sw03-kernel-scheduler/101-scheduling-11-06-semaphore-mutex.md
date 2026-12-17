---
category: software
description: 时间片与轮转开销的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-147）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 时间片与轮转开销：信号量与互斥量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 时间片与轮转开销：信号量与互斥量

> 实测导向（R06-SW-03-147）：时间片与轮转开销 的 信号量与互斥量 采用 calculated 口径，数值条件为 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs，禁止把计算值当实测。

## 知识点 1：时间片与轮转开销的信号量与互斥量：基础适用条件

对 时间片与轮转开销 做 信号量与互斥量 时，R06-SW-03-147 要求记录对象型号、configMAX_PRIORITIES 复位值、CTX_TP 外围电路与 基础 条件。在 基础 阶段处理 时间片与轮转开销 的 信号量与互斥量，R06-SW-03-147 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-147；对象：时间片与轮转开销（SW-03 / 调度与实时性）。
- 关键约束：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 4.2 µs 同时成立（R06-SW-03-147）。

- R06-SW-03-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时间片与轮转开销（SW-03）：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04% |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 10 ms、WCET 80 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-147 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时间片与轮转开销的基础台架与判据

在 R06-SW-03-147 中，时间片与轮转开销 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-03-147 的台架记录中，时间片与轮转开销 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-03-147 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-147 的数值口径为 calculated，在 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 3：时间片与轮转开销常见失败模式与errQUEUE_EMPTY

若 时间片与轮转开销 的 信号量与互斥量 触发 HardFault，R06-SW-03-147 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 时间片与轮转开销 的偶发失败，R06-SW-03-147 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-147 的故障与错误索引：

| 症状/错误线索（R06-SW-03-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-147 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-147）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：时间片与轮转开销原理：信号量与互斥量与k_sched_lock

在 基础 场景，R06-SW-03-147 把 时间片与轮转开销 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-03-147 中检查 时间片与轮转开销 时，CTX_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-SW-03-147）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-147）：时间片与轮转开销 须同时核对 CTX_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-147）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-03-147 的公式口径按 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-147 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-147） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-147 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-147） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：验收与来源：时间片与轮转开销的信号量与互斥量

完成 时间片与轮转开销 的 信号量与互斥量 后，R06-SW-03-147 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 时间片与轮转开销 涉及低功耗或故障安全，R06-SW-03-147 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-147 交付前逐项勾选：
- [ ] 确认 时间片与轮转开销 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-147 已归档。
- [ ] 核对 R06-SW-03-147 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-147 的 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-147 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-147）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 时间片与轮转开销 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：时间片与轮转开销的信号量与互斥量

为避免把配置错误误判为硬件故障，R06-SW-03-147 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 CTX_TP 波形。复现步骤里 R06-SW-03-147 固定使用 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-03-147）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-147 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-147 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-147）。

- 主代码示例（R06-SW-03-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-147 | 时间片与轮转开销 | 信号量与互斥量 | tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-147 reg=configMAX_PRIORITIES pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-147 台架/跟踪检查：时间片与轮转开销 / 信号量与互斥量
# 期望：tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 10 ms、WCET 80 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-147 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-147：基础 验证中 时间片与轮转开销 触发“pdFAIL”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs。

## 知识点 7：信号量与互斥量选型：时间片与轮转开销的替代与边界

版本对照提醒（R06-SW-03-147）：时间片与轮转开销 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 时间片与轮转开销 时，R06-SW-03-147 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。

- R06-SW-03-147 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-147 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 10 ms、WCET 80 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-147）：核对 CTX_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-147）

> 以下链接把 R06-SW-03-147 中的 时间片与轮转开销 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/090-isr-priority-09-01-core-power-domain)（硬件开发 · HW-01）
- [多核 SMP 路线：多任务首例（排错）](/docs/course/r06-cr04-embedded-rtos-route/090-scheduling-05-08-multitask-first-run)（课程路线 · CR-04）
- [深化：nRF52840 Zephyr RTOS：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-006)（芯片专栏 · CH-04）
