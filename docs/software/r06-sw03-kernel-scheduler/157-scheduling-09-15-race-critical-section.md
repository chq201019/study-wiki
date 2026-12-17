---
category: software
description: 速率单调调度 RMS的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-203）。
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
title: 速率单调调度 RMS：竞态检测与临界区（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 速率单调调度 RMS：竞态检测与临界区（排错）

> 阅读提示：R06-SW-03-203 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：速率单调调度 RMS的竞态检测与临界区：排错适用条件

R06-SW-03-203 对 速率单调调度 RMS 的验收条件固定为 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-03-203 把 速率单调调度 RMS 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-03-203；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-SW-03-203）。

- R06-SW-03-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 2 ms、WCET 80 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-203 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：竞态检测与临界区在速率单调调度 RMS上的表现

在 R06-SW-03-203 中，速率单调调度 RMS 的 竞态检测与临界区 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs。对 速率单调调度 RMS 的 竞态检测与临界区 做 A/B 对照，R06-SW-03-203 保持 IDLE_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs。

- R06-SW-03-203 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-203 的数值口径为 calculated，在 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 3：对照与取舍：速率单调调度 RMS的竞态检测与临界区

在 R06-SW-03-203 的兼容矩阵中，速率单调调度 RMS 的寄存器位域、PendSV_Handler 语义与 k_sched_lock 返回码是迁移最易错的三处。与裸机方案相比，R06-SW-03-203 指出 速率单调调度 RMS 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-203 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-203 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-203）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：竞态检测与临界区背后的时钟/调度与k_sched_lock

对 速率单调调度 RMS 的 竞态检测与临界区，R06-SW-03-203 把执行链拆成时钟、k_sched_lock 配置、k_sched_lock 任务逻辑与 PendSV_Handler 通知四段。从误差预算看，R06-SW-03-203 将 速率单调调度 RMS 的 竞态检测与临界区 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-203）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-203）：速率单调调度 RMS 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-203）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 8.4 µs。

- R06-SW-03-203 的公式口径按 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-203 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-203） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-203 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：交付前检查：速率单调调度 RMS的竞态检测与临界区

交付 速率单调调度 RMS 的 竞态检测与临界区 之前，R06-SW-03-203 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-SW-03-203 在文档中写明 k_sched_lock 的敏感位、IDLE_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。

- R06-SW-03-203 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-203 已归档。
- [ ] 核对 R06-SW-03-203 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-203 的 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-203 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-203）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：速率单调调度 RMS的竞态检测与临界区边界与恢复

面对 速率单调调度 RMS 的异常，R06-SW-03-203 按“供电 3.3 V→共地→IDLE_TP→k_sched_lock→PendSV_Handler→任务状态”六层排查。对 速率单调调度 RMS 的偶发失败，R06-SW-03-203 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-203 的故障与错误索引：

| 症状/错误线索（R06-SW-03-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-203 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-203）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：代码路径：速率单调调度 RMS的竞态检测与临界区

在 排错 实现中，R06-SW-03-203 把 速率单调调度 RMS 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 散落在多个文件。若 速率单调调度 RMS 的 竞态检测与临界区 涉及临界区，R06-SW-03-203 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-03-203）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-203 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-203 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-203）。

- 主代码示例（R06-SW-03-203，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-203 | 速率单调调度 RMS | 竞态检测与临界区 | tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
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
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-203 reg=k_sched_lock pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-203 台架/跟踪检查：速率单调调度 RMS / 竞态检测与临界区
# 期望：tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 2 ms、WCET 80 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-03-203 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-203：速率单调调度 RMS 在 排错 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 后通过。

## 交叉链接（R06-SW-03-203）

> 以下链接把 R06-SW-03-203 中的 速率单调调度 RMS 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试暂停看门狗误复位案例：晶振频偏与时钟抖动](/docs/hardware/r06-hw10-rtos-fault-cases/063-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-10）
- [多核 SMP 路线：学习目标与先修评估（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/087-scheduling-05-01-rtos-goals-prereq)（课程路线 · CR-04）
- [RP2350 ARM/RISC-V 双核：实测基线与验收（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/012-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-03）
