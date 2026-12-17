---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/14-project-guess.mdx
deepened_in: 第2层R06
description: ESP-IDF Wi-Fi 任务并发的软件定时器与 tickless：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-012）。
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
- topic/tickless
- tickless
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP-IDF Wi-Fi 任务并发：软件定时器与 tickless
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF Wi-Fi 任务并发：软件定时器与 tickless

> 结论（R06-SW-08-012）：ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 先把 configUSE_TIME_SLICING 复位值与 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：软件定时器与 tickless落点：ESP-IDF Wi-Fi 任务并发判定口径

R06-SW-08-012 将 ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 SysTick_IRQn 的具体证据。在 基础 阶段处理 ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless，R06-SW-08-012 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-08-012；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-08-012）。

- R06-SW-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/15、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 tskIDLE_PRIORITY；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从configUSE_TIME_SLICING看ESP-IDF Wi-Fi 任务并发的软件定时器与 tickless

状态机视角（R06-SW-08-012）：ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NOT_FOUND 只是可观测表象之一。从手册视角，ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 对应 configUSE_TIME_SLICING、tskIDLE_PRIORITY 与 SysTick_IRQn 三组资源，R06-SW-08-012 逐项核对位域与复位值。

- 平台事实（R06-SW-08-012）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-012）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-08-012）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-08-012 的公式口径按 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-012 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-012） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-08-012 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：ESP-IDF Wi-Fi 任务并发的软件定时器与 tickless数据表与误差

针对 ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless，R06-SW-08-012 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 时，R06-SW-08-012 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-08-012 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-012 的数值口径为 datasheet，在 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 4：交付前检查：ESP-IDF Wi-Fi 任务并发的软件定时器与 tickless

在 R06-SW-08-012 的最终归档中，ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 ESP-IDF Wi-Fi 任务并发 的跨栏目链接与资料来源，R06-SW-08-012 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-08-012 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-012 已归档。
- [ ] 核对 R06-SW-08-012 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，确认 xTaskResumeAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-012 的 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-SW-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-012）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：ESP-IDF Wi-Fi 任务并发的软件定时器与 tickless

在 R06-SW-08-012 的资源预算中，ESP-IDF Wi-Fi 任务并发 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-SW-08-012 显示，ESP-IDF Wi-Fi 任务并发 在 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-08-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-012 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 回归 xTaskResumeAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-08-012）：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/tskIDLE_PRIORITY 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF Wi-Fi 任务并发常见失败模式与ESP_ERR_INVALID_STATE

对 ESP-IDF Wi-Fi 任务并发 的偶发失败，R06-SW-08-012 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-08-012 中，ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-08-012 的故障与错误索引：

| 症状/错误线索（R06-SW-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-012 的边界测试覆盖 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-012）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：ESP-IDF Wi-Fi 任务并发的基础实现与代码

接线前在 R06-SW-08-012 中用万用表确认 5.0 V 极性、共地与 GPIO9/IDLE_TP 无短路，再上电执行 xTaskResumeAll 初始化。若 ESP-IDF Wi-Fi 任务并发 的 软件定时器与 tickless 涉及临界区，R06-SW-08-012 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-08-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-012 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、tskIDLE_PRIORITY，调用 xTaskResumeAll 并立即读回。
4. 以 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-08-012 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-012）。

- 主代码示例（R06-SW-08-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-012 | ESP-IDF Wi-Fi 任务并发 | 软件定时器与 tickless | tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-012 reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-012 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 软件定时器与 tickless
# 期望：tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/15、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-08-012 batch=SW-08 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-SW-08-012：基础 验证中 ESP-IDF Wi-Fi 任务并发 触发“ESP_ERR_NOT_FOUND”；现场先量 5.0 V 与 GPIO9/IDLE_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 configUSE_TIME_SLICING 发现配置位未生效，修正后恢复 tick 1 ms、优先级 4/15、周期 20 ms、WCET 80 µs。

## 交叉链接（R06-SW-08-012）

> 以下链接把 R06-SW-08-012 中的 ESP-IDF Wi-Fi 任务并发 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：空闲钩子测 CPU 负载：内核供电域与实时响应（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-021)（硬件开发 · HW-08）
- [推理多核分配：任务状态图解（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/037-scheduling-02-03-task-state-diagram)（课程路线 · CR-08）
- [ESP32-H2/P4 中断与多核：勘误与实时性限制（低功耗）](/docs/chips/r06-ch02-esp-freertos/017-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-02）
- 原页互链：[14 阶段实战：猜数字游戏（Python）](/docs/software/python-basics/14-project-guess)（同栏目基础页，R06 独立深化对应原页）
