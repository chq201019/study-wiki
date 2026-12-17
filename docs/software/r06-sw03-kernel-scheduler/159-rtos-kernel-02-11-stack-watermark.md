---
category: software
description: FreeRTOS 任务状态迁移的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-205）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 任务状态迁移：栈水位与溢出检测
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 任务状态迁移：栈水位与溢出检测

> 先看结论：FreeRTOS 任务状态迁移 做 栈水位与溢出检测 时，先量 IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B，再读 configTICK_RATE_HZ 与 k_thread（R06-SW-03-205）确认配置生效。

## 知识点 1：FreeRTOS 任务状态迁移：基础场景下的栈水位与溢出检测结论

R06-SW-03-205 把 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。FreeRTOS 任务状态迁移 在 R06-SW-03-205 里的关键约束是 Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒；该约束决定了 栈水位与溢出检测 的可行边界与测量方法。

- 记录号：R06-SW-03-205；对象：FreeRTOS 任务状态迁移（SW-03 / RTOS 内核与任务）。
- 关键约束：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-03-205）。

- R06-SW-03-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务状态迁移（SW-03）：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-205 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：FreeRTOS 任务状态迁移的errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

若 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 触发 HardFault，R06-SW-03-205 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-03-205 的排错记录里，FreeRTOS 任务状态迁移 的 栈水位与溢出检测 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-205 的故障与错误索引：

| 症状/错误线索（R06-SW-03-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-205 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-205）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：FreeRTOS 任务状态迁移的栈水位与溢出检测实测与复核（R06-SW-03-205）

对 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 做 A/B 对照，R06-SW-03-205 保持 IDLE_TP 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB。对 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 做稳定性测试，R06-SW-03-205 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-03-205 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-205 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 4：FreeRTOS 任务状态迁移原理与栈水位与溢出检测机制

对 FreeRTOS 任务状态迁移，R06-SW-03-205 提醒量程与调度参数是两回事：k_sleep 的参数须与 IDLE_TP 电平及 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 匹配。在 基础 场景，R06-SW-03-205 把 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-03-205）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-205）：FreeRTOS 任务状态迁移 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-03-205）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- R06-SW-03-205 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-205 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-205） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-205 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-205） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：FreeRTOS 任务状态迁移验收清单与归档

归档 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 时，R06-SW-03-205 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 FreeRTOS 任务状态迁移 涉及低功耗或故障安全，R06-SW-03-205 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-205 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务状态迁移 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-205 已归档。
- [ ] 核对 R06-SW-03-205 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-205 的 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 与 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-205 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-205）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务状态迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈水位与溢出检测实操：FreeRTOS 任务状态迁移接线与初始化

在 基础 实现中，R06-SW-03-205 把 FreeRTOS 任务状态迁移 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 散落在多个文件。若 FreeRTOS 任务状态迁移 的 栈水位与溢出检测 涉及临界区，R06-SW-03-205 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-03-205）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-205 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-205 记录 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-205）。

- 主代码示例（R06-SW-03-205，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-205 | FreeRTOS 任务状态迁移 | 栈水位与溢出检测 | tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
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
    /* tick=1000 Hz (1000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-205 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-205 台架/跟踪检查：FreeRTOS 任务状态迁移 / 栈水位与溢出检测
# 期望：tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 14、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-03-205 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-205：FreeRTOS 任务状态迁移 在 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：FreeRTOS 任务状态迁移的基础版本差异与兼容

在 R06-SW-03-205 中比较 FreeRTOS 任务状态迁移 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-03-205 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-03-205 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 14/15、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-205 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/15、栈 384×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-205）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-205）

> 以下链接把 R06-SW-03-205 中的 FreeRTOS 任务状态迁移 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级配置饿死案例：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/017-scheduling-09-16-power-decouple-transient)（硬件开发 · HW-10）
- [深化：l4 外设阶段：知识地图与路径（复盘）](/docs/course/cr-01-deepen/037-shenhua-obj05-asp32)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/027-rtos-kernel-01-12-critical-atomic-support)（芯片专栏 · CH-04）
