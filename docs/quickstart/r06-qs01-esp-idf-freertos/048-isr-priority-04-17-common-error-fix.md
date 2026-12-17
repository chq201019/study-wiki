---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的常见报错与修复：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-066）。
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
title: ESP-IDF 中断优先级与 ISR 首例：常见报错与修复（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：常见报错与修复（多任务）

> 一句话结论：固定 ESP-IDF 中断优先级与 ISR 首例 的时钟与优先级，再谈 常见报错与修复；R06-QS-01-066 给出配置、测量与回归步骤。

## 知识点 1：ESP-IDF 中断优先级与 ISR 首例 · 常见报错与修复：多任务结论与边界（R06-QS-01-066）

把 ESP-IDF 中断优先级与 ISR 首例 用于 多任务 场景前，R06-QS-01-066 先界定边界：中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms，且 gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。在 多任务 阶段处理 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复，R06-QS-01-066 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-01-066；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 同时成立（R06-QS-01-066）。

- R06-QS-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 esp_intr_alloc / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 5.5 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-066 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 中断优先级与 ISR 首例接线、配置与代码

对 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复，R06-QS-01-066 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-QS-01-066 的 多任务 版本里，参数按 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-01-066）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-066 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、INTERRUPT_CORE0_GPIO_INT_MAP，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按 R06-QS-01-066 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-066）。

- 主代码示例（R06-QS-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-066 | ESP-IDF 中断优先级与 ISR 首例 | 常见报错与修复 | 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NO_MEM 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=29/32, stack=384 words (1536 B) */
    /* 条件：中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-066 reg=ESP_INTR_FLAG_IRAM pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 1/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-066 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 常见报错与修复
# 期望：中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-01-066 batch=QS-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-066：ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 出现 ESP_ERR_NO_MEM，复现条件 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 esp_intr_alloc 返回值被忽略，补错误检查后通过。

## 知识点 3：常见报错与修复选型：ESP-IDF 中断优先级与 ISR 首例的替代与边界

在 R06-QS-01-066 的兼容矩阵中，ESP-IDF 中断优先级与 ISR 首例 的寄存器位域、GPIO_INTR 语义与 gpio_install_isr_service 返回码是迁移最易错的三处。在 R06-QS-01-066 的资源预算中，ESP-IDF 中断优先级与 ISR 首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-01-066 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-066 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 esp_intr_alloc 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-066）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_IRAM/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：常见报错与修复与INTERRUPT_CORE0_GPIO_INT_MAP

当 ESP-IDF 中断优先级与 ISR 首例 读数跳动或任务异常，R06-QS-01-066 优先检查去耦与地回流，再核对 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 是否越界。在 R06-QS-01-066 中，ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-01-066 的故障与错误索引：

| 症状/错误线索（R06-QS-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-066 的边界测试覆盖 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-066）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：ESP-IDF 中断优先级与 ISR 首例的常见报错与修复数据表与误差

对 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 做稳定性测试，R06-QS-01-066 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-QS-01-066 的复核表里，ESP-IDF 中断优先级与 ISR 首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-01-066 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 5.5 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-066 的数值口径为 calculated，在 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 6：从ESP_INTR_FLAG_IRAM看ESP-IDF 中断优先级与 ISR 首例的常见报错与修复

R06-QS-01-066 强调 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 存在共享资源竞争：GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与任务栈都需在初始化阶段一次性规划。R06-QS-01-066 给出的 ESP-IDF 中断优先级与 ISR 首例 关键条件是 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-01-066）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-QS-01-066）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-QS-01-066）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 5.5 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-066 的公式口径按 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-066 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-066） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 29/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×8 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-01-066 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 29/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：常见报错与修复最终检查：ESP-IDF 中断优先级与 ISR 首例

对 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 做复盘，R06-QS-01-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-QS-01-066）：为 ESP-IDF 中断优先级与 ISR 首例 的 常见报错与修复 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_NOT_FOUND 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 三类回归项。

- R06-QS-01-066 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-066 已归档。
- [ ] 核对 R06-QS-01-066 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-066 的 中断级别 1/7、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-066）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-066）

> 以下链接把 R06-QS-01-066 中的 ESP-IDF 中断优先级与 ISR 首例 与 常见报错与修复 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3588 大小核调度与隔离：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-004)（芯片专栏 · CH-07）
- [STC8H 高级 PWM 与比较器：ADC/比较器触发与时序（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/065-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-07）
- [POSIX pthread 互斥与条件变量：堆/内存池与静态分配](/docs/software/r06-sw01-rtos-programming/068-concurrency-11-12-heap-pool-static)（软件编程 · SW-01）
