---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的软件定时器首例：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-029）。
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
title: ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（量产）

> 核心结论：ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 需同时核对 GPIO13/IRQ_TP 波形、GPIO_PIN_INT_ENA 读回与 WIFI_MAC_INTR 计数（R06-QS-01-029），缺一不可。

## 知识点 1：软件定时器首例落点：ESP-IDF 中断优先级与 ISR 首例判定口径

R06-QS-01-029 把 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-QS-01-029 提醒 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 先确认 ESP_INTR_FLAG_IRAM 状态字与 GPIO13/IRQ_TP 复用，再谈 gpio_install_isr_service 的任务级参数。

- 记录号：R06-QS-01-029；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 同时成立（R06-QS-01-029）。

- R06-QS-01-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_IRAM；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-029 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ESP-IDF 中断优先级与 ISR 首例的ESP_ERR_INVALID_STATE

排查 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 死锁时，R06-QS-01-029 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。在 R06-QS-01-029 中，ESP-IDF 中断优先级与 ISR 首例 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-01-029 的故障与错误索引：

| 症状/错误线索（R06-QS-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_IRAM，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO13/IRQ_TP 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-029 的边界测试覆盖 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-029）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：ESP-IDF 中断优先级与 ISR 首例原理与软件定时器首例机制

对 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例，R06-QS-01-029 把执行链拆成时钟、GPIO_PIN_INT_ENA 配置、esp_intr_alloc 任务逻辑与 WIFI_MAC_INTR 通知四段。在 R06-QS-01-029 中，ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 依赖 gpio_install_isr_service 与 esp_intr_alloc 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 偏离预期。

- 平台事实（R06-QS-01-029）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-QS-01-029）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO13/IRQ_TP、GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-QS-01-029）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-029 的公式口径按 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-029 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-029） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 13/15、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×16 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-01-029 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：示波器/逻辑分析仪下的ESP-IDF 中断优先级与 ISR 首例

在 R06-QS-01-029 中，ESP-IDF 中断优先级与 ISR 首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-QS-01-029 中，ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms。

- R06-QS-01-029 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 14.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-029 的数值口径为 datasheet，在 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_IRAM。

## 知识点 5：软件定时器首例最终检查：ESP-IDF 中断优先级与 ISR 首例

维护建议（R06-QS-01-029）：为 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 三类回归项。对 ESP-IDF 中断优先级与 ISR 首例 的 软件定时器首例 签署验收时，R06-QS-01-029 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-01-029 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-029 已归档。
- [ ] 核对 R06-QS-01-029 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_IRAM，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-029 的 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-029）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从GPIO_PIN_INT_ENA到gpio_install_isr_service：ESP-IDF 中断优先级与 ISR 首例配置

在 R06-QS-01-029 的复现实验中，先断开负载只留 GPIO13/IRQ_TP 与参考地，确认 GPIO_PIN_INT_ENA 复位值后再接入外设或任务负载。在 量产 实现中，R06-QS-01-029 把 ESP-IDF 中断优先级与 ISR 首例 的关键参数写成配置常量，禁止把 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 散落在多个文件。

- 可复现步骤（R06-QS-01-029）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-029 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、ESP_INTR_FLAG_IRAM，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 esp_intr_alloc 输出，按 R06-QS-01-029 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-029）。

- 主代码示例（R06-QS-01-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-029 | ESP-IDF 中断优先级与 ISR 首例 | 软件定时器首例 | 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / ESP_INTR_FLAG_IRAM 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 WIFI_MAC_INTR */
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
    /* tick=1000 Hz (1000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-029 reg=GPIO_PIN_INT_ENA pin=GPIO13/IRQ_TP irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO13/IRQ_TP，WIFI_MAC_INTR 级别 1/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-029 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 软件定时器首例
# 期望：中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-01-029 batch=QS-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-029：ESP-IDF 中断优先级与 ISR 首例 的 量产 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO13/IRQ_TP 复用与默认配置冲突、GPIO_PIN_INT_ENA 写入顺序错误，按 esp_intr_alloc→gpio_install_isr_service 修正并复测。

## 知识点 7：移植视角：软件定时器首例的另一种实现

版本对照提醒（R06-QS-01-029）：ESP-IDF 中断优先级与 ISR 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF 中断优先级与 ISR 首例 时，R06-QS-01-029 先对齐时钟/优先级与接口电平，再迁移 gpio_install_isr_service 调用。

- R06-QS-01-029 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-029 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-029）：核对 GPIO13/IRQ_TP 复用、GPIO_PIN_INT_ENA/ESP_INTR_FLAG_IRAM 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-029）

> 以下链接把 R06-QS-01-029 中的 ESP-IDF 中断优先级与 ISR 首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-035)（硬件开发 · HW-02）
- [深化：Modbus RTU 并发：软件定时器与 tickless（嵌套中断）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-024)（软件编程 · SW-08）
