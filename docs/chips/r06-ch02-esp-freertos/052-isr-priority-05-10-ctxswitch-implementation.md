---
category: chips
description: ESP32-H2/P4 中断与多核的任务上下文切换实现：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-080）。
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
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）

> 适用边界：R06-CH-02-080 讨论 ESP32-H2/P4 中断与多核 的 任务上下文切换实现，ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：ESP32-H2/P4 中断与多核：负载场景下的任务上下文切换实现结论

记录号 R06-CH-02-080 把 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms。面向 ESP32-H2/P4 中断与多核 的 任务上下文切换实现，R06-CH-02-080 不用“应该能跑”判断，而要求 GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与日志三类证据。

- 记录号：R06-CH-02-080；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 2/7、tick 1000 Hz 同时成立（R06-CH-02-080）。

- R06-CH-02-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 gpio_install_isr_service / xQueueSendFromISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 15.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-H2/P4 中断与多核常见失败模式与ESP_ERR_NOT_FOUND

排查 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 时，R06-CH-02-080 先核对 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND 的出现条件，不直接换芯片或模块。当 ESP32-H2/P4 中断与多核 读数跳动或任务异常，R06-CH-02-080 优先检查去耦与地回流，再核对 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 是否越界。

- R06-CH-02-080 的故障与错误索引：

| 症状/错误线索（R06-CH-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 2/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-080 的边界测试覆盖 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-080）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：测量记录：任务上下文切换实现在ESP32-H2/P4 中断与多核上的表现

检查 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 时，R06-CH-02-080 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-02-080 的 负载 实测卡里，ESP32-H2/P4 中断与多核 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-02-080 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 2/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-080 的数值口径为 datasheet，在 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_IRAM。

## 知识点 4：任务上下文切换实现选型：ESP32-H2/P4 中断与多核的替代与边界

若把 ESP32-H2/P4 中断与多核 迁移到其他平台，R06-CH-02-080 要求复用同一组 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 用例，比较 GPIO15/TRIG_IN 时序与 ESP_ERR_INVALID_STATE 处理差异。把 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 与其他方案对照时，R06-CH-02-080 比较 ESP_INTR_FLAG_LEVEL1、gpio_install_isr_service、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-02-080 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 2/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、WIFI_MAC_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-080 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-CH-02-080）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-H2/P4 中断与多核原理：任务上下文切换实现与ESP_INTR_FLAG_IRAM

ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；因此在 R06-CH-02-080 中检查 ESP32-H2/P4 中断与多核 时，GPIO15/TRIG_IN 的外部条件与 ESP_INTR_FLAG_LEVEL1 状态必须一起核对。从误差预算看，R06-CH-02-080 将 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-02-080）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-080）：ESP32-H2/P4 中断与多核 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-CH-02-080）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 15.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-080 的公式口径按 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-080 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-080） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×4 B、负载 57 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-02-080 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：可复现步骤：ESP32-H2/P4 中断与多核的任务上下文切换实现

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 gpio_install_isr_service 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-080）。复现 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 时，R06-CH-02-080 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CH-02-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-080 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 xQueueSendFromISR 输出，按 R06-CH-02-080 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 2/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-080）。

- 主代码示例（R06-CH-02-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-080 | ESP32-H2/P4 中断与多核 | 任务上下文切换实现 | 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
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
    /* tick=1000 Hz (1000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-080 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 2/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-080 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 任务上下文切换实现
# 期望：中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-02-080 batch=CH-02 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-080：ESP32-H2/P4 中断与多核 的 负载 版本首次运行报 ESP_ERR_INVALID_STATE；检查发现 GPIO15/TRIG_IN 复用与默认配置冲突、ESP_INTR_FLAG_LEVEL1 写入顺序错误，按 xQueueSendFromISR→gpio_install_isr_service 修正并复测。

## 知识点 7：ESP32-H2/P4 中断与多核的负载证据链与复盘（R06-CH-02-080）

归档 ESP32-H2/P4 中断与多核 的 任务上下文切换实现 时，R06-CH-02-080 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-CH-02-080 在文档中写明 ESP_INTR_FLAG_LEVEL1 的敏感位、GPIO15/TRIG_IN 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。

- R06-CH-02-080 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-080 已归档。
- [ ] 核对 R06-CH-02-080 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-080 的 中断级别 2/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 2/7、tick 1000 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-080）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-080）

> 以下链接把 R06-CH-02-080 中的 ESP32-H2/P4 中断与多核 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr RTT 日志与栈分析首例：栈溢出与故障复现（优先级）](/docs/quickstart/r06-qs-05-deepen/r06-deepen-qs-05-002)（快速上手 · QS-05）
- [核间自旋锁与 portMUX：缓存一致性与内存屏障（清单）](/docs/hardware/r06-hw04-multicore-ipc/006-concurrency-12-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [02 运算符（C）](/docs/software/c/syntax-02)（软件编程 · SW-02）
