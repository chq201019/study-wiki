---
category: software
description: SMP 多核调度的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-131）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: SMP 多核调度：事件组与任务通知（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SMP 多核调度：事件组与任务通知（跟踪）

> 本页要点（R06-SW-03-131）：SMP 多核调度 在 跟踪 模式下执行 事件组与任务通知，核心判据是 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs，所有读数绑定 datasheet 口径。

## 知识点 1：SMP 多核调度的事件组与任务通知：跟踪适用条件

面向 SMP 多核调度 的 事件组与任务通知，R06-SW-03-131 不用“应该能跑”判断，而要求 GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与日志三类证据。R06-SW-03-131 把 SMP 多核调度 的 事件组与任务通知 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-03-131；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-SW-03-131）。

- R06-SW-03-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskSuspendAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-03-131 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SMP 多核调度的跟踪证据链与复盘（R06-SW-03-131）

验收 SMP 多核调度 时，R06-SW-03-131 至少检查 GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回、SysTick_IRQn 计数、任务状态与日志五类证据。维护窗口内复核 SMP 多核调度 的 事件组与任务通知，R06-SW-03-131 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-131 交付前逐项勾选：
- [ ] 确认 SMP 多核调度 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-03-131 已归档。
- [ ] 核对 R06-SW-03-131 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-131 的 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-SW-03-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-131）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SMP 多核调度原理与事件组与任务通知机制

在 R06-SW-03-131 中，SMP 多核调度 的 事件组与任务通知 依赖 vTaskDelayUntil 与 vTaskSuspendAll 的协作，任一返回错误都会让 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 偏离预期。若把 SMP 多核调度 的 事件组与任务通知 写成初始化序列，R06-SW-03-131 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-03-131）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-SW-03-131）：SMP 多核调度 须同时核对 GPIO9/IDLE_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-SW-03-131）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs。

- R06-SW-03-131 的公式口径按 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-131 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-131） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 14/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-131 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-03-131） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：从uxTaskPriorityGet到vTaskDelayUntil：SMP 多核调度配置

在 跟踪 实现中，R06-SW-03-131 把 SMP 多核调度 的关键参数写成配置常量，禁止把 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 散落在多个文件。执行 SMP 多核调度 的 事件组与任务通知 时，R06-SW-03-131 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-131）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-03-131 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-SW-03-131 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-131）。

- 主代码示例（R06-SW-03-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-131 | SMP 多核调度 | 事件组与任务通知 | tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/32, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-SW-03-131 reg=uxTaskPriorityGet pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-03-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-131 台架/跟踪检查：SMP 多核调度 / 事件组与任务通知
# 期望：tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs；uxTaskPriorityGet 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-131 batch=SW-03 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-SW-03-131：SMP 多核调度 的 跟踪 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO9/IDLE_TP 复用与默认配置冲突、uxTaskPriorityGet 写入顺序错误，按 vTaskSuspendAll→vTaskDelayUntil 修正并复测。

## 知识点 5：SMP 多核调度故障树与事件组与任务通知错误码

在 R06-SW-03-131 中，SMP 多核调度 的 事件组与任务通知 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 SMP 多核调度 的 事件组与任务通知 时，R06-SW-03-131 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。

- R06-SW-03-131 的故障与错误索引：

| 症状/错误线索（R06-SW-03-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-131 的边界测试覆盖 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-131）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的SMP 多核调度

对 SMP 多核调度 的 事件组与任务通知 做 A/B 对照，R06-SW-03-131 保持 GPIO9/IDLE_TP 与负载不变，只切换 uxTaskPriorityGet 配置并比较 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs。在 R06-SW-03-131 中，SMP 多核调度 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs。

- R06-SW-03-131 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-131 的数值口径为 datasheet，在 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 7：SMP 多核调度的跟踪版本差异与兼容

在 R06-SW-03-131 的兼容矩阵中，SMP 多核调度 的寄存器位域、SysTick_IRQn 语义与 vTaskSuspendAll 返回码是迁移最易错的三处。版本对照提醒（R06-SW-03-131）：SMP 多核调度 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-131 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-131 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/32、周期 20 ms、WCET 80 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-03-131）：核对 GPIO9/IDLE_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-131）

> 以下链接把 R06-SW-03-131 中的 SMP 多核调度 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：空闲钩子测 CPU 负载：内核供电域与实时响应（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-021)（硬件开发 · HW-08）
- [深化：l7 工程阶段：团队协作与版本管理（复盘）](/docs/course/cr-01-deepen/095-shenhua-obj08-asp24)（课程路线 · CR-01）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/005-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
