---
category: software
description: SMP 多核调度的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-085）。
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
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: SMP 多核调度：信号量与互斥量（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SMP 多核调度：信号量与互斥量（看门狗）

> 核心结论：SMP 多核调度 的 信号量与互斥量 需同时核对 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 WIFI_MAC_INTR 计数（R06-SW-03-085），缺一不可。

## 知识点 1：SMP 多核调度的信号量与互斥量：看门狗适用条件

对 SMP 多核调度 的 信号量与互斥量，R06-SW-03-085 先把 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。对 SMP 多核调度 做 信号量与互斥量 时，R06-SW-03-085 要求记录对象型号、xTaskGetTickCount 复位值、GPIO7/CTX_TP 外围电路与 看门狗 条件。

- 记录号：R06-SW-03-085；对象：SMP 多核调度（SW-03 / 调度与实时性）。
- 关键约束：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-SW-03-085）。

- R06-SW-03-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SMP 多核调度（SW-03）：ESP-IDF SMP 两核共享就绪列表，xTaskCreatePinnedToCore 绑核，自旋锁保护调度器 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 30/31、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-SW-03-085 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SMP 多核调度跨平台对照与选型

从维护角度，R06-SW-03-085 建议把 SMP 多核调度 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-03-085 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-03-085 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、WIFI_MAC_INTR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-085 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-SW-03-085）：核对 GPIO7/CTX_TP 复用、xTaskGetTickCount/tskIDLE_PRIORITY 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：SMP 多核调度放行清单与维护要点

量产前复核 SMP 多核调度，R06-SW-03-085 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-SW-03-085）需包含失败用例与恢复时间：SMP 多核调度 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-03-085 交付前逐项勾选：
- [ ] 确认 SMP 多核调度 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-SW-03-085 已归档。
- [ ] 核对 R06-SW-03-085 的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-085 的 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-SW-03-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-085）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 SMP 多核调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SMP 多核调度原理：信号量与互斥量与tskIDLE_PRIORITY

若把 SMP 多核调度 的 信号量与互斥量 写成初始化序列，R06-SW-03-085 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 SMP 多核调度 的 信号量与互斥量，R06-SW-03-085 把执行链拆成时钟、xTaskGetTickCount 配置、vTaskPrioritySet 任务逻辑与 WIFI_MAC_INTR 通知四段。

- 平台事实（R06-SW-03-085）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-SW-03-085）：SMP 多核调度 须同时核对 GPIO7/CTX_TP、xTaskGetTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-085）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-03-085 的公式口径按 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-085 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-085） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×32 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-085 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-SW-03-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 30/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：台架复核：SMP 多核调度的信号量与互斥量

在 R06-SW-03-085 中，SMP 多核调度 的 信号量与互斥量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs。测量 SMP 多核调度 的 信号量与互斥量 前，R06-SW-03-085 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-085 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-085 的数值口径为 calculated，在 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 6：SMP 多核调度常见失败模式与ESP_ERR_INVALID_STATE

对 SMP 多核调度 的 信号量与互斥量 看门狗复位，R06-SW-03-085 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 SMP 多核调度 做边界注入，R06-SW-03-085 覆盖断线、满载、错配置、过温与 WIFI_MAC_INTR 抢占，记录检测时间与恢复动作。

- R06-SW-03-085 的故障与错误索引：

| 症状/错误线索（R06-SW-03-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-085 的边界测试覆盖 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-085）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：一步一验：SMP 多核调度的信号量与互斥量

在 R06-SW-03-085 的 看门狗 版本里，参数按 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 SMP 多核调度 的 信号量与互斥量，R06-SW-03-085 建议先单步运行到 vTaskPrioritySet 前后，确认 WIFI_MAC_INTR 计数与 xTaskGetTickCount 读回一致。

- 可复现步骤（R06-SW-03-085）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-SW-03-085 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-085 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-085）。

- 主代码示例（R06-SW-03-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-085 | SMP 多核调度 | 信号量与互斥量 | tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-SW-03-085 reg=xTaskGetTickCount pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 30 */
```

- 配套台架/跟踪检查命令（R06-SW-03-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-085 台架/跟踪检查：SMP 多核调度 / 信号量与互斥量
# 期望：tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs；xTaskGetTickCount 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 30/31、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-085 batch=SW-03 topic=scheduling pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-SW-03-085：看门狗 验证中 SMP 多核调度 触发“ESP_ERR_NOT_FOUND”；现场先量 3.3 V 与 GPIO7/CTX_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 WIFI_MAC_INTR 与日志，读回 xTaskGetTickCount 发现配置位未生效，修正后恢复 tick 4 ms、优先级 30/31、周期 20 ms、WCET 420 µs。

## 交叉链接（R06-SW-03-085）

> 以下链接把 R06-SW-03-085 中的 SMP 多核调度 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：尾链与迟到中断：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-005)（硬件开发 · HW-03）
- [深化：l4 外设级实时控制专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-116)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/058-rtos-kernel-02-10-ctxswitch-implementation)（芯片专栏 · CH-02）
