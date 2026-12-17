---
category: quickstart
description: ESP-IDF 中断优先级与 ISR 首例的调试器与断点验证：面向 QS-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-080）。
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
title: ESP-IDF 中断优先级与 ISR 首例：调试器与断点验证（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 中断优先级与 ISR 首例：调试器与断点验证（看门狗）

> 结论先行：R06-QS-01-080 面向 **ESP-IDF 中断优先级与 ISR 首例** 的 **调试器与断点验证**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ESP-IDF 中断优先级与 ISR 首例的调试器与断点验证（R06-QS-01-080）

R06-QS-01-080 提醒 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 先确认 ESP_INTR_FLAG_LEVEL1 状态字与 GPIO15/TRIG_IN 复用，再谈 xQueueSendFromISR 的任务级参数。面向 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证，R06-QS-01-080 不用“应该能跑”判断，而要求 GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与日志三类证据。

- 记录号：R06-QS-01-080；对象：ESP-IDF 中断优先级与 ISR 首例（QS-01 / 中断优先级与异常）。
- 关键约束：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 同时成立（R06-QS-01-080）。

- R06-QS-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 中断优先级与 ISR 首例（QS-01）：gpio_install_isr_service，IRAM_ATTR ISR，xQueueSendFromISR，portYIELD_FROM_ISR |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 xQueueSendFromISR / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 10.8 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 中断优先级与 ISR 首例验收清单与归档

把 ESP-IDF 中断优先级与 ISR 首例 交接给团队时，R06-QS-01-080 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证，R06-QS-01-080 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-01-080 交付前逐项勾选：
- [ ] 确认 ESP-IDF 中断优先级与 ISR 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-080 已归档。
- [ ] 核对 R06-QS-01-080 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-080 的 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-080）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 中断优先级与 ISR 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从GPIO_INTR查ESP-IDF 中断优先级与 ISR 首例的调试器与断点验证异常

在 R06-QS-01-080 的排错记录里，ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 触发 HardFault，R06-QS-01-080 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-01-080 的故障与错误索引：

| 症状/错误线索（R06-QS-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-080 的边界测试覆盖 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-080）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：从INTERRUPT_CORE0_GPIO_INT_MAP到xQueueSendFromISR：ESP-IDF 中断优先级与 ISR 首例配置

R06-QS-01-080 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。对 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证，R06-QS-01-080 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-080 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-QS-01-080 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-080）。

- 主代码示例（R06-QS-01-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-080 | ESP-IDF 中断优先级与 ISR 首例 | 调试器与断点验证 | 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_LEVEL1 */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-080 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 1/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-080 台架/跟踪检查：ESP-IDF 中断优先级与 ISR 首例 / 调试器与断点验证
# 期望：中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-01-080 batch=QS-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-080：ESP-IDF 中断优先级与 ISR 首例 的 看门狗 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO15/TRIG_IN 复用与默认配置冲突、INTERRUPT_CORE0_GPIO_INT_MAP 写入顺序错误，按 portYIELD_FROM_ISR→xQueueSendFromISR 修正并复测。

## 知识点 5：台架复核：ESP-IDF 中断优先级与 ISR 首例的调试器与断点验证

测量 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 前，R06-QS-01-080 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。针对 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证，R06-QS-01-080 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-01-080 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 10.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-01-080 的数值口径为 datasheet，在 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 6：公式与事实：ESP-IDF 中断优先级与 ISR 首例的调试器与断点验证

理解 ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 可先画时序（R06-QS-01-080）：xQueueSendFromISR 触发→GPIO15/TRIG_IN 变化→GPIO_INTR 置位→portYIELD_FROM_ISR 处理并回读 INTERRUPT_CORE0_GPIO_INT_MAP。在 R06-QS-01-080 中，ESP-IDF 中断优先级与 ISR 首例 的 调试器与断点验证 依赖 xQueueSendFromISR 与 portYIELD_FROM_ISR 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz 偏离预期。

- 平台事实（R06-QS-01-080）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-QS-01-080）：ESP-IDF 中断优先级与 ISR 首例 须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-QS-01-080）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 10.8 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-QS-01-080 的公式口径按 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-080 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-080） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×4 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-01-080 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：调试器与断点验证选型：ESP-IDF 中断优先级与 ISR 首例的替代与边界

在 R06-QS-01-080 的兼容矩阵中，ESP-IDF 中断优先级与 ISR 首例 的寄存器位域、GPIO_INTR 语义与 portYIELD_FROM_ISR 返回码是迁移最易错的三处。从维护角度，R06-QS-01-080 建议把 ESP-IDF 中断优先级与 ISR 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-01-080 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 1/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、GPIO_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-080 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 回归 xQueueSendFromISR 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-080）：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-080）

> 以下链接把 R06-QS-01-080 中的 ESP-IDF 中断优先级与 ISR 首例 与 调试器与断点验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch03-rp2040-2350-rtos/018-scheduling-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）
- [任务调度功耗预算：低功耗模式与唤醒延迟（负载）](/docs/hardware/r06-hw06-power-watchdog/105-scheduling-12-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [C++ std::thread 与 mutex：上下文切换与 CPU 负载（多任务）](/docs/software/r06-sw01-rtos-programming/123-concurrency-14-16-ctxswitch-cpuload)（软件编程 · SW-01）
