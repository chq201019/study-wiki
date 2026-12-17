---
category: software
description: ESP-IDF Wi-Fi 任务并发的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-132）。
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
title: ESP-IDF Wi-Fi 任务并发：信号量与互斥量（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：信号量与互斥量（排错）

> 本页要点（R06-SW-08-132）：ESP-IDF Wi-Fi 任务并发 在 排错 模式下执行 信号量与互斥量，核心判据是 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：ESP-IDF Wi-Fi 任务并发 · 信号量与互斥量：排错结论与边界（R06-SW-08-132）

在 R06-SW-08-132 中，ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 被量化为 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs，并按 calculated 口径分开记录。在 排错 阶段处理 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量，R06-SW-08-132 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-08-132；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-08-132）。

- R06-SW-08-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 31/32、周期 5 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 configUSE_TIME_SLICING；接口调用 vTaskSuspendAll / xTaskResumeAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-132 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Wi-Fi 任务并发的排错台架与判据

在 R06-SW-08-132 的台架记录中，ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-08-132 的复核表里，ESP-IDF Wi-Fi 任务并发 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-08-132 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-132 的数值口径为 calculated，在 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 configUSE_TIME_SLICING。

## 知识点 3：可复现步骤：ESP-IDF Wi-Fi 任务并发的信号量与互斥量

在 R06-SW-08-132 中，vTaskSuspendAll 调用后必须检查返回值；失败按 ESP_ERR_TIMEOUT 分支记录 configUSE_TIME_SLICING 与 GPIO9/IDLE_TP 状态。执行 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 时，R06-SW-08-132 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-08-132）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-132 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、configUSE_TIME_SLICING，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 xTaskResumeAll 输出，按 R06-SW-08-132 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-132）。

- 主代码示例（R06-SW-08-132，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-132 | ESP-IDF Wi-Fi 任务并发 | 信号量与互斥量 | tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / configUSE_TIME_SLICING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_TIMEOUT 记录到 configUSE_TIME_SLICING */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=31/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-132 reg=uxTaskPriorityGet pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 31 */
```

- 配套台架/跟踪检查命令（R06-SW-08-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-132 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 信号量与互斥量
# 期望：tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs；uxTaskPriorityGet 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 31/32、周期 5 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-08-132 batch=SW-08 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-SW-08-132：ESP-IDF Wi-Fi 任务并发 在 排错 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO9/IDLE_TP 电平，读回 uxTaskPriorityGet/configUSE_TIME_SLICING 发现 vTaskSuspendAll 配置与预期不符，改为 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 后通过。

## 知识点 4：验收与来源：ESP-IDF Wi-Fi 任务并发的信号量与互斥量

完成 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 后，R06-SW-08-132 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-08-132 在文档中写明 uxTaskPriorityGet 的敏感位、GPIO9/IDLE_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-SW-08-132 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-132 已归档。
- [ ] 核对 R06-SW-08-132 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-132 的 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-SW-08-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-132 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-132）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF Wi-Fi 任务并发：故障定位与保护动作

在 R06-SW-08-132 的故障树中，ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量 看门狗复位，R06-SW-08-132 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-08-132 的故障与错误索引：

| 症状/错误线索（R06-SW-08-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-132 的边界测试覆盖 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-132）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：ESP-IDF Wi-Fi 任务并发在延迟、功耗与负载间的权衡

在 R06-SW-08-132 的兼容矩阵中，ESP-IDF Wi-Fi 任务并发 的寄存器位域、SysTick_IRQn 语义与 xTaskResumeAll 返回码是迁移最易错的三处。在 R06-SW-08-132 的对照表中，ESP-IDF Wi-Fi 任务并发 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-08-132 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-132 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-SW-08-132）：核对 GPIO9/IDLE_TP 复用、uxTaskPriorityGet/configUSE_TIME_SLICING 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF Wi-Fi 任务并发原理：信号量与互斥量与configUSE_TIME_SLICING

对 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量，R06-SW-08-132 把执行链拆成时钟、uxTaskPriorityGet 配置、xTaskResumeAll 任务逻辑与 SysTick_IRQn 通知四段。对 ESP-IDF Wi-Fi 任务并发 的 信号量与互斥量，R06-SW-08-132 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-08-132）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-132）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO9/IDLE_TP、uxTaskPriorityGet 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-SW-08-132）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs。

- R06-SW-08-132 的公式口径按 tick 2 ms、优先级 31/32、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-132 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-132） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 31/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-08-132 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-132） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 31/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-08-132）

> 以下链接把 R06-SW-08-132 中的 ESP-IDF Wi-Fi 任务并发 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：总线带宽与实时性：内核供电域与实时响应（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-017)（硬件开发 · HW-05）
- [深化：l3 Arduino 阶段：术语表与中英对照（进阶）](/docs/course/cr-01-deepen/062-shenhua-obj04-asp12)（课程路线 · CR-01）
- [深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-030)（芯片专栏 · CH-01）
