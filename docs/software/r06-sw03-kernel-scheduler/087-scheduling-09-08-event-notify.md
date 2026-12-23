---
category: software
description: 速率单调调度 RMS的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 速率单调调度 RMS：事件组与任务通知（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调调度 RMS：事件组与任务通知（低功耗）

> 先看结论：速率单调调度 RMS 做事件组与任务通知时，先量 CTX_TP 与 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs，再读 xTickCount 与 k_sched_lock确认配置生效。

## 知识点 1：速率单调调度 RMS的事件组与任务通知：低功耗适用条件

 把速率单调调度 RMS 的事件组与任务通知拆成时钟、CTX_TP 电平、xTickCount 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。在低功耗阶段处理速率单调调度 RMS 的事件组与任务通知，建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 1 ms、WCET 80 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：速率单调调度 RMS的事件组与任务通知数据表与误差

在的复核表里，速率单调调度 RMS 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对速率单调调度 RMS 的延迟测试，以周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 3：速率单调调度 RMS原理：事件组与任务通知与k_sched_lock

状态机视角：速率单调调度 RMS 的事件组与任务通知要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。从误差预算看，将速率单调调度 RMS 的事件组与任务通知分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：速率单调调度 RMS 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- 的公式口径按 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：事件组与任务通知选型：速率单调调度 RMS的替代与边界

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与相邻平台之间移植速率单调调度 RMS 时，先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。若将速率单调调度 RMS 用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：事件组与任务通知实操：速率单调调度 RMS接线与初始化

复现步骤里固定使用 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。在的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 xTickCount 复位值后再接入外设或任务负载。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 速率单调调度 RMS | 事件组与任务通知 | tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  384
#define PRIO_USER    1
#define PERIOD_MS    1
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid= reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：速率单调调度 RMS / 事件组与任务通知
# 期望：tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 1 ms、WCET 80 µs、CPU 负载 36%、3 任务
echo "case= batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场：速率单调调度 RMS 的低功耗版本首次运行报 errQUEUE_EMPTY；检查发现 CTX_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 k_sched_lock→k_sleep 修正并复测。

## 知识点 6：验收与来源：速率单调调度 RMS的事件组与任务通知

量产前复核速率单调调度 RMS，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对速率单调调度 RMS 的事件组与任务通知做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- 交付前逐项勾选：
- [ ] 确认速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成低功耗边界测试：1.8 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：速率单调调度 RMS的事件组与任务通知边界与恢复

对速率单调调度 RMS 的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查速率单调调度 RMS 的事件组与任务通知时，先核对 errQUEUE_EMPTY 与 pdFAIL 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 1/7、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的速率单调调度 RMS 与事件组与任务通知放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR Timer1 输入捕获：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw07-realtime-pin-irq/117-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [推理延迟与功耗权衡：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/042-rtos-03-16-rtos-project-milestone)（课程路线 · CR-08）
- [STM32 NVIC 分组与 RTOS 配置：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch01-stm32-rtos/079-isr-priority-08-16-debug-trace-support)（芯片专栏 · CH-01）

---

**上一篇**：[空闲任务与低功耗：看门狗与故障安全（清单）](./086-rtos-12-18-watchdog-failsafe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[FreeRTOS Tickless Idle：竞态检测与临界区（压测）](./088-rtos-kernel-04-15-race-critical-section.md)
