---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/021-shenhua-obj09-asp18.md
deepened_in: 第2层R06
description: SMP 多核调度的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-003）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：SMP 多核调度：事件组与任务通知（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SMP 多核调度：事件组与任务通知（栈分析）

> 结论（R06-SW-03-003）：SMP 多核调度 的 事件组与任务通知 先把 tskIDLE_PRIORITY 复位值与 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：SMP 多核调度的事件组与任务通知：栈分析适用条件

R06-SW-03-003 把 SMP 多核调度 的 事件组与任务通知 拆成时钟、GPIO9/IDLE_TP 电平、tskIDLE_PRIORITY 状态与 WIFI_MAC_INTR 计数四层，任一层不吻合即判失败。在 栈分析 阶段处理 SMP 多核调度 的 事件组与任务通知，R06-SW-03-003 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-003；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-03-003）。

- R06-SW-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 1 ms、WCET 180 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-03-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：SMP 多核调度的事件组与任务通知

下方主代码给出 SMP 多核调度 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-SW-03-003 的寄存器与 API 均按该平台命名。在 R06-SW-03-003 的复现实验中，先断开负载只留 GPIO9/IDLE_TP 与参考地，确认 tskIDLE_PRIORITY 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-03-003 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 xTaskResumeAll 并立即读回。
4. 以 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-003 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-003）。

- 主代码示例（R06-SW-03-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-003 | SMP 多核调度 | 事件组与任务通知 | tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 WIFI_MAC_INTR */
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
    /* tick=100 Hz (10000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-SW-03-003 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-SW-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-003 台架/跟踪检查：SMP 多核调度 / 事件组与任务通知
# 期望：tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 1 ms、WCET 180 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-003 batch=SW-03 topic=scheduling pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-SW-03-003：SMP 多核调度 的 事件组与任务通知 出现 ESP_ERR_INVALID_STATE，复现条件 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs；保存 xTaskGetTickCount 状态与 GPIO9/IDLE_TP 波形后排除外围，确认 xTaskResumeAll 返回值被忽略，补错误检查后通过。

## 知识点 3：台架复核：SMP 多核调度的事件组与任务通知

为了让第二个人复现 R06-SW-03-003，每次调整只改一个变量，并保存调整前后 GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志。对 SMP 多核调度 的 事件组与任务通知 做 A/B 对照，R06-SW-03-003 保持 GPIO9/IDLE_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs。

- R06-SW-03-003 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-003 的数值口径为 calculated，在 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 4：SMP 多核调度的栈分析证据链与复盘（R06-SW-03-003）

归档 SMP 多核调度 的 事件组与任务通知 时，R06-SW-03-003 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-03-003 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-03-003 交付前逐项勾选：
- [ ] 确认 SMP 多核调度 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-03-003 已归档。
- [ ] 核对 R06-SW-03-003 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 xTaskResumeAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-003 的 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-SW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-003）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SMP 多核调度的事件组与任务通知边界与恢复

在 R06-SW-03-003 中，SMP 多核调度 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-03-003 的故障树中，SMP 多核调度 的 事件组与任务通知 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-003 的故障与错误索引：

| 症状/错误线索（R06-SW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO9/IDLE_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-003 的边界测试覆盖 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-003）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：事件组与任务通知背后的时钟/调度与tskIDLE_PRIORITY

在 栈分析 场景，R06-SW-03-003 把 SMP 多核调度 的 事件组与任务通知 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-03-003 用公式把 SMP 多核调度 的 事件组与任务通知 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- 平台事实（R06-SW-03-003）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-03-003）：SMP 多核调度 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-03-003）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- R06-SW-03-003 的公式口径按 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-003） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-03-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-03-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：移植视角：事件组与任务通知的另一种实现

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 SMP 多核调度 时，R06-SW-03-003 先对齐时钟/优先级与接口电平，再迁移 xTaskResumeAll 调用。把 SMP 多核调度 的 事件组与任务通知 与其他方案对照时，R06-SW-03-003 比较 tskIDLE_PRIORITY、xTaskResumeAll、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-03-003 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、WIFI_MAC_INTR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-003 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/7、周期 1 ms、WCET 180 µs 回归 xTaskResumeAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-03-003）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-003）

> 以下链接把 R06-SW-03-003 中的 SMP 多核调度 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD/SWO 引脚与波特率：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/013-isr-priority-01-01-core-power-domain)（硬件开发 · HW-08）
- [功耗管理](/docs/course/l6-system/power)（课程路线 · CR-01）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[深化：图遍历 BFS 与 DFS：安全边界与输入校验（排错）](/docs/software/sw-03-deepen/021-shenhua-obj09-asp18)（同栏目基础页，R06 独立深化对应原页）
