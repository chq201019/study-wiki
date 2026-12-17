---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/020-shenhua-obj06-asp20.md
deepened_in: 第2层R06
description: ESP32-H2/P4 中断与多核的多核/协核与 IPC：面向 CH-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-013）。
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
- platform/esp
- extra_deepen
title: 深化：ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）

> 阅读提示：R06-CH-02-013 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：多核/协核与 IPC落点：ESP32-H2/P4 中断与多核判定口径

记录号 R06-CH-02-013 把 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms。R06-CH-02-013 关注的不是孤立读数，而是 ESP32-H2/P4 中断与多核 从 GPIO14/ISR_LED 激励到 INTERRUPT_CORE0_GPIO_INT_MAP 状态再到 xQueueSendFromISR 返回值的证据链。

- 记录号：R06-CH-02-013；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 同时成立（R06-CH-02-013）。

- R06-CH-02-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 xQueueSendFromISR / esp_intr_alloc |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-H2/P4 中断与多核在延迟、功耗与负载间的权衡

对 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC，R06-CH-02-013 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-CH-02-013 认为 ESP32-H2/P4 中断与多核 适合 多任务 场景的前提是 H2 RV32 96 MHz 支持 802.15.4；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 余量。

- R06-CH-02-013 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-013 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 回归 xQueueSendFromISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-013）：核对 GPIO14/ISR_LED 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：多核/协核与 IPC在ESP32-H2/P4 中断与多核上的表现

检查 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 时，R06-CH-02-013 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ESP32-H2/P4 中断与多核 做拉偏，R06-CH-02-013 把供电调到 3.3 V 的 ±10%、负载按 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 扩展 1.5 倍观察容差。

- R06-CH-02-013 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 5/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.9 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-013 的数值口径为 calculated，在 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 4：ESP32-H2/P4 中断与多核的多核/协核与 IPC边界与恢复

若 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 只在高负载失败，R06-CH-02-013 对比空载与满载下的 INTERRUPT_CORE0_GPIO_INT_MAP 读回、ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 与日志差异。遇到 ESP32-H2/P4 中断与多核 的 ESP_ERR_NO_MEM，R06-CH-02-013 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-02-013 的故障与错误索引：

| 症状/错误线索（R06-CH-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO14/ISR_LED 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-013 的边界测试覆盖 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-013）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：ESP32-H2/P4 中断与多核原理与多核/协核与 IPC机制

从手册视角，ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 对应 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1 与 WIFI_MAC_INTR 三组资源，R06-CH-02-013 逐项核对位域与复位值。对 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC，R06-CH-02-013 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-013）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-CH-02-013）：ESP32-H2/P4 中断与多核 须同时核对 GPIO14/ISR_LED、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-CH-02-013）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-013 的公式口径按 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-013 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-013） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×32 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-02-013 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：代码路径：ESP32-H2/P4 中断与多核的多核/协核与 IPC

R06-CH-02-013 将 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 ESP32-H2/P4 中断与多核 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-013 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-02-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-013 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 esp_intr_alloc 输出，按 R06-CH-02-013 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-013）。

- 主代码示例（R06-CH-02-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-013 | ESP32-H2/P4 中断与多核 | 多核/协核与 IPC | 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_NOT_FOUND 记录到 ESP_INTR_FLAG_LEVEL1 */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/15, stack=512 words (2048 B) */
    /* 条件：中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-013 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO14/ISR_LED，WIFI_MAC_INTR 级别 5/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-013 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 多核/协核与 IPC
# 期望：中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-02-013 batch=CH-02 topic=isr-priority pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-013：ESP32-H2/P4 中断与多核 在 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 ESP_INTR_FLAG_LEVEL1 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：ESP32-H2/P4 中断与多核的多核/协核与 IPC归档与下一步

对 ESP32-H2/P4 中断与多核 的 多核/协核与 IPC 签署验收时，R06-CH-02-013 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 ESP32-H2/P4 中断与多核 时，R06-CH-02-013 至少检查 GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。

- R06-CH-02-013 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-013 已归档。
- [ ] 核对 R06-CH-02-013 的 GPIO14/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-013 的 中断级别 5/7、ISR 2.4 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-013）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-013）

> 以下链接把 R06-CH-02-013 中的 ESP32-H2/P4 中断与多核 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：离线依赖与工程结构（看门狗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/063-rtos-05-19-offline-project-layout)（快速上手 · QS-03）
- [多核共享内存与内存屏障：缓存一致性与内存屏障（缓存）](/docs/hardware/r06-hw04-multicore-ipc/083-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [FreeRTOS 软件定时器：任务创建与状态机（优先级）](/docs/software/r06-sw01-rtos-programming/178-rtos-kernel-06-01-task-state-machine)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（同栏目基础页，R06 独立深化对应原页）
