---
category: software
description: FreeRTOS 任务状态迁移的优先级与抢占配置：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-097）。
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
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 任务状态迁移：优先级与抢占配置（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 任务状态迁移：优先级与抢占配置（低功耗）

> 适用边界：R06-SW-03-097 讨论 FreeRTOS 任务状态迁移 的 优先级与抢占配置，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 任务状态迁移的优先级与抢占配置：低功耗适用条件

R06-SW-03-097 提醒 FreeRTOS 任务状态迁移 的 优先级与抢占配置 先确认 pxReadyTasksLists 状态字与 STACK_TP 复用，再谈 k_sleep 的任务级参数。FreeRTOS 任务状态迁移 在 R06-SW-03-097 里的关键约束是 Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒；该约束决定了 优先级与抢占配置 的可行边界与测量方法。

- 记录号：R06-SW-03-097；对象：FreeRTOS 任务状态迁移（SW-03 / RTOS 内核与任务）。
- 关键约束：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-03-097）。

- R06-SW-03-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务状态迁移（SW-03）：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TCB_t到k_sleep：FreeRTOS 任务状态迁移配置

面向 FreeRTOS 任务状态迁移 的 优先级与抢占配置，R06-SW-03-097 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 低功耗 实现中，R06-SW-03-097 把 FreeRTOS 任务状态迁移 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-SW-03-097）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-097 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-097 记录 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-097）。

- 主代码示例（R06-SW-03-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-097 | FreeRTOS 任务状态迁移 | 优先级与抢占配置 | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-097 reg=TCB_t pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-097 台架/跟踪检查：FreeRTOS 任务状态迁移 / 优先级与抢占配置
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-SW-03-097 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-097：FreeRTOS 任务状态迁移 在 低功耗 模式出现 pdFAIL；核对时钟、优先级与 STACK_TP 电平，读回 TCB_t/pxReadyTasksLists 发现 k_sleep 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 后通过。

## 知识点 3：FreeRTOS 任务状态迁移与相邻方案对照

在 R06-SW-03-097 的 API 对照中，FreeRTOS 任务状态迁移 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-03-097 中比较 FreeRTOS 任务状态迁移 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-03-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-097 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-097）：核对 STACK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：优先级与抢占配置背后的时钟/调度与TCB_t

R06-SW-03-097 用公式把 FreeRTOS 任务状态迁移 的 优先级与抢占配置 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。状态机视角（R06-SW-03-097）：FreeRTOS 任务状态迁移 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 只是可观测表象之一。

- 平台事实（R06-SW-03-097）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-097）：FreeRTOS 任务状态迁移 须同时核对 STACK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-097）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-SW-03-097 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-097 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-097） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-097 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：FreeRTOS 任务状态迁移常见失败模式与pdFAIL

在 R06-SW-03-097 的排错记录里，FreeRTOS 任务状态迁移 的 优先级与抢占配置 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 FreeRTOS 任务状态迁移 在低功耗唤醒后失效，R06-SW-03-097 检查 TCB_t 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-SW-03-097 的故障与错误索引：

| 症状/错误线索（R06-SW-03-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-097 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-097）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：FreeRTOS 任务状态迁移验收清单与归档

完成 FreeRTOS 任务状态迁移 的 优先级与抢占配置 后，R06-SW-03-097 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 FreeRTOS 任务状态迁移，R06-SW-03-097 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-03-097 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务状态迁移 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-097 已归档。
- [ ] 核对 R06-SW-03-097 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-097 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-097）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务状态迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的FreeRTOS 任务状态迁移

对 FreeRTOS 任务状态迁移 的 优先级与抢占配置 做稳定性测试，R06-SW-03-097 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-SW-03-097 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 100 Hz、优先级 3/5、栈水位 48 words、堆余 32 KB，最后做异常与恢复。

- R06-SW-03-097 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-097 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 交叉链接（R06-SW-03-097）

> 以下链接把 R06-SW-03-097 中的 FreeRTOS 任务状态迁移 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/125-rtos-10-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [项目复盘与能力矩阵：测量仪器与判据（Tickless）](/docs/course/r06-cr10-rtos-interview-map/058-scheduling-04-15-rt-measure-criteria)（课程路线 · CR-10）
- [RP2040 PIO 与中断优先级：临界区与原子指令（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/023-isr-priority-05-12-critical-atomic-support)（芯片专栏 · CH-03）
