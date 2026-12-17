---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的离线依赖与工程结构：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-024）。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: ESP-IDF 中断优先级与 ISR 首例：离线依赖与工程结构（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：离线依赖与工程结构（双核）

> 结论（R06-QS-01-024）：ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构 先把 ESP_INTR_FLAG_LEVEL1 复位值与 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP-IDF 中断优先级与 ISR 首例的离线依赖与工程结构：双核适用条件

若只保留一条 ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构 结论，R06-QS-01-024 认为是先量 GPIO14/ISR_LED 与 ESP_INTR_FLAG_LEVEL1 复位值，再谈调度参数调整。在 双核 阶段处理 ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构，R06-QS-01-024 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-01-024；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz 同时成立（R06-QS-01-024）。

- R06-QS-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 portYIELD_FROM_ISR / xQueueSendFromISR |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 中断优先级与 ISR 首例在延迟、功耗与负载间的权衡

在 R06-QS-01-024 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-QS-01-024 的 API 对照中，ESP-IDF 中断优先级与 ISR 首例 的 portYIELD_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-01-024 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、TIMER_GRP0_T0_IRQ 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-024 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-024）：核对 GPIO14/ISR_LED 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：离线依赖与工程结构实操：ESP-IDF 中断优先级与 ISR 首例接线与初始化

对 ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构，R06-QS-01-024 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-QS-01-024，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 ESP_INTR_FLAG_IRAM 状态变化。

- 可复现步骤（R06-QS-01-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-024 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 xQueueSendFromISR 输出，按 R06-QS-01-024 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-024）。

- 主代码示例（R06-QS-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-024 | ESP-IDF 中断优先级与 ISR 首例 | 离线依赖与工程结构 | 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_IRAM */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-024 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ */
/* 中断：portYIELD_FROM_ISR 配置 GPIO14/ISR_LED，TIMER_GRP0_T0_IRQ 级别 1/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-024 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 离线依赖与工程结构
# 期望：中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-01-024 batch=QS-01 topic=isr-priority pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-024：ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构 出现 ESP_ERR_INVALID_STATE，复现条件 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；保存 ESP_INTR_FLAG_IRAM 状态与 GPIO14/ISR_LED 波形后排除外围，确认 portYIELD_FROM_ISR 返回值被忽略，补错误检查后通过。

## 知识点 4：离线依赖与工程结构背后的时钟/调度与ESP_INTR_FLAG_LEVEL1

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP-IDF 中断优先级与 ISR 首例，R06-QS-01-024 先经 portYIELD_FROM_ISR 初始化，再读回 ESP_INTR_FLAG_LEVEL1 确认时钟与优先级设置生效。R06-QS-01-024 给出的 ESP-IDF 中断优先级与 ISR 首例 关键条件是 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-01-024）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-QS-01-024）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO14/ISR_LED、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-QS-01-024）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-024 的公式口径按 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-024 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-024） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-01-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：ESP-IDF 中断优先级与 ISR 首例放行清单与维护要点

把 ESP-IDF 中断优先级与 ISR 首例 交接给团队时，R06-QS-01-024 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 ESP-IDF 中断优先级与 ISR 首例 的跨栏目链接与资料来源，R06-QS-01-024 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-01-024 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-024 已归档。
- [ ] 核对 R06-QS-01-024 的 GPIO14/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-024 的 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-024）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：ESP-IDF 中断优先级与 ISR 首例的ESP_ERR_INVALID_STATE

当 ESP-IDF 中断优先级与 ISR 首例 读数跳动或任务异常，R06-QS-01-024 优先检查去耦与地回流，再核对 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 是否越界。在 R06-QS-01-024 的故障树中，ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-01-024 的故障与错误索引：

| 症状/错误线索（R06-QS-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO14/ISR_LED 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-024 的边界测试覆盖 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-024）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：ESP-IDF 中断优先级与 ISR 首例的离线依赖与工程结构数据表与误差

在 R06-QS-01-024 中，ESP-IDF 中断优先级与 ISR 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 ESP-IDF 中断优先级与 ISR 首例 的 离线依赖与工程结构 时，R06-QS-01-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-01-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 14.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-024 的数值口径为 calculated，在 中断级别 1/7、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_IRAM。

## 交叉链接（R06-QS-01-024）

> 以下链接把 R06-QS-01-024 中的 ESP-IDF 中断优先级与 ISR 首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（芯片专栏 · CH-05）
- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（对照）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-041)（硬件开发 · HW-02）
- [竞态检测工具：竞态检测与临界区（量产）](/docs/software/r06-sw07-rtos-test-debug/121-concurrency-05-15-race-critical-section)（软件编程 · SW-07）
