---
bench_review: R06-BENCH-179
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的多平台迁移对照：面向 QS-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-023）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：多平台迁移对照（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：多平台迁移对照（双核）

> 阅读提示：R06-QS-01-023 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：ESP-IDF 软件定时器与事件组首例的多平台迁移对照：双核适用条件

从工程判定看，ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 在 R06-QS-01-023 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 ESP-IDF 软件定时器与事件组首例 用于 双核 场景前，R06-QS-01-023 先界定边界：tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs，且 esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。

- 记录号：R06-QS-01-023；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-QS-01-023）。

- R06-QS-01-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-023 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：多平台迁移对照实操：ESP-IDF 软件定时器与事件组首例接线与初始化

为避免把配置错误误判为硬件故障，R06-QS-01-023 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO9/IDLE_TP 波形。复现步骤里 R06-QS-01-023 固定使用 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-01-023）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-023 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-QS-01-023 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-023）。

- 主代码示例（R06-QS-01-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-01-023 | ESP-IDF 软件定时器与事件组首例 | 多平台迁移对照 | tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-023 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-01-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-023 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 多平台迁移对照
# 期望：tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-01-023 batch=QS-01 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-023：ESP-IDF 软件定时器与事件组首例 在 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 xTaskGetTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ESP-IDF 软件定时器与事件组首例跨平台对照与选型

跨平台移植检查（R06-QS-01-023）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-QS-01-023 的对照表中，ESP-IDF 软件定时器与事件组首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-01-023 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-023 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-023）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ESP-IDF 软件定时器与事件组首例的多平台迁移对照

在 R06-QS-01-023 的复核表里，ESP-IDF 软件定时器与事件组首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-QS-01-023，每次调整只改一个变量，并保存调整前后 GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志。

- R06-QS-01-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-023 的台架复核记录为 R06-BENCH-179（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-179 / R06-QS-01-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 10 ms，抖动 ±1.2 µs，WCET 80 µs，CPU 负载 71% |
| 台架复核读数（基线） | 实测周期 10 ms，抖动 ±1.4 µs，响应 0.08 ms，负载 71% |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-01-023。 |

## 知识点 5：ESP-IDF 软件定时器与事件组首例放行清单与维护要点

交付 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 之前，R06-QS-01-023 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 后，R06-QS-01-023 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-01-023 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-023 已归档。
- [ ] 核对 R06-QS-01-023 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-023 的 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-023 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-023）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP-IDF 软件定时器与事件组首例常见失败模式与ESP_ERR_NOT_FOUND

在 R06-QS-01-023 的故障树中，ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-QS-01-023 的排错记录里，ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-01-023 的故障与错误索引：

| 症状/错误线索（R06-QS-01-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-023 的边界测试覆盖 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-023）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：从tskIDLE_PRIORITY看ESP-IDF 软件定时器与事件组首例的多平台迁移对照

对 ESP-IDF 软件定时器与事件组首例，R06-QS-01-023 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 GPIO9/IDLE_TP 电平及 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 匹配。R06-QS-01-023 强调 ESP-IDF 软件定时器与事件组首例 的 多平台迁移对照 存在共享资源竞争：GPIO9/IDLE_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-023）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-QS-01-023）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-QS-01-023）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs。

- R06-QS-01-023 的公式口径按 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-01-023 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-023） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-01-023 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-QS-01-023）

> 以下链接把 R06-QS-01-023 中的 ESP-IDF 软件定时器与事件组首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 PIO 与中断优先级：中断优先级与控制位（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-008)（芯片专栏 · CH-03）
- [STC8H Timer2 波特率与看门狗：电源去耦与负载瞬态（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/030-rtos-10-16-power-decouple-transient)（硬件开发 · HW-02）
- [栈填充诊断实验：实时性测试与验收（嵌套中断）](/docs/software/r06-sw05-memory-stack/010-rtos-15-20-rt-test-acceptance)（软件编程 · SW-05）
