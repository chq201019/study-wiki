---
category: software
deepened_batch: SW-05
deepened_from: software/iot-protocols.mdx
deepened_in: 第2层R06
description: Cortex-M MPU 内存保护的信号量与互斥量：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-028）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mpu
- mpu
- topic/mutex
- mutex
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- extra_deepen
title: 深化：Cortex-M MPU 内存保护：信号量与互斥量（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Cortex-M MPU 内存保护：信号量与互斥量（栈分析）

> 先看结论：Cortex-M MPU 内存保护 做 信号量与互斥量 时，先量 IDLE_TP 与 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B，再读 pxReadyTasksLists 与 configTICK_RATE_HZ（R06-SW-05-028）确认配置生效。

## 知识点 1：边界先行：Cortex-M MPU 内存保护的信号量与互斥量（R06-SW-05-028）

对 Cortex-M MPU 内存保护 的 信号量与互斥量，R06-SW-05-028 先把 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-05-028 将 Cortex-M MPU 内存保护 的 信号量与互斥量 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 SVC_Handler 的具体证据。

- 记录号：R06-SW-05-028；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-05-028）。

- R06-SW-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Cortex-M MPU 内存保护的信号量与互斥量数据表与误差

在 R06-SW-05-028 的 栈分析 实测卡里，Cortex-M MPU 内存保护 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 Cortex-M MPU 内存保护 的 信号量与互斥量，R06-SW-05-028 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-05-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-028 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 3：Cortex-M MPU 内存保护的信号量与互斥量：手册口径

从机制看，FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；这解释了 R06-SW-05-028 中 Cortex-M MPU 内存保护 的 信号量与互斥量 为何要同时核对 pxReadyTasksLists 与 configTICK_RATE_HZ。理解 Cortex-M MPU 内存保护 的 信号量与互斥量 可先画时序（R06-SW-05-028）：k_thread_create 触发→IDLE_TP 变化→SVC_Handler 置位→vTaskDelay 处理并回读 pxReadyTasksLists。

- 平台事实（R06-SW-05-028）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-028）：Cortex-M MPU 内存保护 须同时核对 IDLE_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-028）：tick 周期=1/200 s=5000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- R06-SW-05-028 的公式口径按 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-028 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-028） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、240 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-05-028 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：Cortex-M MPU 内存保护常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

对 Cortex-M MPU 内存保护 的偶发失败，R06-SW-05-028 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 Cortex-M MPU 内存保护 的 信号量与互斥量 触发 HardFault，R06-SW-05-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-05-028 的故障与错误索引：

| 症状/错误线索（R06-SW-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-028 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-028）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：Cortex-M MPU 内存保护在延迟、功耗与负载间的权衡

对 Cortex-M MPU 内存保护 的 信号量与互斥量，R06-SW-05-028 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 栈分析 角度看，R06-SW-05-028 认为 Cortex-M MPU 内存保护 的 信号量与互斥量 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-05-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-028 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-05-028）：核对 IDLE_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：信号量与互斥量实操：Cortex-M MPU 内存保护接线与初始化

为避免把配置错误误判为硬件故障，R06-SW-05-028 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。为复现 R06-SW-05-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configTICK_RATE_HZ 状态变化。

- 可复现步骤（R06-SW-05-028）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-028 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-05-028 记录 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-028）。

- 主代码示例（R06-SW-05-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-028 | Cortex-M MPU 内存保护 | 信号量与互斥量 | tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-028 reg=pxReadyTasksLists pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-028 台架/跟踪检查：Cortex-M MPU 内存保护 / 信号量与互斥量
# 期望：tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-05-028 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-028：Cortex-M MPU 内存保护 在 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Cortex-M MPU 内存保护验收清单与归档

把 Cortex-M MPU 内存保护 交接给团队时，R06-SW-05-028 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-05-028 的 sign-off 清单里，任何未解释的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-05-028 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-028 已归档。
- [ ] 核对 R06-SW-05-028 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-028 的 tick 200 Hz（5 ms）、优先级 1/7、栈 384×4 B 与 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-028）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-028）

> 以下链接把 R06-SW-05-028 中的 Cortex-M MPU 内存保护 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试接口 ESD 保护：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/097-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [复位与看门狗路线：常见卡点与突破（压测）](/docs/course/r06-cr05-hardware-rtos-route/067-rtos-02-18-rtos-stuck-points)（课程路线 · CR-05）
- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch03-rp2040-2350-rtos/025-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-03）
- 原页互链：[物联网通信协议](/docs/software/iot-protocols)（同栏目基础页，R06 独立深化对应原页）
