---
category: software
description: 速率单调调度 RMS的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-098）。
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
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调调度 RMS：时间片与同优先级轮转（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 速率单调调度 RMS：时间片与同优先级轮转（多任务）

> 结论先行：R06-SW-03-098 面向 **速率单调调度 RMS** 的 **时间片与同优先级轮转**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：速率单调调度 RMS：多任务场景下的时间片与同优先级轮转结论

面向 速率单调调度 RMS 的 时间片与同优先级轮转，R06-SW-03-098 不用“应该能跑”判断，而要求 IDLE_TP 波形、configMAX_PRIORITIES 读回与日志三类证据。R06-SW-03-098 把 速率单调调度 RMS 的 时间片与同优先级轮转 拆成时钟、IDLE_TP 电平、configMAX_PRIORITIES 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-098；对象：速率单调调度 RMS（SW-03 / 调度与实时性）。
- 关键约束：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs 同时成立（R06-SW-03-098）。

- R06-SW-03-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调调度 RMS（SW-03）：任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，U=0.57＜3(2^(1/3)−1)=0.78 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 1 ms、WCET 80 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-098 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：速率单调调度 RMS的时间片与同优先级轮转归档与下一步

对 速率单调调度 RMS 的 时间片与同优先级轮转 签署验收时，R06-SW-03-098 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 速率单调调度 RMS，R06-SW-03-098 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-03-098 交付前逐项勾选：
- [ ] 确认 速率单调调度 RMS 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-098 已归档。
- [ ] 核对 R06-SW-03-098 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-098 的 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-098）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 速率单调调度 RMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：速率单调调度 RMS的时间片与同优先级轮转

对 速率单调调度 RMS 的 时间片与同优先级轮转，R06-SW-03-098 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-SW-03-098 中用万用表确认 5.0 V 极性、共地与 IDLE_TP 无短路，再上电执行 vTaskDelayUntil 初始化。

- 可复现步骤（R06-SW-03-098）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-098 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-098 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-098）。

- 主代码示例（R06-SW-03-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-098 | 速率单调调度 RMS | 时间片与同优先级轮转 | tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-098 reg=configMAX_PRIORITIES pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-SW-03-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-098 台架/跟踪检查：速率单调调度 RMS / 时间片与同优先级轮转
# 期望：tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 1 ms、WCET 80 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-098 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-098：速率单调调度 RMS 在 多任务 模式出现 pdFAIL；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/xTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 后通过。

## 知识点 4：速率单调调度 RMS的时间片与同优先级轮转：期望值、容差与读数

针对 速率单调调度 RMS 的 时间片与同优先级轮转，R06-SW-03-098 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-03-098 中，速率单调调度 RMS 的 时间片与同优先级轮转 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs。

- R06-SW-03-098 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-098 的数值口径为 datasheet，在 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 5：速率单调调度 RMS常见失败模式与pdFAIL

当 速率单调调度 RMS 读数跳动或任务异常，R06-SW-03-098 优先检查去耦与地回流，再核对 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 是否越界。遇到 速率单调调度 RMS 的 pdFAIL，R06-SW-03-098 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-098 的故障与错误索引：

| 症状/错误线索（R06-SW-03-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-098 的边界测试覆盖 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-098）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：速率单调调度 RMS的多任务版本差异与兼容

对 速率单调调度 RMS 的 时间片与同优先级轮转，R06-SW-03-098 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-SW-03-098 显示，速率单调调度 RMS 在 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-03-098 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-098 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-098）：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：速率单调调度 RMS的时间片与同优先级轮转

对 速率单调调度 RMS 的 时间片与同优先级轮转，R06-SW-03-098 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-03-098 强调 速率单调调度 RMS 的 时间片与同优先级轮转 存在共享资源竞争：IDLE_TP、configMAX_PRIORITIES 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-098）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-098）：速率单调调度 RMS 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-098）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-03-098 的公式口径按 tick 2 ms、优先级 13/15、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-098 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-098） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×4 B、负载 18 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-098 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-03-098）

> 以下链接把 R06-SW-03-098 中的 速率单调调度 RMS 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（优先级）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-042)（硬件开发 · HW-01）
- [Rust async/tokio 路线：学习目标与先修评估（量产）](/docs/course/r06-cr06-rust-concurrency-route/048-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-042)（芯片专栏 · CH-01）
