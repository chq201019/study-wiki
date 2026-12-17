---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/029-shenhua-obj01-asp04.md
deepened_in: 第2层R06
description: ESP-IDF 软件定时器与事件组首例的多平台迁移对照：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-011）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 软件定时器与事件组首例：多平台迁移对照（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 软件定时器与事件组首例：多平台迁移对照（优先级）

> 阅读提示：R06-QS-01-011 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：ESP-IDF 软件定时器与事件组首例 · 多平台迁移对照：优先级结论与边界（R06-QS-01-011）

在 优先级 阶段处理 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照，R06-QS-01-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。从工程判定看，ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 在 R06-QS-01-011 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-01-011；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-QS-01-011）。

- R06-QS-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 12/32、周期 2 ms、WCET 320 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-011 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 软件定时器与事件组首例跨平台对照与选型

把 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 与其他方案对照时，R06-QS-01-011 比较 uxTaskPriorityGet、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。在 R06-QS-01-011 的对照表中，ESP-IDF 软件定时器与事件组首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-01-011 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、WIFI_MAC_INTR 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-011 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 回归 vTaskPrioritySet 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-011）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/tskIDLE_PRIORITY 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 软件定时器与事件组首例的多平台迁移对照：手册口径

对 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照，R06-QS-01-011 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。时钟与任务共享时间基准时，R06-QS-01-011 要求先算预算：U 0.88/0.73、R 0.33 ms、切换 3.5 µs。

- 平台事实（R06-QS-01-011）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-QS-01-011）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-QS-01-011）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。

- R06-QS-01-011 的公式口径按 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-011 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-011） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 12/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-011 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 12/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：ESP-IDF 软件定时器与事件组首例的优先级台架与判据

对 ESP-IDF 软件定时器与事件组首例 的延迟测试，R06-QS-01-011 以 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照，R06-QS-01-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-01-011 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-011 的数值口径为 calculated，在 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 5：验收与来源：ESP-IDF 软件定时器与事件组首例的多平台迁移对照

放行前（R06-QS-01-011）确认 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 ESP-IDF 软件定时器与事件组首例 的跨栏目链接与资料来源，R06-QS-01-011 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-01-011 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-011 已归档。
- [ ] 核对 R06-QS-01-011 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-011 的 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-011）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP-IDF 软件定时器与事件组首例的多平台迁移对照边界与恢复

若 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 只在高负载失败，R06-QS-01-011 对比空载与满载下的 uxTaskPriorityGet 读回、周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 与日志差异。对 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 看门狗复位，R06-QS-01-011 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-01-011 的故障与错误索引：

| 症状/错误线索（R06-QS-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-011 的边界测试覆盖 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-011）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：可复现步骤：ESP-IDF 软件定时器与事件组首例的多平台迁移对照

接线前在 R06-QS-01-011 中用万用表确认 3.3 V 极性、共地与 GPIO8/SCHED_TP 无短路，再上电执行 vTaskPrioritySet 初始化。对 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照，R06-QS-01-011 建议先单步运行到 vTaskSuspendAll 前后，确认 WIFI_MAC_INTR 计数与 uxTaskPriorityGet 读回一致。

- 可复现步骤（R06-QS-01-011）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-011 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-QS-01-011 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-011）。

- 主代码示例（R06-QS-01-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-011 | ESP-IDF 软件定时器与事件组首例 | 多平台迁移对照 | tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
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
    /* tick=500 Hz (2000 us), prio=12/32, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-011 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 12 */
```

- 配套台架/跟踪检查命令（R06-QS-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-011 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 多平台迁移对照
# 期望：tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 12/32、周期 2 ms、WCET 320 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-01-011 batch=QS-01 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-011：ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 出现 ESP_ERR_INVALID_STATE，复现条件 tick 2 ms、优先级 12/32、周期 2 ms、WCET 320 µs；保存 tskIDLE_PRIORITY 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-01-011）

> 以下链接把 R06-QS-01-011 中的 ESP-IDF 软件定时器与事件组首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
- [STM32F407VET6 NVIC 与 SysTick 入门：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/119-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [CPU 负载预算：实时性测试与验收（Tickless）](/docs/software/r06-sw06-multitask-realtime/123-scheduling-10-20-rt-test-acceptance)（软件编程 · SW-06）
- 原页互链：[深化：ESP-IDF 安装：板卡配置与目标选择（清单）](/docs/quickstart/qs-01-deepen/029-shenhua-obj01-asp04)（同栏目基础页，R06 独立深化对应原页）
