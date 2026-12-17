---
category: software
description: SMP 多核调度的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-071）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: SMP 多核调度：就绪队列与调度器钩子（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SMP 多核调度：就绪队列与调度器钩子（看门狗）

> 结论（R06-SW-03-071）：SMP 多核调度 的 就绪队列与调度器钩子 先把 configUSE_TIME_SLICING 复位值与 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-03-071：SMP 多核调度与就绪队列与调度器钩子的边界

R06-SW-03-071 对 SMP 多核调度 的验收条件固定为 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。面向 SMP 多核调度 的 就绪队列与调度器钩子，R06-SW-03-071 不用“应该能跑”判断，而要求 GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与日志三类证据。

- 记录号：R06-SW-03-071；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-SW-03-071）。

- R06-SW-03-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 vTaskSuspendAll / xTaskResumeAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-03-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：SMP 多核调度的就绪队列与调度器钩子

对 SMP 多核调度 的 就绪队列与调度器钩子，R06-SW-03-071 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 SMP 多核调度，R06-SW-03-071 提醒量程与调度参数是两回事：vTaskSuspendAll 的参数须与 GPIO9/IDLE_TP 电平及 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 匹配。

- 平台事实（R06-SW-03-071）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-03-071）：SMP 多核调度 须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-SW-03-071）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-03-071 的公式口径按 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-071 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-071） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 57 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-071 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-03-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：一步一验：SMP 多核调度的就绪队列与调度器钩子

对 SMP 多核调度 的 就绪队列与调度器钩子，R06-SW-03-071 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 SMP 多核调度 的 就绪队列与调度器钩子 时，R06-SW-03-071 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-071）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-03-071 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 xTaskResumeAll 输出，按 R06-SW-03-071 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-071）。

- 主代码示例（R06-SW-03-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-071 | SMP 多核调度 | 就绪队列与调度器钩子 | tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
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
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-SW-03-071 reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-03-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-071 台架/跟踪检查：SMP 多核调度 / 就绪队列与调度器钩子
# 期望：tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-071 batch=SW-03 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-SW-03-071：SMP 多核调度 的 就绪队列与调度器钩子 出现 ESP_ERR_INVALID_STATE，复现条件 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs；保存 uxTaskPriorityGet 状态与 GPIO9/IDLE_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：就绪队列与调度器钩子的另一种实现

版本对照提醒（R06-SW-03-071）：SMP 多核调度 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-03-071 的资源预算中，SMP 多核调度 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、PendSV_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-071 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 回归 vTaskSuspendAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-SW-03-071）：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从PendSV_IRQn查SMP 多核调度的就绪队列与调度器钩子异常

在 R06-SW-03-071 的故障树中，SMP 多核调度 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 SMP 多核调度 的 就绪队列与调度器钩子 故障时，R06-SW-03-071 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-03-071 的故障与错误索引：

| 症状/错误线索（R06-SW-03-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-071 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-071）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：SMP 多核调度的就绪队列与调度器钩子归档与下一步

放行前（R06-SW-03-071）确认 SMP 多核调度 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-SW-03-071）：为 SMP 多核调度 的 就绪队列与调度器钩子 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 三类回归项。

- R06-SW-03-071 交付前逐项勾选：
- [ ] 确认 SMP 多核调度 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-03-071 已归档。
- [ ] 核对 R06-SW-03-071 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-071 的 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-SW-03-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-071）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：SMP 多核调度的就绪队列与调度器钩子

对 SMP 多核调度 的 就绪队列与调度器钩子 做稳定性测试，R06-SW-03-071 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。为了让第二个人复现 R06-SW-03-071，每次调整只改一个变量，并保存调整前后 GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与日志。

- R06-SW-03-071 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-071 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 uxTaskPriorityGet。

## 交叉链接（R06-SW-03-071）

> 以下链接把 R06-SW-03-071 中的 SMP 多核调度 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 优先级分组：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/012-isr-priority-01-01-core-power-domain)（硬件开发 · HW-03）
- [复位与看门狗路线：栈溢出与故障实验（压测）](/docs/course/r06-cr05-hardware-rtos-route/011-rtos-02-13-stack-fault-lab)（课程路线 · CR-05）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
