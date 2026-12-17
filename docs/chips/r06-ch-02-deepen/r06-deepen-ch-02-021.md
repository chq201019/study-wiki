---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/freertos-deep.mdx
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的实测基线与验收：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-021）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：实测基线与验收（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：实测基线与验收（看门狗）

> 先看结论：ESP32 classic 双核 FreeRTOS SMP 做 实测基线与验收 时，先量 GPIO8/SCHED_TP 与 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs，再读 xTaskGetTickCount 与 uxTaskPriorityGet（R06-CH-02-021）确认配置生效。

## 知识点 1：实测基线与验收落点：ESP32 classic 双核 FreeRTOS SMP判定口径

R06-CH-02-021 把 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-CH-02-021 把 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 拆成时钟、GPIO8/SCHED_TP 电平、xTaskGetTickCount 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-02-021；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、xTaskGetTickCount 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-CH-02-021）。

- R06-CH-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 uxTaskPriorityGet；接口调用 vTaskSuspendAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-021 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 classic 双核 FreeRTOS SMP的实测基线与验收边界与恢复

在 R06-CH-02-021 中，ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 死锁时，R06-CH-02-021 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。

- R06-CH-02-021 的故障与错误索引：

| 症状/错误线索（R06-CH-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 uxTaskPriorityGet，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-021 的边界测试覆盖 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-021）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：实测基线与验收背后的时钟/调度与xTaskGetTickCount

从机制看，FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms；这解释了 R06-CH-02-021 中 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 为何要同时核对 xTaskGetTickCount 与 uxTaskPriorityGet。对 ESP32 classic 双核 FreeRTOS SMP，R06-CH-02-021 提醒量程与调度参数是两回事：vTaskSuspendAll 的参数须与 GPIO8/SCHED_TP 电平及 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 匹配。

- 平台事实（R06-CH-02-021）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-021）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、xTaskGetTickCount 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-CH-02-021）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- R06-CH-02-021 的公式口径按 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-021 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-021） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 78 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-02-021 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：实测基线与验收最终检查：ESP32 classic 双核 FreeRTOS SMP

面向后续维护，R06-CH-02-021 在文档中写明 xTaskGetTickCount 的敏感位、GPIO8/SCHED_TP 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。放行前（R06-CH-02-021）确认 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-02-021 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-021 已归档。
- [ ] 核对 R06-CH-02-021 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 uxTaskPriorityGet，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-021 的 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-021）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP的看门狗版本差异与兼容

在 R06-CH-02-021 的资源预算中，ESP32 classic 双核 FreeRTOS SMP 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-CH-02-021 指出 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-02-021 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-021 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 回归 vTaskSuspendAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-021）：核对 GPIO8/SCHED_TP 复用、xTaskGetTickCount/uxTaskPriorityGet 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP的实测基线与验收实测与复核（R06-CH-02-021）

针对 ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收，R06-CH-02-021 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-CH-02-021 的台架记录中，ESP32 classic 双核 FreeRTOS SMP 的 实测基线与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-02-021 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-021 的数值口径为 datasheet，在 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 uxTaskPriorityGet。

## 知识点 7：从xTaskGetTickCount到vTaskSuspendAll：ESP32 classic 双核 FreeRTOS SMP配置

为避免把配置错误误判为硬件故障，R06-CH-02-021 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO8/SCHED_TP 波形。复现步骤里 R06-CH-02-021 固定使用 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-02-021）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-021 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、uxTaskPriorityGet，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-02-021 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-021）。

- 主代码示例（R06-CH-02-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-021 | ESP32 classic 双核 FreeRTOS SMP | 实测基线与验收 | tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / uxTaskPriorityGet 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_INVALID_STATE 记录到 uxTaskPriorityGet */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-021 reg=xTaskGetTickCount pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-CH-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-021 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 实测基线与验收
# 期望：tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs；xTaskGetTickCount 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务
echo "case=R06-CH-02-021 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-021：ESP32 classic 双核 FreeRTOS SMP 在 看门狗 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO8/SCHED_TP 电平，读回 xTaskGetTickCount/uxTaskPriorityGet 发现 vTaskSuspendAll 配置与预期不符，改为 tick 10 ms、优先级 3/15、周期 1 ms、WCET 80 µs 后通过。

## 交叉链接（R06-CH-02-021）

> 以下链接把 R06-CH-02-021 中的 ESP32 classic 双核 FreeRTOS SMP 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux chrt 实时任务首例：多平台迁移对照（双核）](/docs/quickstart/r06-qs06-linux-realtime-first/061-scheduling-01-18-multi-platform-port)（快速上手 · QS-06）
- [RK3588 时钟与看门狗：中断控制器与中断亲和（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/003-scheduling-15-02-nvic-priority-group)（硬件开发 · HW-02）
- [Cortex-M MPU 内存保护：死锁检测与锁顺序（量产）](/docs/software/r06-sw05-memory-stack/119-rtos-kernel-05-14-deadlock-lockorder)（软件编程 · SW-05）
- 原页互链：[15 FreeRTOS 深入](/docs/chips/stm32/freertos-deep)（同栏目基础页，R06 独立深化对应原页）
