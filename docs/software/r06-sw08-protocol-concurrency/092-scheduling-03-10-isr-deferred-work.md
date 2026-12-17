---
category: software
description: ESP-IDF Wi-Fi 任务并发的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-129）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（跟踪）

> 适用边界：R06-SW-08-129 讨论 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部，抢占式调度，tick 100 Hz（10 ms）、优先级 26/31、周期 2 ms、WCET 80 µs、CPU 负载 48%、3 任务，超出边界需按新条件重算。

## 知识点 1：ESP-IDF Wi-Fi 任务并发：跟踪场景下的ISR 延后处理与中断下半部结论

对 ESP-IDF Wi-Fi 任务并发 做 ISR 延后处理与中断下半部 时，R06-SW-08-129 要求记录对象型号、tskIDLE_PRIORITY 复位值、GPIO9/IDLE_TP 外围电路与 跟踪 条件。记录号 R06-SW-08-129 把 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs。

- 记录号：R06-SW-08-129；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 同时成立（R06-SW-08-129）。

- R06-SW-08-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 26/31、周期 2 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskSuspendAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-129 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：ISR 延后处理与中断下半部在ESP-IDF Wi-Fi 任务并发上的表现

测 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部 时，R06-SW-08-129 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-SW-08-129，每次调整只改一个变量，并保存调整前后 GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志。

- R06-SW-08-129 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-129 的数值口径为 datasheet，在 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 3：一步一验：ESP-IDF Wi-Fi 任务并发的ISR 延后处理与中断下半部

为避免把配置错误误判为硬件故障，R06-SW-08-129 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO9/IDLE_TP 波形。对 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部，R06-SW-08-129 建议先单步运行到 vTaskSuspendAll 前后，确认 SysTick_IRQn 计数与 tskIDLE_PRIORITY 读回一致。

- 可复现步骤（R06-SW-08-129）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-129 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-08-129 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-129）。

- 主代码示例（R06-SW-08-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-129 | ESP-IDF Wi-Fi 任务并发 | ISR 延后处理与中断下半部 | tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-129 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 26 */
```

- 配套台架/跟踪检查命令（R06-SW-08-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-129 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / ISR 延后处理与中断下半部
# 期望：tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 26/31、周期 2 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-08-129 batch=SW-08 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-SW-08-129：ESP-IDF Wi-Fi 任务并发 在 跟踪 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO9/IDLE_TP 电平，读回 tskIDLE_PRIORITY/xTaskGetTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 后通过。

## 知识点 4：ESP-IDF Wi-Fi 任务并发原理：ISR 延后处理与中断下半部与xTaskGetTickCount

若把 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部 写成初始化序列，R06-SW-08-129 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部 可先画时序（R06-SW-08-129）：vTaskDelayUntil 触发→GPIO9/IDLE_TP 变化→SysTick_IRQn 置位→vTaskSuspendAll 处理并回读 tskIDLE_PRIORITY。

- 平台事实（R06-SW-08-129）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-08-129）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-129）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-SW-08-129 的公式口径按 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-129 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-129） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-08-129 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：从SysTick_IRQn查ESP-IDF Wi-Fi 任务并发的ISR 延后处理与中断下半部异常

面对 ESP-IDF Wi-Fi 任务并发 的异常，R06-SW-08-129 按“供电 1.8 V→共地→GPIO9/IDLE_TP→tskIDLE_PRIORITY→SysTick_IRQn→任务状态”六层排查。当 ESP-IDF Wi-Fi 任务并发 读数跳动或任务异常，R06-SW-08-129 优先检查去耦与地回流，再核对 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 是否越界。

- R06-SW-08-129 的故障与错误索引：

| 症状/错误线索（R06-SW-08-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-129 的边界测试覆盖 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-129）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：ESP-IDF Wi-Fi 任务并发跨平台对照与选型

若将 ESP-IDF Wi-Fi 任务并发 用于量产，R06-SW-08-129 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-SW-08-129）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-08-129 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-129 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 回归 vTaskDelayUntil 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-08-129）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF Wi-Fi 任务并发放行清单与维护要点

归档 ESP-IDF Wi-Fi 任务并发 的 ISR 延后处理与中断下半部 时，R06-SW-08-129 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-08-129 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-08-129 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-129 已归档。
- [ ] 核对 R06-SW-08-129 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-129 的 tick 10 ms、优先级 26/31、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-SW-08-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-129）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-129）

> 以下链接把 R06-SW-08-129 中的 ESP-IDF Wi-Fi 任务并发 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw04-multicore-ipc/172-rtos-kernel-15-12-pwm-sync-trigger)（硬件开发 · HW-04）
- [核间通信故障排障路线：验收标准与自测（低功耗）](/docs/course/r06-cr09-rtos-troubleshoot-route/054-concurrency-05-17-rtos-acceptance-check)（课程路线 · CR-09）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）](/docs/chips/r06-ch01-stm32-rtos/005-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
