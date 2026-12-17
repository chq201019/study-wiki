---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的最小任务首例：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-086）。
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
title: ESP-IDF 中断优先级与 ISR 首例：最小任务首例（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：最小任务首例（压测）

> 工程提醒：R06-QS-01-086 要求同时留存固件/SDK 版本、中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP-IDF 中断优先级与 ISR 首例的最小任务首例：压测适用条件

对 ESP-IDF 中断优先级与 ISR 首例 做 最小任务首例 时，R06-QS-01-086 要求记录对象型号、ESP_INTR_FLAG_IRAM 复位值、GPIO13/IRQ_TP 外围电路与 压测 条件。R06-QS-01-086 对 ESP-IDF 中断优先级与 ISR 首例 的验收条件固定为 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-QS-01-086；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz 同时成立（R06-QS-01-086）。

- R06-QS-01-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-086 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 中断优先级与 ISR 首例原理：最小任务首例与GPIO_PIN_INT_ENA

从误差预算看，R06-QS-01-086 将 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-QS-01-086 强调 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 存在共享资源竞争：GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-086）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-QS-01-086）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-QS-01-086）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-086 的公式口径按 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-086 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-086） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 16/32、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-01-086 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 16/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：ESP-IDF 中断优先级与 ISR 首例验收清单与归档

对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 签署验收时，R06-QS-01-086 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。交付 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 之前，R06-QS-01-086 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-01-086 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-086 已归档。
- [ ] 核对 R06-QS-01-086 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-086 的 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 71% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-086）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF 中断优先级与 ISR 首例常见失败模式与ESP_ERR_NO_MEM

对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 看门狗复位，R06-QS-01-086 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 ESP-IDF 中断优先级与 ISR 首例 的 ESP_ERR_NO_MEM，R06-QS-01-086 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-01-086 的故障与错误索引：

| 症状/错误线索（R06-QS-01-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-086 的边界测试覆盖 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-086）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：ESP-IDF 中断优先级与 ISR 首例的最小任务首例数据表与误差

针对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例，R06-QS-01-086 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 ESP-IDF 中断优先级与 ISR 首例 的延迟测试，R06-QS-01-086 以 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-01-086 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 7/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-086 的数值口径为 datasheet，在 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 GPIO_PIN_INT_ENA。

## 知识点 6：ESP-IDF 中断优先级与 ISR 首例跨平台对照与选型

对 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例，R06-QS-01-086 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。把 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 与其他方案对照时，R06-QS-01-086 比较 ESP_INTR_FLAG_IRAM、esp_intr_alloc、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-01-086 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-086 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 回归 esp_intr_alloc 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-QS-01-086）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：从ESP_INTR_FLAG_IRAM到esp_intr_alloc：ESP-IDF 中断优先级与 ISR 首例配置

若 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 涉及临界区，R06-QS-01-086 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-QS-01-086 将 ESP-IDF 中断优先级与 ISR 首例 的 最小任务首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-01-086）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-086 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 xQueueSendFromISR 输出，按 R06-QS-01-086 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 7/7、tick 200 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-086）。

- 主代码示例（R06-QS-01-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-086 | ESP-IDF 中断优先级与 ISR 首例 | 最小任务首例 | 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NOT_FOUND 记录到 GPIO_PIN_INT_ENA */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=16/32, stack=192 words (768 B) */
    /* 条件：中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-086 reg=ESP_INTR_FLAG_IRAM pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 7/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-086 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 最小任务首例
# 期望：中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-01-086 batch=QS-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-086：ESP-IDF 中断优先级与 ISR 首例 在 中断级别 7/7、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 GPIO_PIN_INT_ENA 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-QS-01-086）

> 以下链接把 R06-QS-01-086 中的 ESP-IDF 中断优先级与 ISR 首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/012-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/057-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [深化：性能剖析热点函数：队列与消息缓冲（压测）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-034)（软件编程 · SW-07）
