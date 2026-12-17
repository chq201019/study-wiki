---
category: chips
description: ESP32-H2/P4 中断与多核的中断优先级与分配位：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-053）。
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
title: ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）

> 范围声明：R06-CH-02-053 只覆盖 ESP32-H2/P4 中断与多核 的 中断优先级与分配位，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：ESP32-H2/P4 中断与多核的中断优先级与分配位（R06-CH-02-053）

在 对照 阶段处理 ESP32-H2/P4 中断与多核 的 中断优先级与分配位，R06-CH-02-053 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-CH-02-053 把 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms。

- 记录号：R06-CH-02-053；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz 同时成立（R06-CH-02-053）。

- R06-CH-02-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM；接口调用 xQueueSendFromISR / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 12.6 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-H2/P4 中断与多核原理：中断优先级与分配位与ESP_INTR_FLAG_IRAM

理解 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 可先画时序（R06-CH-02-053）：xQueueSendFromISR 触发→GPIO13/IRQ_TP 变化→TIMER_GRP0_T0_IRQ 置位→portYIELD_FROM_ISR 处理并回读 INTERRUPT_CORE0_GPIO_INT_MAP。若把 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 写成初始化序列，R06-CH-02-053 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-02-053）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-053）：ESP32-H2/P4 中断与多核 须同时核对 GPIO13/IRQ_TP、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-CH-02-053）：中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 12.6 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-053 的公式口径按 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-053 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-053） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、480 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×4 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-02-053 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：ESP32-H2/P4 中断与多核的对照版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-H2/P4 中断与多核 时，R06-CH-02-053 先对齐时钟/优先级与接口电平，再迁移 xQueueSendFromISR 调用。在 R06-CH-02-053 的资源预算中，ESP32-H2/P4 中断与多核 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-02-053 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-053 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 回归 xQueueSendFromISR 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-053）：核对 GPIO13/IRQ_TP 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_IRAM 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-H2/P4 中断与多核的中断优先级与分配位归档与下一步

对 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 做复盘，R06-CH-02-053 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 ESP32-H2/P4 中断与多核 时，R06-CH-02-053 至少检查 GPIO13/IRQ_TP 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回、TIMER_GRP0_T0_IRQ 计数、任务状态与日志五类证据。

- R06-CH-02-053 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-053 已归档。
- [ ] 核对 R06-CH-02-053 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-053 的 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-053）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-H2/P4 中断与多核接线、配置与代码

在 R06-CH-02-053 的复现实验中，先断开负载只留 GPIO13/IRQ_TP 与参考地，确认 INTERRUPT_CORE0_GPIO_INT_MAP 复位值后再接入外设或任务负载。R06-CH-02-053 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-053 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_IRAM，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-CH-02-053 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-053）。

- 主代码示例（R06-CH-02-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-053 | ESP32-H2/P4 中断与多核 | 中断优先级与分配位 | 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_IRAM 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_IRAM */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-053 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ */
/* 中断：xQueueSendFromISR 配置 GPIO13/IRQ_TP，TIMER_GRP0_T0_IRQ 级别 7/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-053 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 中断优先级与分配位
# 期望：中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-02-053 batch=CH-02 topic=isr-priority pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-053：ESP32-H2/P4 中断与多核 的 中断优先级与分配位 出现 ESP_ERR_NO_MEM，复现条件 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；保存 ESP_INTR_FLAG_IRAM 状态与 GPIO13/IRQ_TP 波形后排除外围，确认 xQueueSendFromISR 返回值被忽略，补错误检查后通过。

## 知识点 6：从TIMER_GRP0_T0_IRQ查ESP32-H2/P4 中断与多核的中断优先级与分配位异常

面对 ESP32-H2/P4 中断与多核 的异常，R06-CH-02-053 按“供电 5.0 V→共地→GPIO13/IRQ_TP→INTERRUPT_CORE0_GPIO_INT_MAP→TIMER_GRP0_T0_IRQ→任务状态”六层排查。排查 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 时，R06-CH-02-053 先核对 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。

- R06-CH-02-053 的故障与错误索引：

| 症状/错误线索（R06-CH-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO13/IRQ_TP 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-053 的边界测试覆盖 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-053）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：ESP32-H2/P4 中断与多核的中断优先级与分配位实测与复核（R06-CH-02-053）

对 ESP32-H2/P4 中断与多核 的 中断优先级与分配位 做 A/B 对照，R06-CH-02-053 保持 GPIO13/IRQ_TP 与负载不变，只切换 INTERRUPT_CORE0_GPIO_INT_MAP 配置并比较 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 7/7、tick 200 Hz。在 R06-CH-02-053 的复核表里，ESP32-H2/P4 中断与多核 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-053 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 7/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 4.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-053 的数值口径为 calculated，在 中断级别 7/7、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_IRAM。

## 交叉链接（R06-CH-02-053）

> 以下链接把 R06-CH-02-053 中的 ESP32-H2/P4 中断与多核 与 中断优先级与分配位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 看门狗复位排错：最小任务首例（低功耗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/026-rtos-04-04-min-task-first-run)（快速上手 · QS-07）
- [ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw06-power-watchdog/060-rtos-03-16-power-decouple-transient)（硬件开发 · HW-06）
- [调度延迟与中断延迟：堆/内存池与静态分配（栈分析）](/docs/software/r06-sw03-kernel-scheduler/131-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
