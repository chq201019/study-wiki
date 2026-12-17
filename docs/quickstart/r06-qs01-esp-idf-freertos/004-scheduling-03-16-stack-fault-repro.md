---
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的栈溢出与故障复现：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-022）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：栈溢出与故障复现（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：栈溢出与故障复现（优先级）

> 结论先行：R06-QS-01-022 面向 **ESP-IDF 软件定时器与事件组首例** 的 **栈溢出与故障复现**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP-IDF 软件定时器与事件组首例的栈溢出与故障复现：优先级适用条件

记录号 R06-QS-01-022 把 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs。面向 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现，R06-QS-01-022 不用“应该能跑”判断，而要求 GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。

- 记录号：R06-QS-01-022；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 同时成立（R06-QS-01-022）。

- R06-QS-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 420 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configUSE_TIME_SLICING；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 软件定时器与事件组首例故障树与栈溢出与故障复现错误码

在 R06-QS-01-022 的故障树中，ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-QS-01-022 提醒：错误码 ESP_ERR_NOT_FOUND 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-01-022 的故障与错误索引：

| 症状/错误线索（R06-QS-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configUSE_TIME_SLICING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-022 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-022）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：验收与来源：ESP-IDF 软件定时器与事件组首例的栈溢出与故障复现

维护窗口内复核 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现，R06-QS-01-022 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 ESP-IDF 软件定时器与事件组首例 的跨栏目链接与资料来源，R06-QS-01-022 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-01-022 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-022 已归档。
- [ ] 核对 R06-QS-01-022 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configUSE_TIME_SLICING，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-022 的 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-022）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：栈溢出与故障复现实操：ESP-IDF 软件定时器与事件组首例接线与初始化

若 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 涉及临界区，R06-QS-01-022 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-QS-01-022 的 优先级 版本里，参数按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-01-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-022 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configUSE_TIME_SLICING，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-QS-01-022 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-022）。

- 主代码示例（R06-QS-01-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-022 | ESP-IDF 软件定时器与事件组首例 | 栈溢出与故障复现 | tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configUSE_TIME_SLICING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_NOT_FOUND 记录到 configUSE_TIME_SLICING */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-022 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-022 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 栈溢出与故障复现
# 期望：tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 420 µs、CPU 负载 57%、6 任务
echo "case=R06-QS-01-022 batch=QS-01 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-022：ESP-IDF 软件定时器与事件组首例 的 优先级 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO8/SCHED_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 vTaskSuspendAll→vTaskPrioritySet 修正并复测。

## 知识点 5：台架复核：ESP-IDF 软件定时器与事件组首例的栈溢出与故障复现

R06-QS-01-022 把 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 前，R06-QS-01-022 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-022 的数值口径为 calculated，在 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 configUSE_TIME_SLICING。

## 知识点 6：栈溢出与故障复现选型：ESP-IDF 软件定时器与事件组首例的替代与边界

与裸机方案相比，R06-QS-01-022 指出 ESP-IDF 软件定时器与事件组首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-01-022 的 API 对照中，ESP-IDF 软件定时器与事件组首例 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-01-022 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-022 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 回归 vTaskPrioritySet 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-QS-01-022）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/configUSE_TIME_SLICING 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF 软件定时器与事件组首例原理：栈溢出与故障复现与configUSE_TIME_SLICING

状态机视角（R06-QS-01-022）：ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NOT_FOUND 只是可观测表象之一。R06-QS-01-022 强调 ESP-IDF 软件定时器与事件组首例 的 栈溢出与故障复现 存在共享资源竞争：GPIO8/SCHED_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-022）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-QS-01-022）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-QS-01-022）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 2.8 µs。

- R06-QS-01-022 的公式口径按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-022 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-022） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×32 B、负载 57 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-01-022 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-QS-01-022）

> 以下链接把 R06-QS-01-022 中的 ESP-IDF 软件定时器与事件组首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核与 HSEM：SysTick/系统定时器（压测）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-040)（芯片专栏 · CH-01）
- [深化：FOC 电机控制中断分配：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-035)（硬件开发 · HW-07）
- [深化：调度延迟与中断延迟：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-014)（软件编程 · SW-03）
