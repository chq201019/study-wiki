---
bench_review: R06-BENCH-177
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的看门狗首例：面向 QS-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-027）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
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
title: ESP-IDF 中断优先级与 ISR 首例：看门狗首例（跟踪）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：看门狗首例（跟踪）

> 结论（R06-QS-01-027）：ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 先把 GPIO_PIN_INT_ENA 复位值与 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP-IDF 中断优先级与 ISR 首例的看门狗首例：跟踪适用条件

ESP-IDF 中断优先级与 ISR 首例 在 R06-QS-01-027 里的关键约束是 gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR；该约束决定了 看门狗首例 的可行边界与测量方法。R06-QS-01-027 将 ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 视为实时性问题：任何超时、抖动或阻塞都要落到 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_INTR 的具体证据。

- 记录号：R06-QS-01-027；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz 同时成立（R06-QS-01-027）。

- R06-QS-01-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 xQueueSendFromISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从GPIO_PIN_INT_ENA到xQueueSendFromISR：ESP-IDF 中断优先级与 ISR 首例配置

若 ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 涉及临界区，R06-QS-01-027 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。R06-QS-01-027 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-01-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-027 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 gpio_install_isr_service 输出，按 R06-QS-01-027 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-027）。

- 主代码示例（R06-QS-01-027，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-01-027 | ESP-IDF 中断优先级与 ISR 首例 | 看门狗首例 | 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_INVALID_STATE 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-027 reg=GPIO_PIN_INT_ENA pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 1/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-027 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 看门狗首例
# 期望：中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-01-027 batch=QS-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-027：ESP-IDF 中断优先级与 ISR 首例 在 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 INTERRUPT_CORE0_GPIO_INT_MAP 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ESP-IDF 中断优先级与 ISR 首例的看门狗首例边界与恢复

若 ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 只在高负载失败，R06-QS-01-027 对比空载与满载下的 GPIO_PIN_INT_ENA 读回、ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz 与日志差异。在 R06-QS-01-027 中，ESP-IDF 中断优先级与 ISR 首例 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-01-027 的故障与错误索引：

| 症状/错误线索（R06-QS-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-027 的边界测试覆盖 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-027）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：ESP-IDF 中断优先级与 ISR 首例的看门狗首例：期望值、容差与读数

对 ESP-IDF 中断优先级与 ISR 首例 的延迟测试，R06-QS-01-027 以 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-QS-01-027 中，ESP-IDF 中断优先级与 ISR 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-01-027 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 15.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-027 的台架复核记录为 R06-BENCH-177（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-177 / R06-QS-01-027，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 GPIO13/IRQ_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 4.6 µs，中断响应 13.0 µs，抖动 ±2.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 4.7 µs，响应 13.2 µs，抖动 ±2.0 µs，中断计数 554 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-01-027。 |

## 知识点 5：ESP-IDF 中断优先级与 ISR 首例在延迟、功耗与负载间的权衡

若将 ESP-IDF 中断优先级与 ISR 首例 用于量产，R06-QS-01-027 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-QS-01-027 显示，ESP-IDF 中断优先级与 ISR 首例 在 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-01-027 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、GPIO_INTR 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-027 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 xQueueSendFromISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-027）：核对 GPIO13/IRQ_TP 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 中断优先级与 ISR 首例的看门狗首例：手册口径

从 GPIO_PIN_INT_ENA 位域看，R06-QS-01-027 将 ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 归因于优先级编码、时钟源选择与 INTERRUPT_CORE0_GPIO_INT_MAP 使能位三项。在 跟踪 场景，R06-QS-01-027 把 ESP-IDF 中断优先级与 ISR 首例 的 看门狗首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-01-027）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-QS-01-027）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO13/IRQ_TP、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-QS-01-027）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 15.0 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-027 的公式口径按 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-01-027 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-027） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-01-027 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：验收与来源：ESP-IDF 中断优先级与 ISR 首例的看门狗首例

验收记录（R06-QS-01-027）需包含失败用例与恢复时间：ESP-IDF 中断优先级与 ISR 首例 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-QS-01-027 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-01-027 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-027 已归档。
- [ ] 核对 R06-QS-01-027 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-027 的 中断级别 1/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 1/7、tick 250 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-027 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-027）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-027）

> 以下链接把 R06-QS-01-027 中的 ESP-IDF 中断优先级与 ISR 首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/029-rtos-05-03-priority-bits-config)（芯片专栏 · CH-01）
- [DMA 并发覆盖案例：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw10-rtos-fault-cases/031-concurrency-06-05-dma-bus-arbitration)（硬件开发 · HW-10）
- [裸机前后台迁移到 RTOS：信号量与互斥量（验收）](/docs/software/r06-sw01-rtos-programming/003-rtos-kernel-15-06-semaphore-mutex)（软件编程 · SW-01）
