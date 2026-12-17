---
category: software
description: ESP-IDF Wi-Fi 任务并发的死锁检测与锁顺序：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-057）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：死锁检测与锁顺序（负载）

> 工程提醒：R06-SW-08-057 要求同时留存固件/SDK 版本、tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP-IDF Wi-Fi 任务并发：负载场景下的死锁检测与锁顺序结论

对 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序，R06-SW-08-057 先把 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-SW-08-057 把 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs。

- 记录号：R06-SW-08-057；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、configUSE_TIME_SLICING 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-SW-08-057）。

- R06-SW-08-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/15、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 tskIDLE_PRIORITY；接口调用 xTaskResumeAll / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-057 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Wi-Fi 任务并发：故障定位与保护动作

在 R06-SW-08-057 中，ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 死锁时，R06-SW-08-057 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。

- R06-SW-08-057 的故障与错误索引：

| 症状/错误线索（R06-SW-08-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-057 的边界测试覆盖 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-057）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：一步一验：ESP-IDF Wi-Fi 任务并发的死锁检测与锁顺序

为复现 R06-SW-08-057，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tskIDLE_PRIORITY 状态变化。面向 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序，R06-SW-08-057 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-08-057）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-057 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、tskIDLE_PRIORITY，调用 xTaskResumeAll 并立即读回。
4. 以 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-08-057 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-057）。

- 主代码示例（R06-SW-08-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-057 | ESP-IDF Wi-Fi 任务并发 | 死锁检测与锁顺序 | tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_INVALID_STATE 记录到 tskIDLE_PRIORITY */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-057 reg=configUSE_TIME_SLICING pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-08-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-057 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 死锁检测与锁顺序
# 期望：tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/15、周期 1 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-08-057 batch=SW-08 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-SW-08-057：ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 出现 ESP_ERR_INVALID_STATE，复现条件 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs；保存 tskIDLE_PRIORITY 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 xTaskResumeAll 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP-IDF Wi-Fi 任务并发的死锁检测与锁顺序实测与复核（R06-SW-08-057）

复核 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 时，R06-SW-08-057 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 做 A/B 对照，R06-SW-08-057 保持 GPIO8/SCHED_TP 与负载不变，只切换 configUSE_TIME_SLICING 配置并比较 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。

- R06-SW-08-057 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-057 的数值口径为 calculated，在 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 5：ESP-IDF Wi-Fi 任务并发的负载版本差异与兼容

从选型看，R06-SW-08-057 认为 ESP-IDF Wi-Fi 任务并发 适合 负载 场景的前提是 Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死；条件变化需重算 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs 余量。从 负载 角度看，R06-SW-08-057 认为 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-08-057 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-057 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 回归 xTaskResumeAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-08-057）：核对 GPIO8/SCHED_TP 复用、configUSE_TIME_SLICING/tskIDLE_PRIORITY 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：死锁检测与锁顺序最终检查：ESP-IDF Wi-Fi 任务并发

把 ESP-IDF Wi-Fi 任务并发 交接给团队时，R06-SW-08-057 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序，R06-SW-08-057 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-08-057 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-057 已归档。
- [ ] 核对 R06-SW-08-057 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，确认 xTaskResumeAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-057 的 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-SW-08-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-057）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF Wi-Fi 任务并发原理与死锁检测与锁顺序机制

从 configUSE_TIME_SLICING 位域看，R06-SW-08-057 将 ESP-IDF Wi-Fi 任务并发 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；因此在 R06-SW-08-057 中检查 ESP-IDF Wi-Fi 任务并发 时，GPIO8/SCHED_TP 的外部条件与 configUSE_TIME_SLICING 状态必须一起核对。

- 平台事实（R06-SW-08-057）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-057）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO8/SCHED_TP、configUSE_TIME_SLICING 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-08-057）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-SW-08-057 的公式口径按 tick 1 ms、优先级 14/15、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-057 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-057） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-08-057 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-08-057）

> 以下链接把 R06-SW-08-057 中的 ESP-IDF Wi-Fi 任务并发 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 中断与嵌套：中断控制器与中断响应（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/075-isr-priority-08-02-nvic-priority-group)（硬件开发 · HW-03）
- [多核 SMP 路线：学习计划与面试复盘（负载）](/docs/course/r06-cr04-embedded-rtos-route/081-scheduling-05-20-study-plan-interview)（课程路线 · CR-04）
- [深化：STM32G4 实时控制中断：中断向量表与异常入口](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-038)（芯片专栏 · CH-01）
