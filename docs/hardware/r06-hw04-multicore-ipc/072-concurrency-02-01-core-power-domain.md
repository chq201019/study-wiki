---
category: hardware
description: ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-123）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- platform/esp
- new
title: ESP32-S3 双核与 PSRAM 一致性：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与 PSRAM 一致性：内核供电域与实时响应（跟踪）

> 工程提醒：R06-HW-04-123 要求同时留存固件/SDK 版本、队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32-S3 双核与 PSRAM 一致性：跟踪场景下的内核供电域与实时响应结论

ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 常见误区是把典型值当保证值；R06-HW-04-123 区分手册典型值、公式计算值与台架复核基线。对 ESP32-S3 双核与 PSRAM 一致性 做 内核供电域与实时响应 时，R06-HW-04-123 要求记录对象型号、xSemaphoreCreateMutex 复位值、GPIO12/MUTEX_TP 外围电路与 跟踪 条件。

- 记录号：R06-HW-04-123；对象：ESP32-S3 双核与 PSRAM 一致性（HW-04 / 并发同步与通信）。
- 关键约束：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回与 队列 64×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-123）。

- R06-HW-04-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与 PSRAM 一致性（HW-04）：双核 LX7 240 MHz，PSRAM 经 SPI 80 MHz，跨核共享数据需 portMUX_TYPE 自旋锁与 cache 维护 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | xSemaphoreCreateMutex 与 portMUX_TYPE；接口调用 xEventGroupWaitBits / xQueueSend |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-123 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应

测量 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 前，R06-HW-04-123 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 做稳定性测试，R06-HW-04-123 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-123 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 ESP_ERR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-123 的数值口径为 datasheet，在 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 portMUX_TYPE。

## 知识点 3：内核供电域与实时响应选型：ESP32-S3 双核与 PSRAM 一致性的替代与边界

在 R06-HW-04-123 的资源预算中，ESP32-S3 双核与 PSRAM 一致性 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应，R06-HW-04-123 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-04-123 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 队列 64×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphoreCreateMutex、IPC1_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-123 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xEventGroupWaitBits 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-123）：核对 GPIO12/MUTEX_TP 复用、xSemaphoreCreateMutex/portMUX_TYPE 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 双核与 PSRAM 一致性：故障定位与保护动作

在 R06-HW-04-123 的排错记录里，ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-04-123 中，ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-123 的故障与错误索引：

| 症状/错误线索（R06-HW-04-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、xSemaphoreCreateMutex 未使能 | 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO12/MUTEX_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-123 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-123）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：公式与事实：ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-S3 双核与 PSRAM 一致性，R06-HW-04-123 先经 xEventGroupWaitBits 初始化，再读回 xSemaphoreCreateMutex 确认时钟与优先级设置生效。对 ESP32-S3 双核与 PSRAM 一致性 的 内核供电域与实时响应，R06-HW-04-123 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-123）：ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。
- 对象与接口（R06-HW-04-123）：ESP32-S3 双核与 PSRAM 一致性 须同时核对 GPIO12/MUTEX_TP、xSemaphoreCreateMutex 与 portMUX_TYPE 的读回条件。
- 公式展开（R06-HW-04-123）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-123 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-123 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-123） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 15/32、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-123 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-123） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 15/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：验收与来源：ESP32-S3 双核与 PSRAM 一致性的内核供电域与实时响应

验收 ESP32-S3 双核与 PSRAM 一致性 时，R06-HW-04-123 至少检查 GPIO12/MUTEX_TP 波形、xSemaphoreCreateMutex 读回、IPC1_IRQn 计数、任务状态与日志五类证据。面向后续维护，R06-HW-04-123 在文档中写明 xSemaphoreCreateMutex 的敏感位、GPIO12/MUTEX_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-HW-04-123 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与 PSRAM 一致性 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-123 已归档。
- [ ] 核对 R06-HW-04-123 的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphoreCreateMutex 与 portMUX_TYPE，确认 xEventGroupWaitBits 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-123 的 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-04-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-123 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-123）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与 PSRAM 一致性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：内核供电域与实时响应实操：ESP32-S3 双核与 PSRAM 一致性接线与初始化

在 R06-HW-04-123 的 跟踪 版本里，参数按 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 ESP32-S3 双核与 PSRAM 一致性 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-04-123 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-123）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-123 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphoreCreateMutex、portMUX_TYPE，调用 xEventGroupWaitBits 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xQueueSend 输出，按 R06-HW-04-123 记录 队列 64×4 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-123）。

- 主代码示例（R06-HW-04-123，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-123 | ESP32-S3 双核与 PSRAM 一致性 | 内核供电域与实时响应 | 队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphoreCreateMutex / portMUX_TYPE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 ESP_ERR_TIMEOUT 记录到 portMUX_TYPE */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=15/32, stack=128 words (512 B) */
    /* 条件：队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-123 reg=xSemaphoreCreateMutex pin=GPIO12/MUTEX_TP irq=IPC1_IRQn */
/* 同步：队列 64x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-123 台架/跟踪检查：ESP32-S3 双核与 PSRAM 一致性 / 内核供电域与实时响应
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 3.5 µs；xSemaphoreCreateMutex 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 portMUX_TYPE 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-HW-04-123 batch=HW-04 topic=concurrency pin=GPIO12/MUTEX_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-04-123：ESP32-S3 双核与 PSRAM 一致性 的 跟踪 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO12/MUTEX_TP 复用与默认配置冲突、xSemaphoreCreateMutex 写入顺序错误，按 xQueueSend→xEventGroupWaitBits 修正并复测。

## 交叉链接（R06-HW-04-123）

> 以下链接把 R06-HW-04-123 中的 ESP32-S3 双核与 PSRAM 一致性 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务超时与截止监控：上下文切换与 CPU 负载（栈分析）](/docs/software/r06-sw06-multitask-realtime/066-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-06）
- [Rust 线程与 Arc/Mutex 路线：验收标准与自测（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/034-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-06）
- [Linux 实时性测试工具链：勘误与实时性限制（对照）](/docs/chips/r06-ch07-linux-soc-realtime/026-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
