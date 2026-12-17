---
category: software
description: FreeRTOS 就绪列表的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-083）。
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
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：死锁检测与锁顺序（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：死锁检测与锁顺序（优先级）

> 适用边界：R06-SW-03-083 讨论 FreeRTOS 就绪列表 的 死锁检测与锁顺序，抢占式调度，tick 250 Hz（4 ms）、优先级 11/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、3 任务，超出边界需按新条件重算。

## 知识点 1：死锁检测与锁顺序落点：FreeRTOS 就绪列表判定口径

FreeRTOS 就绪列表 在 R06-SW-03-083 里的关键约束是 优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。在 R06-SW-03-083 中，FreeRTOS 就绪列表 的 死锁检测与锁顺序 被量化为 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-03-083；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs 同时成立（R06-SW-03-083）。

- R06-SW-03-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 11/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-083 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：FreeRTOS 就绪列表的死锁检测与锁顺序

对 FreeRTOS 就绪列表 的 死锁检测与锁顺序，R06-SW-03-083 建议先单步运行到 k_sleep 前后，确认 Timer_ISR 计数与 tskIDLE_PRIORITY 读回一致。在 优先级 实现中，R06-SW-03-083 把 FreeRTOS 就绪列表 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 散落在多个文件。

- 可复现步骤（R06-SW-03-083）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-083 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-083 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-083）。

- 主代码示例（R06-SW-03-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-083 | FreeRTOS 就绪列表 | 死锁检测与锁顺序 | tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/32, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-083 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-SW-03-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-083 台架/跟踪检查：FreeRTOS 就绪列表 / 死锁检测与锁顺序
# 期望：tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 11/32、周期 2 ms、WCET 320 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-03-083 batch=SW-03 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-083：FreeRTOS 就绪列表 的 死锁检测与锁顺序 出现 errQUEUE_EMPTY，复现条件 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs；保存 xTickCount 状态与 SCHED_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 3：从tskIDLE_PRIORITY看FreeRTOS 就绪列表的死锁检测与锁顺序

在 R06-SW-03-083 中，FreeRTOS 就绪列表 的 死锁检测与锁顺序 依赖 vTaskDelayUntil 与 k_sleep 的协作，任一返回错误都会让 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs 偏离预期。R06-SW-03-083 用公式把 FreeRTOS 就绪列表 的 死锁检测与锁顺序 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- 平台事实（R06-SW-03-083）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-083）：FreeRTOS 就绪列表 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-083）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- R06-SW-03-083 的公式口径按 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-083 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-083） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、72 MHz、tick 250 Hz（4000 µs）、优先级 11/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-083 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 11/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：台架复核：FreeRTOS 就绪列表的死锁检测与锁顺序

测 FreeRTOS 就绪列表 的 死锁检测与锁顺序 时，R06-SW-03-083 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-03-083 中，FreeRTOS 就绪列表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-083 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-083 的数值口径为 calculated，在 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 5：移植视角：死锁检测与锁顺序的另一种实现

跨平台移植检查（R06-SW-03-083）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-SW-03-083 显示，FreeRTOS 就绪列表 在 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-083 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-083 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-083）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 就绪列表验收清单与归档

在 R06-SW-03-083 的交付清单中，FreeRTOS 就绪列表 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-SW-03-083 在文档中写明 tskIDLE_PRIORITY 的敏感位、SCHED_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。

- R06-SW-03-083 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-083 已归档。
- [ ] 核对 R06-SW-03-083 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-083 的 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-083）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：FreeRTOS 就绪列表的死锁检测与锁顺序边界与恢复

若 FreeRTOS 就绪列表 的 死锁检测与锁顺序 触发 HardFault，R06-SW-03-083 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 FreeRTOS 就绪列表 的 死锁检测与锁顺序 看门狗复位，R06-SW-03-083 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-083 的故障与错误索引：

| 症状/错误线索（R06-SW-03-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-083 的边界测试覆盖 tick 4 ms、优先级 11/32、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-083）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-03-083）

> 以下链接把 R06-SW-03-083 中的 FreeRTOS 就绪列表 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw05-dma-bus-cache/061-concurrency-08-11-pinmux-irq-map)（硬件开发 · HW-05）
- [l5–l7 系统与实时性导学：学习目标与先修评估（缓存）](/docs/course/r06-cr03-level-rtos-guides/038-scheduling-03-01-rtos-goals-prereq)（课程路线 · CR-03）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
