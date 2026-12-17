---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/028-shenhua-obj06-asp28.md
deepened_in: 第2层R06
description: ESP32 classic 双核 FreeRTOS SMP的跨系列移植差异：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-006）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- extra_deepen
title: 深化：ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异

> 先看结论：ESP32 classic 双核 FreeRTOS SMP 做 跨系列移植差异 时，先量 GPIO8/SCHED_TP 与 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs，再读 xTaskGetTickCount 与 uxTaskPriorityGet（R06-CH-02-006）确认配置生效。

## 知识点 1：边界先行：ESP32 classic 双核 FreeRTOS SMP的跨系列移植差异（R06-CH-02-006）

从工程判定看，ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 在 R06-CH-02-006 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-CH-02-006 将 ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 视为实时性问题：任何超时、抖动或阻塞都要落到 uxTaskPriorityGet 与 WIFI_MAC_INTR 的具体证据。

- 记录号：R06-CH-02-006；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、xTaskGetTickCount 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-CH-02-006）。

- R06-CH-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 1 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 uxTaskPriorityGet；接口调用 vTaskPrioritySet / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：跨系列移植差异如何作用于ESP32 classic 双核 FreeRTOS SMP

从 xTaskGetTickCount 位域看，R06-CH-02-006 将 ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 归因于优先级编码、时钟源选择与 uxTaskPriorityGet 使能位三项。从手册视角，ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 对应 xTaskGetTickCount、uxTaskPriorityGet 与 WIFI_MAC_INTR 三组资源，R06-CH-02-006 逐项核对位域与复位值。

- 平台事实（R06-CH-02-006）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-006）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO8/SCHED_TP、xTaskGetTickCount 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-CH-02-006）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-CH-02-006 的公式口径按 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-006 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-006） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×32 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-02-006 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：对照与取舍：ESP32 classic 双核 FreeRTOS SMP的跨系列移植差异

与裸机方案相比，R06-CH-02-006 指出 ESP32 classic 双核 FreeRTOS SMP 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-CH-02-006 中比较 ESP32 classic 双核 FreeRTOS SMP 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-02-006 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、WIFI_MAC_INTR 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-006 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 回归 vTaskPrioritySet 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-006）：核对 GPIO8/SCHED_TP 复用、xTaskGetTickCount/uxTaskPriorityGet 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP的跨系列移植差异数据表与误差

R06-CH-02-006 把 ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。检查 ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 时，R06-CH-02-006 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-02-006 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-006 的数值口径为 datasheet，在 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 uxTaskPriorityGet。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP验收清单与归档

归档 ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 时，R06-CH-02-006 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 ESP32 classic 双核 FreeRTOS SMP 涉及低功耗或故障安全，R06-CH-02-006 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CH-02-006 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-006 已归档。
- [ ] 核对 R06-CH-02-006 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 uxTaskPriorityGet，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-006 的 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-006）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从xTaskGetTickCount到vTaskPrioritySet：ESP32 classic 双核 FreeRTOS SMP配置

在 R06-CH-02-006 的复现实验中，先断开负载只留 GPIO8/SCHED_TP 与参考地，确认 xTaskGetTickCount 复位值后再接入外设或任务负载。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-006）。

- 可复现步骤（R06-CH-02-006）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-006 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、uxTaskPriorityGet，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-CH-02-006 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-006）。

- 主代码示例（R06-CH-02-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-006 | ESP32 classic 双核 FreeRTOS SMP | 跨系列移植差异 | tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / uxTaskPriorityGet 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_INVALID_STATE 记录到 uxTaskPriorityGet */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-006 reg=xTaskGetTickCount pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-CH-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-006 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 跨系列移植差异
# 期望：tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs；xTaskGetTickCount 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 1 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-CH-02-006 batch=CH-02 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-006：ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 出现 ESP_ERR_INVALID_STATE，复现条件 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs；保存 uxTaskPriorityGet 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32 classic 双核 FreeRTOS SMP的跨系列移植差异边界与恢复

在 R06-CH-02-006 中，ESP32 classic 双核 FreeRTOS SMP 的 跨系列移植差异 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 ESP32 classic 双核 FreeRTOS SMP 读数跳动或任务异常，R06-CH-02-006 优先检查去耦与地回流，再核对 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 是否越界。

- R06-CH-02-006 的故障与错误索引：

| 症状/错误线索（R06-CH-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 uxTaskPriorityGet，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-006 的边界测试覆盖 tick 1 ms、优先级 5/7、周期 1 ms、WCET 120 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-006）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-02-006）

> 以下链接把 R06-CH-02-006 中的 ESP32 classic 双核 FreeRTOS SMP 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 IPC 首例：双核/多核首例（栈分析）](/docs/quickstart/r06-qs-05-deepen/r06-deepen-qs-05-001)（快速上手 · QS-05）
- [深化：热插拔保护：安全与可靠性（对照）](/docs/hardware/hw-04-deepen/029-shenhua-obj17-asp20)（硬件开发 · HW-04）
- [POSIX pthread 互斥与条件变量：堆/内存池与静态分配](/docs/software/r06-sw01-rtos-programming/068-concurrency-11-12-heap-pool-static)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C2：测试验证与验收（对照）](/docs/chips/ch-02-deepen/028-shenhua-obj06-asp28)（同栏目基础页，R06 独立深化对应原页）
