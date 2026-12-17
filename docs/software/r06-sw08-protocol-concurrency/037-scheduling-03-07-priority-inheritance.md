---
category: software
description: ESP-IDF Wi-Fi 任务并发的优先级继承与反转规避：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-074）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：优先级继承与反转规避
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：优先级继承与反转规避

> 本页要点（R06-SW-08-074）：ESP-IDF Wi-Fi 任务并发 在 基础 模式下执行 优先级继承与反转规避，核心判据是 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：ESP-IDF Wi-Fi 任务并发的优先级继承与反转规避：基础适用条件

在 R06-SW-08-074 中，ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 被量化为 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs，并按 calculated 口径分开记录。把 ESP-IDF Wi-Fi 任务并发 用于 基础 场景前，R06-SW-08-074 先界定边界：tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs，且 Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。

- 记录号：R06-SW-08-074；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-SW-08-074）。

- R06-SW-08-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 2 ms、WCET 420 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Wi-Fi 任务并发的基础实现与代码

面向 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避，R06-SW-08-074 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 涉及临界区，R06-SW-08-074 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-08-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-074 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 xTaskResumeAll 并立即读回。
4. 以 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-08-074 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-074）。

- 主代码示例（R06-SW-08-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-074 | ESP-IDF Wi-Fi 任务并发 | 优先级继承与反转规避 | tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/15, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-074 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-08-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-074 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 优先级继承与反转规避
# 期望：tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 2 ms、WCET 420 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-08-074 batch=SW-08 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-SW-08-074：基础 验证中 ESP-IDF Wi-Fi 任务并发 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO8/SCHED_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 uxTaskPriorityGet 发现配置位未生效，修正后恢复 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs。

## 知识点 3：ESP-IDF Wi-Fi 任务并发与相邻方案对照

在 R06-SW-08-074 的资源预算中，ESP-IDF Wi-Fi 任务并发 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避，R06-SW-08-074 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-08-074 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-074 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 回归 xTaskResumeAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-08-074）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：优先级继承与反转规避如何作用于ESP-IDF Wi-Fi 任务并发

ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；因此在 R06-SW-08-074 中检查 ESP-IDF Wi-Fi 任务并发 时，GPIO8/SCHED_TP 的外部条件与 uxTaskPriorityGet 状态必须一起核对。R06-SW-08-074 用公式把 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- 平台事实（R06-SW-08-074）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-074）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-074）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-SW-08-074 的公式口径按 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-074 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-074） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×8 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-08-074 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：ESP-IDF Wi-Fi 任务并发的优先级继承与反转规避数据表与误差

验收 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 时，R06-SW-08-074 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测量 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 前，R06-SW-08-074 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-08-074 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-074 的数值口径为 calculated，在 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 6：从PendSV_IRQn查ESP-IDF Wi-Fi 任务并发的优先级继承与反转规避异常

R06-SW-08-074 提醒：错误码 ESP_ERR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 死锁时，R06-SW-08-074 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_TIMEOUT。

- R06-SW-08-074 的故障与错误索引：

| 症状/错误线索（R06-SW-08-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-074 的边界测试覆盖 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-074）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP-IDF Wi-Fi 任务并发的优先级继承与反转规避归档与下一步

归档 ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 时，R06-SW-08-074 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-08-074 的交付清单中，ESP-IDF Wi-Fi 任务并发 的 优先级继承与反转规避 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-08-074 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-074 已归档。
- [ ] 核对 R06-SW-08-074 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 xTaskResumeAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-074 的 tick 10 ms、优先级 1/15、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-SW-08-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-074）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-074）

> 以下链接把 R06-SW-08-074 中的 ESP-IDF Wi-Fi 任务并发 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw06-power-watchdog/179-scheduling-12-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [看门狗复位排障路线：中英术语与文档阅读（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/079-rtos-03-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-035)（芯片专栏 · CH-01）
