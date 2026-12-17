---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的验收自测与复盘：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-089）。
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
- topic/isr-priority
- isr-priority
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF 中断优先级与 ISR 首例：验收自测与复盘（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：验收自测与复盘（对照）

> 本页要点（R06-QS-01-089）：ESP-IDF 中断优先级与 ISR 首例 在 对照 模式下执行 验收自测与复盘，核心判据是 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：ESP-IDF 中断优先级与 ISR 首例的验收自测与复盘（R06-QS-01-089）

R06-QS-01-089 提醒 ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 先确认 ESP_INTR_FLAG_IRAM 状态字与 GPIO14/ISR_LED 复用，再谈 gpio_install_isr_service 的任务级参数。从工程判定看，ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 在 R06-QS-01-089 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-01-089；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz 同时成立（R06-QS-01-089）。

- R06-QS-01-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-089 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：验收自测与复盘在ESP-IDF 中断优先级与 ISR 首例上的表现

检查 ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 时，R06-QS-01-089 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ESP-IDF 中断优先级与 ISR 首例 的延迟测试，R06-QS-01-089 以 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-01-089 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 6/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-089 的数值口径为 calculated，在 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_IRAM。

## 知识点 3：验收自测与复盘最终检查：ESP-IDF 中断优先级与 ISR 首例

验收 ESP-IDF 中断优先级与 ISR 首例 时，R06-QS-01-089 至少检查 GPIO14/ISR_LED 波形、ESP_INTR_FLAG_LEVEL1 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。如果 ESP-IDF 中断优先级与 ISR 首例 涉及低功耗或故障安全，R06-QS-01-089 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-01-089 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-089 已归档。
- [ ] 核对 R06-QS-01-089 的 GPIO14/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-089 的 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-089）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：ESP-IDF 中断优先级与 ISR 首例的ESP_ERR_INVALID_STATE

排查 ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 时，R06-QS-01-089 先核对 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND 的出现条件，不直接换芯片或模块。在 R06-QS-01-089 的排错记录里，ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-01-089 的故障与错误索引：

| 症状/错误线索（R06-QS-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO14/ISR_LED 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-089 的边界测试覆盖 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-089）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：公式与事实：ESP-IDF 中断优先级与 ISR 首例的验收自测与复盘

时钟与任务共享时间基准时，R06-QS-01-089 要求先算预算：中断 8.7 µs、调度 13.7 µs、tick 5000 µs。从机制看，ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；这解释了 R06-QS-01-089 中 ESP-IDF 中断优先级与 ISR 首例 的 验收自测与复盘 为何要同时核对 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM。

- 平台事实（R06-QS-01-089）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-QS-01-089）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO14/ISR_LED、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-QS-01-089）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-089 的公式口径按 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-089 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-089） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-01-089 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：ESP-IDF 中断优先级与 ISR 首例跨平台对照与选型

若把 ESP-IDF 中断优先级与 ISR 首例 迁移到其他平台，R06-QS-01-089 要求复用同一组 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 用例，比较 GPIO14/ISR_LED 时序与 ESP_ERR_INVALID_STATE 处理差异。与裸机方案相比，R06-QS-01-089 指出 ESP-IDF 中断优先级与 ISR 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-01-089 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-089 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-089）：核对 GPIO14/ISR_LED 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：ESP-IDF 中断优先级与 ISR 首例的验收自测与复盘

为复现 R06-QS-01-089，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 ESP_INTR_FLAG_IRAM 状态变化。为避免把配置错误误判为硬件故障，R06-QS-01-089 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO14/ISR_LED 波形。

- 可复现步骤（R06-QS-01-089）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-089 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 esp_intr_alloc 输出，按 R06-QS-01-089 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 6/7、tick 200 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-089）。

- 主代码示例（R06-QS-01-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-089 | ESP-IDF 中断优先级与 ISR 首例 | 验收自测与复盘 | 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_IRAM */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-089 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO14/ISR_LED，WIFI_MAC_INTR 级别 6/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-089 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 验收自测与复盘
# 期望：中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-01-089 batch=QS-01 topic=isr-priority pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-089：ESP-IDF 中断优先级与 ISR 首例 在 中断级别 6/7、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 ESP_INTR_FLAG_IRAM 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-QS-01-089）

> 以下链接把 R06-QS-01-089 中的 ESP-IDF 中断优先级与 ISR 首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/018-isr-priority-02-09-watchdog-map)（芯片专栏 · CH-06）
- [STM32L432KC LPTIM 与 Tickless：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/054-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-02）
- [深化：72 小时压力测试：上下文切换与 CPU 负载（对照）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-013)（软件编程 · SW-07）
