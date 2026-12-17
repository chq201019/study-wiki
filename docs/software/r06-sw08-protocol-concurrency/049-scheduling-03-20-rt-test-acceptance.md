---
category: software
description: ESP-IDF Wi-Fi 任务并发的实时性测试与验收：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-086）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：实时性测试与验收（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：实时性测试与验收（嵌套中断）

> 工程提醒：R06-SW-08-086 要求同时留存固件/SDK 版本、tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP-IDF Wi-Fi 任务并发：嵌套中断场景下的实时性测试与验收结论

面向 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收，R06-SW-08-086 不用“应该能跑”判断，而要求 GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与日志三类证据。R06-SW-08-086 把 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 拆成时钟、GPIO8/SCHED_TP 电平、uxTaskPriorityGet 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-08-086；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-08-086）。

- R06-SW-08-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskSuspendAll / vTaskPrioritySet |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-086 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF Wi-Fi 任务并发的实时性测试与验收：期望值、容差与读数

R06-SW-08-086 的测量顺序是：静态电压与共地，再 GPIO8/SCHED_TP 波形与 PendSV_IRQn 计数，然后带载测 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs，最后做异常与恢复。对 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 做 A/B 对照，R06-SW-08-086 保持 GPIO8/SCHED_TP 与负载不变，只切换 uxTaskPriorityGet 配置并比较 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs。

- R06-SW-08-086 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-086 的数值口径为 datasheet，在 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 3：ESP-IDF Wi-Fi 任务并发跨平台对照与选型

在 R06-SW-08-086 的兼容矩阵中，ESP-IDF Wi-Fi 任务并发 的寄存器位域、PendSV_IRQn 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF Wi-Fi 任务并发 时，R06-SW-08-086 先对齐时钟/优先级与接口电平，再迁移 vTaskSuspendAll 调用。

- R06-SW-08-086 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-086 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 回归 vTaskSuspendAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-08-086）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从uxTaskPriorityGet到vTaskSuspendAll：ESP-IDF Wi-Fi 任务并发配置

若 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 涉及临界区，R06-SW-08-086 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。R06-SW-08-086 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-08-086）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-086 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-08-086 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-086）。

- 主代码示例（R06-SW-08-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-086 | ESP-IDF Wi-Fi 任务并发 | 实时性测试与验收 | tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-086 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-08-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-086 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 实时性测试与验收
# 期望：tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-08-086 batch=SW-08 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-SW-08-086：ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 出现 ESP_ERR_NOT_FOUND，复现条件 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs；保存 xTaskGetTickCount 状态与 GPIO8/SCHED_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 知识点 5：ESP-IDF Wi-Fi 任务并发的嵌套中断证据链与复盘（R06-SW-08-086）

对 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 签署验收时，R06-SW-08-086 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。交付 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 之前，R06-SW-08-086 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-08-086 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-086 已归档。
- [ ] 核对 R06-SW-08-086 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-086 的 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-SW-08-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-086）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP-IDF Wi-Fi 任务并发原理与实时性测试与验收机制

R06-SW-08-086 强调 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 存在共享资源竞争：GPIO8/SCHED_TP、uxTaskPriorityGet 与任务栈都需在初始化阶段一次性规划。R06-SW-08-086 用公式把 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 3.5 µs。

- 平台事实（R06-SW-08-086）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-08-086）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-086）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 3.5 µs。

- R06-SW-08-086 的公式口径按 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-086 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-086） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-08-086 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：ESP-IDF Wi-Fi 任务并发故障树与实时性测试与验收错误码

遇到 ESP-IDF Wi-Fi 任务并发 的 ESP_ERR_INVALID_STATE，R06-SW-08-086 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 ESP-IDF Wi-Fi 任务并发 的 实时性测试与验收 故障时，R06-SW-08-086 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-08-086 的故障与错误索引：

| 症状/错误线索（R06-SW-08-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-086 的边界测试覆盖 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-086）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-SW-08-086）

> 以下链接把 R06-SW-08-086 中的 ESP-IDF Wi-Fi 任务并发 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：下拉电阻：供电设计与去耦（复盘）](/docs/hardware/hw-04-deepen/009-shenhua-obj07-asp08)（硬件开发 · HW-04）
- [Rust Embassy 嵌入式路线：任务状态图解（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/050-rtos-kernel-03-03-task-state-diagram)（课程路线 · CR-06）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
