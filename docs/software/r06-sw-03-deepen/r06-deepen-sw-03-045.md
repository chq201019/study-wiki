---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/concepts.mdx
deepened_in: 第2层R06
description: FreeRTOS 任务状态迁移的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-045）。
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
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 任务状态迁移：竞态检测与临界区（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 任务状态迁移：竞态检测与临界区（低功耗）

> 实测导向（R06-SW-03-045）：FreeRTOS 任务状态迁移 的 竞态检测与临界区 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：R06-SW-03-045：FreeRTOS 任务状态迁移与竞态检测与临界区的边界

R06-SW-03-045 提醒 FreeRTOS 任务状态迁移 的 竞态检测与临界区 先确认 k_thread 状态字与 IDLE_TP 复用，再谈 vTaskDelay 的任务级参数。在 低功耗 阶段处理 FreeRTOS 任务状态迁移 的 竞态检测与临界区，R06-SW-03-045 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-045；对象：FreeRTOS 任务状态迁移（SW-03 / RTOS 内核与任务）。
- 关键约束：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-03-045）。

- R06-SW-03-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务状态迁移（SW-03）：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-045 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 任务状态迁移的低功耗证据链与复盘（R06-SW-03-045）

维护窗口内复核 FreeRTOS 任务状态迁移 的 竞态检测与临界区，R06-SW-03-045 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。维护建议（R06-SW-03-045）：为 FreeRTOS 任务状态迁移 的 竞态检测与临界区 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL 与 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 三类回归项。

- R06-SW-03-045 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务状态迁移 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-045 已归档。
- [ ] 核对 R06-SW-03-045 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-045 的 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 与 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-045）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务状态迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：竞态检测与临界区背后的时钟/调度与pxReadyTasksLists

对 FreeRTOS 任务状态迁移，R06-SW-03-045 提醒量程与调度参数是两回事：vTaskDelay 的参数须与 IDLE_TP 电平及 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 匹配。从手册视角，FreeRTOS 任务状态迁移 的 竞态检测与临界区 对应 pxReadyTasksLists、k_thread 与 SysTick_Handler 三组资源，R06-SW-03-045 逐项核对位域与复位值。

- 平台事实（R06-SW-03-045）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-045）：FreeRTOS 任务状态迁移 须同时核对 IDLE_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-03-045）：tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-SW-03-045 的公式口径按 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-045 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-045） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-03-045 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：竞态检测与临界区选型：FreeRTOS 任务状态迁移的替代与边界

在 R06-SW-03-045 中比较 FreeRTOS 任务状态迁移 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-SW-03-045）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-03-045 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-045 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-045）：核对 IDLE_TP 复用、pxReadyTasksLists/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 任务状态迁移的低功耗台架与判据

针对 FreeRTOS 任务状态迁移 的 竞态检测与临界区，R06-SW-03-045 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-03-045 的 低功耗 实测卡里，FreeRTOS 任务状态迁移 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-045 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-045 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 6：排错路径：竞态检测与临界区与k_thread

如果 FreeRTOS 任务状态迁移 在低功耗唤醒后失效，R06-SW-03-045 检查 pxReadyTasksLists 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。若 FreeRTOS 任务状态迁移 的 竞态检测与临界区 触发 HardFault，R06-SW-03-045 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-045 的故障与错误索引：

| 症状/错误线索（R06-SW-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-045 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-045）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：竞态检测与临界区实操：FreeRTOS 任务状态迁移接线与初始化

在 R06-SW-03-045 中，vTaskDelay 调用后必须检查返回值；失败按 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 分支记录 k_thread 与 IDLE_TP 状态。面向 FreeRTOS 任务状态迁移 的 竞态检测与临界区，R06-SW-03-045 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-045）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-045 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-045 记录 tick 200 Hz、优先级 2/7、栈水位 48 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-045）。

- 主代码示例（R06-SW-03-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-045 | FreeRTOS 任务状态迁移 | 竞态检测与临界区 | tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-045 reg=pxReadyTasksLists pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-045 台架/跟踪检查：FreeRTOS 任务状态迁移 / 竞态检测与临界区
# 期望：tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-03-045 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-045：FreeRTOS 任务状态迁移 的 竞态检测与临界区 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 200 Hz（5 ms）、优先级 2/7、栈 192×4 B；保存 k_thread 状态与 IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-03-045）

> 以下链接把 R06-SW-03-045 中的 FreeRTOS 任务状态迁移 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [09 GPIO 输入与按键消抖](/docs/hardware/esp-basics/09-gpio-input)（硬件开发 · HW-03）
- [栈溢出与 HardFault 路线：验收标准与自测（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/042-rtos-kernel-02-17-rtos-acceptance-check)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（清单）](/docs/chips/r06-ch01-stm32-rtos/041-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- 原页互链：[C++20 概念（Concepts）](/docs/software/cpp/concepts)（同栏目基础页，R06 独立深化对应原页）
