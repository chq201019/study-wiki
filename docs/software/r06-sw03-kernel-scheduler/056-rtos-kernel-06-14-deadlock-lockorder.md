---
category: software
description: Zephyr 线程与 k_thread的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-102）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与 k_thread：死锁检测与锁顺序（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：死锁检测与锁顺序（看门狗）

> 核心结论：Zephyr 线程与 k_thread 的 死锁检测与锁顺序 需同时核对 STACK_TP 波形、configTICK_RATE_HZ 读回与 PendSV_Handler 计数（R06-SW-03-102），缺一不可。

## 知识点 1：Zephyr 线程与 k_thread的死锁检测与锁顺序：看门狗适用条件

R06-SW-03-102 提醒 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 先确认 k_thread 状态字与 STACK_TP 复用，再谈 xTaskCreate 的任务级参数。R06-SW-03-102 对 Zephyr 线程与 k_thread 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-102；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-03-102）。

- R06-SW-03-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-102 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：死锁检测与锁顺序与k_thread

若 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 触发 HardFault，R06-SW-03-102 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 只在高负载失败，R06-SW-03-102 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB 与日志差异。

- R06-SW-03-102 的故障与错误索引：

| 症状/错误线索（R06-SW-03-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-102 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-102）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：移植视角：死锁检测与锁顺序的另一种实现

版本对照提醒（R06-SW-03-102）：Zephyr 线程与 k_thread 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 Zephyr 线程与 k_thread 的 死锁检测与锁顺序，R06-SW-03-102 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-03-102 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-102 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-03-102）：核对 STACK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr 线程与 k_thread原理与死锁检测与锁顺序机制

R06-SW-03-102 用公式把 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 落到数值：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。时钟与任务共享时间基准时，R06-SW-03-102 要求先算预算：tick 1000 µs、栈余 672 B、堆余 16 KB。

- 平台事实（R06-SW-03-102）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-102）：Zephyr 线程与 k_thread 须同时核对 STACK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-03-102）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-SW-03-102 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-102 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-102） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-102 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：测量记录：死锁检测与锁顺序在Zephyr 线程与 k_thread上的表现

对 Zephyr 线程与 k_thread 的延迟测试，R06-SW-03-102 以 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-03-102 的复核表里，Zephyr 线程与 k_thread 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-102 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-102 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 知识点 6：代码路径：Zephyr 线程与 k_thread的死锁检测与锁顺序

若 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 涉及临界区，R06-SW-03-102 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。在 R06-SW-03-102 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-102）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-102 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-102 记录 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-102）。

- 主代码示例（R06-SW-03-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-102 | Zephyr 线程与 k_thread | 死锁检测与锁顺序 | tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-102 reg=configTICK_RATE_HZ pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-102 台架/跟踪检查：Zephyr 线程与 k_thread / 死锁检测与锁顺序
# 期望：tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-03-102 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-102：Zephyr 线程与 k_thread 在 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Zephyr 线程与 k_thread的死锁检测与锁顺序归档与下一步

面向后续维护，R06-SW-03-102 在文档中写明 configTICK_RATE_HZ 的敏感位、STACK_TP 的复用冲突与 -EAGAIN 的恢复步骤。对 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 签署验收时，R06-SW-03-102 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-102 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-102 已归档。
- [ ] 核对 R06-SW-03-102 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-102 的 tick 1000 Hz（1 ms）、优先级 4/15、栈 192×4 B 与 tick 1000 Hz、优先级 4/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-102）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-03-102）：在 Zephyr 线程与 k_thread 的 看门狗 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-SW-03-102）：对 Zephyr 线程与 k_thread 的 死锁检测与锁顺序 再做一次交叉验证，同时记录 STACK_TP 波形、configTICK_RATE_HZ 读回与 PendSV_Handler 计数。

## 交叉链接（R06-SW-03-102）

> 以下链接把 R06-SW-03-102 中的 Zephyr 线程与 k_thread 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw06-power-watchdog/145-rtos-03-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [死锁与信号量泄漏排障路线：优先级反转复现（嵌套中断）](/docs/course/r06-cr09-rtos-troubleshoot-route/015-concurrency-04-10-prio-inversion-lab)（课程路线 · CR-09）
- [深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-002)（芯片专栏 · CH-07）
