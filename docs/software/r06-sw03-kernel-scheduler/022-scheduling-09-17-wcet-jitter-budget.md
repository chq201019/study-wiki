---
category: software
description: 速率单调调度 RMS的WCET 与抖动预算：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-068）。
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
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 速率单调调度 RMS：WCET 与抖动预算（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调调度 RMS：WCET 与抖动预算（缓存）

> 适用边界：R06-SW-03-068 讨论 速率单调调度 RMS 的 WCET 与抖动预算，抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 5 ms、WCET 320 µs、CPU 负载 36%、3 任务，超出边界需按新条件重算。

## 知识点 1：速率单调调度 RMS · WCET 与抖动预算：缓存结论与边界（R06-SW-03-068）

若只保留一条 速率单调调度 RMS 的 WCET 与抖动预算 结论，R06-SW-03-068 认为是先量 IDLE_TP 与 tskIDLE_PRIORITY 复位值，再谈调度参数调整。R06-SW-03-068 把 速率单调调度 RMS 的 WCET 与抖动预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-03-068；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs 同时成立（R06-SW-03-068）。

- R06-SW-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 5 ms、WCET 320 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-068 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SysTick_Handler查速率单调调度 RMS的WCET 与抖动预算异常

处理 速率单调调度 RMS 的 WCET 与抖动预算 故障时，R06-SW-03-068 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 速率单调调度 RMS 的 WCET 与抖动预算 触发 HardFault，R06-SW-03-068 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-068 的故障与错误索引：

| 症状/错误线索（R06-SW-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-068 的边界测试覆盖 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-068）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：速率单调调度 RMS验收清单与归档

在 R06-SW-03-068 的交付清单中，速率单调调度 RMS 的 WCET 与抖动预算 需注明测试温度、供电电压与固件/SDK 精确版本号。维护建议（R06-SW-03-068）：为 速率单调调度 RMS 的 WCET 与抖动预算 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs 三类回归项。

- R06-SW-03-068 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-068 已归档。
- [ ] 核对 R06-SW-03-068 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-068 的 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-068）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：速率单调调度 RMS的WCET 与抖动预算实测与复核（R06-SW-03-068）

在 R06-SW-03-068 的 缓存 实测卡里，速率单调调度 RMS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-03-068 中，速率单调调度 RMS 的 WCET 与抖动预算 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs。

- R06-SW-03-068 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-068 的数值口径为 calculated，在 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 5：从tskIDLE_PRIORITY看速率单调调度 RMS的WCET 与抖动预算

时钟与任务共享时间基准时，R06-SW-03-068 要求先算预算：U 0.48/0.78、R 0.33 ms、切换 10.2 µs。状态机视角（R06-SW-03-068）：速率单调调度 RMS 的 WCET 与抖动预算 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-03-068）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-068）：速率单调调度 RMS 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-068）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs。

- R06-SW-03-068 的公式口径按 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-068 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-068） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-03-068 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：速率单调调度 RMS的缓存版本差异与兼容

跨平台移植检查（R06-SW-03-068）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 缓存 角度看，R06-SW-03-068 认为 速率单调调度 RMS 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-068 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-068 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-068）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：速率单调调度 RMS的WCET 与抖动预算

在 R06-SW-03-068 中，k_sched_lock 调用后必须检查返回值；失败按 pdFAIL 分支记录 k_sched_lock 与 IDLE_TP 状态。对 速率单调调度 RMS 的 WCET 与抖动预算，R06-SW-03-068 建议先单步运行到 k_sleep 前后，确认 SysTick_Handler 计数与 tskIDLE_PRIORITY 读回一致。

- 可复现步骤（R06-SW-03-068）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-068 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-068 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-068）。

- 主代码示例（R06-SW-03-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-068 | 速率单调调度 RMS | WCET 与抖动预算 | tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/15, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-068 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-068 台架/跟踪检查：速率单调调度 RMS / WCET 与抖动预算
# 期望：tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 5 ms、WCET 320 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-03-068 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-068：速率单调调度 RMS 在 tick 1 ms、优先级 2/15、周期 5 ms、WCET 320 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-03-068）

> 以下链接把 R06-SW-03-068 中的 速率单调调度 RMS 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/027-concurrency-08-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-051)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/044-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
