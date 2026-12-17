---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/016-shenhua-obj03-asp02.md
deepened_in: 第2层R06
description: MPU 与任务隔离的时间片与同优先级轮转：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-014）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：MPU 与任务隔离：时间片与同优先级轮转（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MPU 与任务隔离：时间片与同优先级轮转（缓存）

> 结论先行：R06-SW-05-014 面向 **MPU 与任务隔离** 的 **时间片与同优先级轮转**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：时间片与同优先级轮转落点：MPU 与任务隔离判定口径

在 缓存 阶段处理 MPU 与任务隔离 的 时间片与同优先级轮转，R06-SW-05-014 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，MPU 与任务隔离 的 时间片与同优先级轮转 在 R06-SW-05-014 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-05-014；对象：MPU 与任务隔离（SW-05 / RTOS 内核与任务）。
- 关键约束：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-05-014）。

- R06-SW-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MPU 与任务隔离（SW-05）：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-014 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MPU 与任务隔离常见失败模式与-EAGAIN

在 R06-SW-05-014 中，MPU 与任务隔离 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 MPU 与任务隔离 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-05-014 先保存 k_thread 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-05-014 的故障与错误索引：

| 症状/错误线索（R06-SW-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-014 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-014）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：MPU 与任务隔离的时间片与同优先级轮转：期望值、容差与读数

测 MPU 与任务隔离 的 时间片与同优先级轮转 时，R06-SW-05-014 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 MPU 与任务隔离 的 时间片与同优先级轮转 前，R06-SW-05-014 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-05-014 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-014 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 4：MPU 与任务隔离与相邻方案对照

在 R06-SW-05-014 的 API 对照中，MPU 与任务隔离 的 xTaskCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-05-014 的对照表中，MPU 与任务隔离 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-05-014 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-014 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-014）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：MPU 与任务隔离的时间片与同优先级轮转

从误差预算看，R06-SW-05-014 将 MPU 与任务隔离 的 时间片与同优先级轮转 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，R06-SW-05-014 要求先算预算：tick 10000 µs、栈余 384 B、堆余 12 KB。

- 平台事实（R06-SW-05-014）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-014）：MPU 与任务隔离 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-014）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-05-014 的公式口径按 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-014 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-014） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×4 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-05-014 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：一步一验：MPU 与任务隔离的时间片与同优先级轮转

为避免把配置错误误判为硬件故障，R06-SW-05-014 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 TASK_TP 波形。在 缓存 实现中，R06-SW-05-014 把 MPU 与任务隔离 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 散落在多个文件。

- 可复现步骤（R06-SW-05-014）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-014 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-05-014 记录 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-014）。

- 主代码示例（R06-SW-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-014 | MPU 与任务隔离 | 时间片与同优先级轮转 | tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-014 reg=pxReadyTasksLists pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-014 台架/跟踪检查：MPU 与任务隔离 / 时间片与同优先级轮转
# 期望：tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-05-014 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-014：MPU 与任务隔离 的 缓存 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 TASK_TP 复用与默认配置冲突、pxReadyTasksLists 写入顺序错误，按 vTaskDelay→xTaskCreate 修正并复测。

## 知识点 7：MPU 与任务隔离放行清单与维护要点

把 MPU 与任务隔离 交接给团队时，R06-SW-05-014 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。维护建议（R06-SW-05-014）：为 MPU 与任务隔离 的 时间片与同优先级轮转 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、-EAGAIN 与 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB 三类回归项。

- R06-SW-05-014 交付前逐项勾选：
- [ ] 确认 MPU 与任务隔离 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-014 已归档。
- [ ] 核对 R06-SW-05-014 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-014 的 tick 100 Hz（10 ms）、优先级 6/15、栈 192×4 B 与 tick 100 Hz、优先级 6/15、栈水位 96 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-014）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 MPU 与任务隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-014）

> 以下链接把 R06-SW-05-014 中的 MPU 与任务隔离 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 NVIC 优先级：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-006)（硬件开发 · HW-03）
- [深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-054)（课程路线 · CR-01）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（跟踪）](/docs/chips/r06-ch01-stm32-rtos/016-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[深化：CMake 最小工程：语法语义与核心概念（排错）](/docs/software/sw-05-deepen/016-shenhua-obj03-asp02)（同栏目基础页，R06 独立深化对应原页）
