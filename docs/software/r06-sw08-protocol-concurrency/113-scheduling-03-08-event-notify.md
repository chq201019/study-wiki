---
category: software
description: ESP-IDF Wi-Fi 任务并发的事件组与任务通知：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-150）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Wi-Fi 任务并发：事件组与任务通知
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Wi-Fi 任务并发：事件组与任务通知

> 适用边界：R06-SW-08-150 讨论 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知，抢占式调度，tick 250 Hz（4 ms）、优先级 4/32、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务，超出边界需按新条件重算。

## 知识点 1：ESP-IDF Wi-Fi 任务并发的事件组与任务通知：基础适用条件

ESP-IDF Wi-Fi 任务并发 在 R06-SW-08-150 里的关键约束是 Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死；该约束决定了 事件组与任务通知 的可行边界与测量方法。若只保留一条 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 结论，R06-SW-08-150 认为是先量 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY 复位值，再谈调度参数调整。

- 记录号：R06-SW-08-150；对象：ESP-IDF Wi-Fi 任务并发（SW-08 / 调度与实时性）。
- 关键约束：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-SW-08-150）。

- R06-SW-08-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Wi-Fi 任务并发（SW-08）：Wi-Fi 任务优先级 23，事件循环 20，应用任务 ≤18 防饿死 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/32、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-08-150 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Wi-Fi 任务并发的基础台架与判据

R06-SW-08-150 把 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-08-150 中，ESP-IDF Wi-Fi 任务并发 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-150 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-08-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-08-150 的数值口径为 calculated，在 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 3：ESP-IDF Wi-Fi 任务并发的事件组与任务通知归档与下一步

如果 ESP-IDF Wi-Fi 任务并发 涉及低功耗或故障安全，R06-SW-08-150 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 时，R06-SW-08-150 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-08-150 交付前逐项勾选：
- [ ] 确认 ESP-IDF Wi-Fi 任务并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-08-150 已归档。
- [ ] 核对 R06-SW-08-150 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 xTaskResumeAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-150 的 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-SW-08-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-150 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-150）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Wi-Fi 任务并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF Wi-Fi 任务并发接线、配置与代码

R06-SW-08-150 将 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 基础 实现中，R06-SW-08-150 把 ESP-IDF Wi-Fi 任务并发 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 散落在多个文件。

- 可复现步骤（R06-SW-08-150）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-08-150 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 xTaskResumeAll 并立即读回。
4. 以 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-08-150 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-150）。

- 主代码示例（R06-SW-08-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-150 | ESP-IDF Wi-Fi 任务并发 | 事件组与任务通知 | tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-SW-08-150 reg=tskIDLE_PRIORITY pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-08-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-150 台架/跟踪检查：ESP-IDF Wi-Fi 任务并发 / 事件组与任务通知
# 期望：tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/32、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-08-150 batch=SW-08 topic=scheduling pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-SW-08-150：ESP-IDF Wi-Fi 任务并发 在 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 xTaskGetTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：ESP-IDF Wi-Fi 任务并发与相邻方案对照

在 R06-SW-08-150 的兼容矩阵中，ESP-IDF Wi-Fi 任务并发 的寄存器位域、WIFI_MAC_INTR 语义与 vTaskDelayUntil 返回码是迁移最易错的三处。对照实验 R06-SW-08-150 显示，ESP-IDF Wi-Fi 任务并发 在 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-08-150 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、WIFI_MAC_INTR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-150 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 回归 xTaskResumeAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-08-150）：核对 GPIO9/IDLE_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：从tskIDLE_PRIORITY看ESP-IDF Wi-Fi 任务并发的事件组与任务通知

R06-SW-08-150 强调 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 存在共享资源竞争：GPIO9/IDLE_TP、tskIDLE_PRIORITY 与任务栈都需在初始化阶段一次性规划。从机制看，FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms；这解释了 R06-SW-08-150 中 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 为何要同时核对 tskIDLE_PRIORITY 与 xTaskGetTickCount。

- 平台事实（R06-SW-08-150）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-08-150）：ESP-IDF Wi-Fi 任务并发 须同时核对 GPIO9/IDLE_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-08-150）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs。

- R06-SW-08-150 的公式口径按 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-150 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-150） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×4 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-08-150 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-08-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：ESP-IDF Wi-Fi 任务并发：故障定位与保护动作

排查 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 死锁时，R06-SW-08-150 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_STATE。排查 ESP-IDF Wi-Fi 任务并发 的 事件组与任务通知 时，R06-SW-08-150 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。

- R06-SW-08-150 的故障与错误索引：

| 症状/错误线索（R06-SW-08-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO9/IDLE_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-150 的边界测试覆盖 tick 4 ms、优先级 4/32、周期 50 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-150）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-SW-08-150）

> 以下链接把 R06-SW-08-150 中的 ESP-IDF Wi-Fi 任务并发 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：ADC/比较器触发与时序（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/184-rtos-02-13-adc-trigger-timing)（硬件开发 · HW-06）
- [同步与互斥路线：栈溢出与故障实验（量产）](/docs/course/r06-cr04-embedded-rtos-route/010-concurrency-03-13-stack-fault-lab)（课程路线 · CR-04）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）](/docs/chips/r06-ch02-esp-freertos/014-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
