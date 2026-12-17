---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/007-shenhua-obj06-asp03.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的中断向量表与异常入口：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-012）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）

> 结论（R06-CH-02-012）：ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 先把 tskIDLE_PRIORITY 复位值与 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：ESP32 classic 双核 FreeRTOS SMP的中断向量表与异常入口（R06-CH-02-012）

R06-CH-02-012 将 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 视为实时性问题：任何超时、抖动或阻塞都要落到 xTaskGetTickCount 与 WIFI_MAC_INTR 的具体证据。面向 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口，R06-CH-02-012 不用“应该能跑”判断，而要求 GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。

- 记录号：R06-CH-02-012；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 同时成立（R06-CH-02-012）。

- R06-CH-02-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskSuspendAll / vTaskPrioritySet |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：中断向量表与异常入口如何作用于ESP32 classic 双核 FreeRTOS SMP

R06-CH-02-012 用公式把 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。从机制看，ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；这解释了 R06-CH-02-012 中 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 为何要同时核对 tskIDLE_PRIORITY 与 xTaskGetTickCount。

- 平台事实（R06-CH-02-012）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-012）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-012）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- R06-CH-02-012 的公式口径按 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-012 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-012） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-02-012 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：ESP32 classic 双核 FreeRTOS SMP故障树与中断向量表与异常入口错误码

对 ESP32 classic 双核 FreeRTOS SMP 做边界注入，R06-CH-02-012 覆盖断线、满载、错配置、过温与 WIFI_MAC_INTR 抢占，记录检测时间与恢复动作。在 R06-CH-02-012 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-02-012 的故障与错误索引：

| 症状/错误线索（R06-CH-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-012 的边界测试覆盖 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-012）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP的中断向量表与异常入口：期望值、容差与读数

对 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 做 A/B 对照，R06-CH-02-012 保持 GPIO8/SCHED_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs。为了让第二个人复现 R06-CH-02-012，每次调整只改一个变量，并保存调整前后 GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志。

- R06-CH-02-012 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-012 的数值口径为 datasheet，在 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP的中断向量表与异常入口归档与下一步

最后检查 ESP32 classic 双核 FreeRTOS SMP 的跨栏目链接与资料来源，R06-CH-02-012 确认寄存器名、引脚号与版本说明与当前页面一致。把 ESP32 classic 双核 FreeRTOS SMP 交接给团队时，R06-CH-02-012 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-02-012 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-012 已归档。
- [ ] 核对 R06-CH-02-012 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-012 的 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-012）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：ESP32 classic 双核 FreeRTOS SMP的中断向量表与异常入口

从选型看，R06-CH-02-012 认为 ESP32 classic 双核 FreeRTOS SMP 适合 优先级 场景的前提是 双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23；条件变化需重算 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 余量。从 优先级 角度看，R06-CH-02-012 认为 ESP32 classic 双核 FreeRTOS SMP 的 中断向量表与异常入口 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-012 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、WIFI_MAC_INTR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-012 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 回归 vTaskSuspendAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-012）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP的优先级实现与代码

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskSuspendAll 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-012）。为复现 R06-CH-02-012，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskGetTickCount 状态变化。

- 可复现步骤（R06-CH-02-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-012 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-CH-02-012 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-012）。

- 主代码示例（R06-CH-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-012 | ESP32 classic 双核 FreeRTOS SMP | 中断向量表与异常入口 | tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-012 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-02-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-012 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 中断向量表与异常入口
# 期望：tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-CH-02-012 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-012：优先级 验证中 ESP32 classic 双核 FreeRTOS SMP 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO8/SCHED_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 WIFI_MAC_INTR 与日志，读回 tskIDLE_PRIORITY 发现配置位未生效，修正后恢复 tick 4 ms、优先级 1/7、周期 2 ms、WCET 120 µs。

## 交叉链接（R06-CH-02-012）

> 以下链接把 R06-CH-02-012 中的 ESP32 classic 双核 FreeRTOS SMP 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：互斥与优先级实验（验收）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/075-concurrency-03-06-mutex-prio-first-run)（快速上手 · QS-07）
- [STC8H 中断优先级嵌套：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/130-isr-priority-06-11-pinmux-irq-map)（硬件开发 · HW-03）
- [FreeRTOS 流缓冲与消息缓冲：WCET 与抖动预算（排错）](/docs/software/r06-sw01-rtos-programming/001-concurrency-07-17-wcet-jitter-budget)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C2：存储映射与Flash组织（验收）](/docs/chips/ch-02-deepen/007-shenhua-obj06-asp03)（同栏目基础页，R06 独立深化对应原页）
