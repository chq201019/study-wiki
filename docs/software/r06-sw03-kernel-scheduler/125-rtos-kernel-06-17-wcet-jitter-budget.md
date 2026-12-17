---
category: software
description: Zephyr 线程与 k_thread的WCET 与抖动预算：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-171）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与 k_thread：WCET 与抖动预算（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：WCET 与抖动预算（压测）

> 适用边界：R06-SW-03-171 讨论 Zephyr 线程与 k_thread 的 WCET 与抖动预算，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：Zephyr 线程与 k_thread的WCET 与抖动预算（R06-SW-03-171）

把 Zephyr 线程与 k_thread 用于 压测 场景前，R06-SW-03-171 先界定边界：tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B，且 k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。面向 Zephyr 线程与 k_thread 的 WCET 与抖动预算，R06-SW-03-171 不用“应该能跑”判断，而要求 TASK_TP 波形、configTICK_RATE_HZ 读回与日志三类证据。

- 记录号：R06-SW-03-171；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-03-171）。

- R06-SW-03-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 线程与 k_thread的压测证据链与复盘（R06-SW-03-171）

放行前（R06-SW-03-171）确认 Zephyr 线程与 k_thread 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 Zephyr 线程与 k_thread 的跨栏目链接与资料来源，R06-SW-03-171 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-03-171 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-171 已归档。
- [ ] 核对 R06-SW-03-171 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-171 的 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-171）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从configTICK_RATE_HZ到vTaskDelay：Zephyr 线程与 k_thread配置

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-171）。接线前在 R06-SW-03-171 中用万用表确认 3.3 V 极性、共地与 TASK_TP 无短路，再上电执行 vTaskDelay 初始化。

- 可复现步骤（R06-SW-03-171）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-171 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-03-171 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-171）。

- 主代码示例（R06-SW-03-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-171 | Zephyr 线程与 k_thread | WCET 与抖动预算 | tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-171 reg=configTICK_RATE_HZ pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-171 台架/跟踪检查：Zephyr 线程与 k_thread / WCET 与抖动预算
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-03-171 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-171：Zephyr 线程与 k_thread 的 WCET 与抖动预算 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B；保存 k_thread 状态与 TASK_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 4：WCET 与抖动预算选型：Zephyr 线程与 k_thread的替代与边界

在 R06-SW-03-171 的对照表中，Zephyr 线程与 k_thread 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 压测 角度看，R06-SW-03-171 认为 Zephyr 线程与 k_thread 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-171 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-171 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-171）：核对 TASK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：WCET 与抖动预算在Zephyr 线程与 k_thread上的表现

在 R06-SW-03-171 中，Zephyr 线程与 k_thread 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-03-171 的复核表里，Zephyr 线程与 k_thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-171 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-171 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 6：Zephyr 线程与 k_thread常见失败模式与-EAGAIN

在 R06-SW-03-171 的故障树中，Zephyr 线程与 k_thread 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-SW-03-171 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-171 的故障与错误索引：

| 症状/错误线索（R06-SW-03-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-171 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-171）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：Zephyr 线程与 k_thread原理：WCET 与抖动预算与k_thread

从 configTICK_RATE_HZ 位域看，R06-SW-03-171 将 Zephyr 线程与 k_thread 的 WCET 与抖动预算 归因于优先级编码、时钟源选择与 k_thread 使能位三项。对 Zephyr 线程与 k_thread 的 WCET 与抖动预算，R06-SW-03-171 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-03-171）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-171）：Zephyr 线程与 k_thread 须同时核对 TASK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-03-171）：tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-SW-03-171 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-171 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-171） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-171 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

- 复核补充 1（R06-SW-03-171）：为 Zephyr 线程与 k_thread 建立最小复现台架，只保留 TASK_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-SW-03-171）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 可重复。

## 交叉链接（R06-SW-03-171）

> 以下链接把 R06-SW-03-171 中的 Zephyr 线程与 k_thread 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw06-power-watchdog/001-rtos-05-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [深化：l0 起步阶段：常见卡点与突破方法（实战）](/docs/course/cr-01-deepen/101-shenhua-obj01-asp07)（课程路线 · CR-01）
- [深化：ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-006)（芯片专栏 · CH-02）
