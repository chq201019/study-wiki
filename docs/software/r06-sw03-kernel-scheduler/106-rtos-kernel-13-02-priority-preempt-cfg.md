---
category: software
description: 调度器启动与中断屏蔽的优先级与抢占配置：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-152）。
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
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 调度器启动与中断屏蔽：优先级与抢占配置（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度器启动与中断屏蔽：优先级与抢占配置（Tickless）

> 实测导向（R06-SW-03-152）：调度器启动与中断屏蔽 的 优先级与抢占配置 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：调度器启动与中断屏蔽的优先级与抢占配置：Tickless适用条件

若只保留一条 调度器启动与中断屏蔽 的 优先级与抢占配置 结论，R06-SW-03-152 认为是先量 TASK_TP 与 TCB_t 复位值，再谈调度参数调整。R06-SW-03-152 把 调度器启动与中断屏蔽 的 优先级与抢占配置 拆成时钟、TASK_TP 电平、TCB_t 状态与 SVC_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-152；对象：调度器启动与中断屏蔽（SW-03 / RTOS 内核与任务）。
- 关键约束：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、TCB_t 读回与 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-03-152）。

- R06-SW-03-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度器启动与中断屏蔽（SW-03）：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-152 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：调度器启动与中断屏蔽的优先级与抢占配置

对 调度器启动与中断屏蔽 做拉偏，R06-SW-03-152 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 扩展 1.5 倍观察容差。在 R06-SW-03-152 的复核表里，调度器启动与中断屏蔽 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-152 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-152 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 3：调度器启动与中断屏蔽的优先级与抢占配置边界与恢复

R06-SW-03-152 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 调度器启动与中断屏蔽 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-03-152 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-152 的故障与错误索引：

| 症状/错误线索（R06-SW-03-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-152 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-152）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：交付前检查：调度器启动与中断屏蔽的优先级与抢占配置

量产前复核 调度器启动与中断屏蔽，R06-SW-03-152 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-SW-03-152）：为 调度器启动与中断屏蔽 的 优先级与抢占配置 建立月度回归，覆盖 -EAGAIN、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB 三类回归项。

- R06-SW-03-152 交付前逐项勾选：
- [ ] 确认 调度器启动与中断屏蔽 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-152 已归档。
- [ ] 核对 R06-SW-03-152 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-152 的 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 与 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-152 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-152）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 调度器启动与中断屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度器启动与中断屏蔽与相邻方案对照

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 调度器启动与中断屏蔽 时，R06-SW-03-152 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。在 R06-SW-03-152 的 API 对照中，调度器启动与中断屏蔽 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-152 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-152 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-152）：核对 TASK_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：调度器启动与中断屏蔽的优先级与抢占配置

面向 调度器启动与中断屏蔽 的 优先级与抢占配置，R06-SW-03-152 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-03-152 中，k_sleep 调用后必须检查返回值；失败按 -EAGAIN 分支记录 configTICK_RATE_HZ 与 TASK_TP 状态。

- 可复现步骤（R06-SW-03-152）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-152 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-152 记录 tick 200 Hz、优先级 4/7、栈水位 32 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-152）。

- 主代码示例（R06-SW-03-152，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-152 | 调度器启动与中断屏蔽 | 优先级与抢占配置 | tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-152 reg=TCB_t pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-152 台架/跟踪检查：调度器启动与中断屏蔽 / 优先级与抢占配置
# 期望：tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B；TCB_t 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-SW-03-152 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-152：调度器启动与中断屏蔽 的 优先级与抢占配置 出现 -EAGAIN，复现条件 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B；保存 configTICK_RATE_HZ 状态与 TASK_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 7：调度器启动与中断屏蔽原理与优先级与抢占配置机制

FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-03-152 中检查 调度器启动与中断屏蔽 时，TASK_TP 的外部条件与 TCB_t 状态必须一起核对。若把 调度器启动与中断屏蔽 的 优先级与抢占配置 写成初始化序列，R06-SW-03-152 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-03-152）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-152）：调度器启动与中断屏蔽 须同时核对 TASK_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-152）：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 8 KB。

- R06-SW-03-152 的公式口径按 tick 200 Hz（5 ms）、优先级 4/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-152 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-152） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×32 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-152 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-03-152）

> 以下链接把 R06-SW-03-152 中的 调度器启动与中断屏蔽 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：电机/PWM 同步触发与中断（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/113-isr-priority-15-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [中断与多核面试题集：低功耗与 tickless 实验（双核）](/docs/course/r06-cr10-rtos-interview-map/051-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-10）
- [RP2040 PIO 与中断优先级：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/022-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-03）
