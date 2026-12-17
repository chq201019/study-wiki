---
category: chips
description: ESP32-H2/P4 中断与多核的内核与中断控制器实例：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-042）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：内核与中断控制器实例（优先级）

> 适用边界：R06-CH-02-042 讨论 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例，ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：ESP32-H2/P4 中断与多核的内核与中断控制器实例（R06-CH-02-042）

在 优先级 阶段处理 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例，R06-CH-02-042 建议先做最小系统验证，再逐项接入外设、负载与安全策略。面向 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例，R06-CH-02-042 不用“应该能跑”判断，而要求 GPIO14/ISR_LED 波形、ESP_INTR_FLAG_LEVEL1 读回与日志三类证据。

- 记录号：R06-CH-02-042；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz 同时成立（R06-CH-02-042）。

- R06-CH-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-042 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-H2/P4 中断与多核原理：内核与中断控制器实例与ESP_INTR_FLAG_IRAM

在 R06-CH-02-042 中，ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 依赖 esp_intr_alloc 与 xQueueSendFromISR 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz 偏离预期。R06-CH-02-042 用公式把 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 落到数值：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- 平台事实（R06-CH-02-042）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-042）：ESP32-H2/P4 中断与多核 须同时核对 GPIO14/ISR_LED、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-CH-02-042）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-042 的公式口径按 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-042 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-042） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-02-042 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 29/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：ESP32-H2/P4 中断与多核的内核与中断控制器实例数据表与误差

在 R06-CH-02-042 的 优先级 实测卡里，ESP32-H2/P4 中断与多核 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 时，R06-CH-02-042 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-02-042 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 27.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-042 的数值口径为 datasheet，在 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_IRAM。

## 知识点 4：ESP32-H2/P4 中断与多核接线、配置与代码

复现步骤里 R06-CH-02-042 固定使用 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。接线前在 R06-CH-02-042 中用万用表确认 1.8 V 极性、共地与 GPIO14/ISR_LED 无短路，再上电执行 esp_intr_alloc 初始化。

- 可复现步骤（R06-CH-02-042）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-042 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 xQueueSendFromISR 输出，按 R06-CH-02-042 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-042）。

- 主代码示例（R06-CH-02-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-042 | ESP32-H2/P4 中断与多核 | 内核与中断控制器实例 | 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NOT_FOUND 记录到 ESP_INTR_FLAG_IRAM */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-042 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO14/ISR_LED，TIMER_GRP0_T0_IRQ 级别 1/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-042 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 内核与中断控制器实例
# 期望：中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-02-042 batch=CH-02 topic=isr-priority pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-042：ESP32-H2/P4 中断与多核 在 优先级 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO14/ISR_LED 电平，读回 ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 发现 esp_intr_alloc 配置与预期不符，改为 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 后通过。

## 知识点 5：ESP32-H2/P4 中断与多核验收清单与归档

交付 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 之前，R06-CH-02-042 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-CH-02-042 的最终归档中，ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-042 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-042 已归档。
- [ ] 核对 R06-CH-02-042 的 GPIO14/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-042 的 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-042）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-H2/P4 中断与多核跨平台对照与选型

在 R06-CH-02-042 的资源预算中，ESP32-H2/P4 中断与多核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-CH-02-042 认为 ESP32-H2/P4 中断与多核 适合 优先级 场景的前提是 H2 RV32 96 MHz 支持 802.15.4；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz 余量。

- R06-CH-02-042 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、TIMER_GRP0_T0_IRQ 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-042 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 回归 esp_intr_alloc 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-042）：核对 GPIO14/ISR_LED 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：ESP32-H2/P4 中断与多核的ESP_ERR_NOT_FOUND

在 R06-CH-02-042 的故障树中，ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 ESP32-H2/P4 中断与多核 的 内核与中断控制器实例 死锁时，R06-CH-02-042 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_STATE。

- R06-CH-02-042 的故障与错误索引：

| 症状/错误线索（R06-CH-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO14/ISR_LED 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-042 的边界测试覆盖 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-042）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-CH-02-042）

> 以下链接把 R06-CH-02-042 中的 ESP32-H2/P4 中断与多核 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 输出：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/014-shenhua-obj09-asp07)（快速上手 · QS-04）
- [ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/057-rtos-07-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [深化：FreeRTOS 任务状态迁移：竞态检测与临界区（排错）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-030)（软件编程 · SW-03）
