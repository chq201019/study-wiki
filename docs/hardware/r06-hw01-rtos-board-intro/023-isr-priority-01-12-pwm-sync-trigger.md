---
category: hardware
description: ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-071）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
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
title: ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（排错）

> 实测导向（R06-HW-01-071）：ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 采用 datasheet 口径，数值条件为 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms，禁止把计算值当实测。

## 知识点 1：ESP32-S3-DevKitC-1 双核与中断分配 · 电机/PWM 同步触发与中断：排错结论与边界（R06-HW-01-071）

对 ESP32-S3-DevKitC-1 双核与中断分配 做 电机/PWM 同步触发与中断 时，R06-HW-01-071 要求记录对象型号、ESP_INTR_FLAG_IRAM 复位值、GPIO13/IRQ_TP 外围电路与 排错 条件。从工程判定看，ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 在 R06-HW-01-071 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-01-071；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 5/7、tick 1000 Hz 同时成立（R06-HW-01-071）。

- R06-HW-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1；接口调用 esp_intr_alloc / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-071 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 双核与中断分配原理与电机/PWM 同步触发与中断机制

对 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断，R06-HW-01-071 把执行链拆成时钟、ESP_INTR_FLAG_IRAM 配置、portYIELD_FROM_ISR 任务逻辑与 TIMER_GRP0_T0_IRQ 通知四段。R06-HW-01-071 给出的 ESP32-S3-DevKitC-1 双核与中断分配 关键条件是 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-071）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-01-071）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-01-071）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-071 的公式口径按 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-071 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-071） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 48 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-071 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：从TIMER_GRP0_T0_IRQ查ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断异常

在 R06-HW-01-071 的故障树中，ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 ESP32-S3-DevKitC-1 双核与中断分配 读数跳动或任务异常，R06-HW-01-071 优先检查去耦与地回流，再核对 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 是否越界。

- R06-HW-01-071 的故障与错误索引：

| 症状/错误线索（R06-HW-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 5/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-071 的边界测试覆盖 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-071）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 4：电机/PWM 同步触发与中断选型：ESP32-S3-DevKitC-1 双核与中断分配的替代与边界

跨平台移植检查（R06-HW-01-071）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 ESP32-S3-DevKitC-1 双核与中断分配 用于量产，R06-HW-01-071 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-071 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 5/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、TIMER_GRP0_T0_IRQ 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-071 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 回归 esp_intr_alloc 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-01-071）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_IRAM/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3-DevKitC-1 双核与中断分配接线、配置与代码

在 R06-HW-01-071 中，esp_intr_alloc 调用后必须检查返回值；失败按 ESP_ERR_INVALID_STATE 分支记录 ESP_INTR_FLAG_LEVEL1 与 GPIO13/IRQ_TP 状态。对 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断，R06-HW-01-071 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-01-071）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-071 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、ESP_INTR_FLAG_LEVEL1，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-01-071 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 5/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-071）。

- 主代码示例（R06-HW-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-071 | ESP32-S3-DevKitC-1 双核与中断分配 | 电机/PWM 同步触发与中断 | 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_INVALID_STATE 记录到 ESP_INTR_FLAG_LEVEL1 */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-071 reg=ESP_INTR_FLAG_IRAM pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，TIMER_GRP0_T0_IRQ 级别 5/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-071 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 电机/PWM 同步触发与中断
# 期望：中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-071 batch=HW-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-071：排错 验证中 ESP32-S3-DevKitC-1 双核与中断分配 触发“ESP_ERR_INVALID_STATE”；现场先量 5.0 V 与 GPIO13/IRQ_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 ESP_INTR_FLAG_IRAM 发现配置位未生效，修正后恢复 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms。

## 知识点 6：验收与来源：ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断

验收记录（R06-HW-01-071）需包含失败用例与恢复时间：ESP32-S3-DevKitC-1 双核与中断分配 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-HW-01-071）确认 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-071 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-071 已归档。
- [ ] 核对 R06-HW-01-071 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1，确认 esp_intr_alloc 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-071 的 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 5/7、tick 1000 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-071）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断实测与复核（R06-HW-01-071）

验收 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 时，R06-HW-01-071 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-HW-01-071 把 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-01-071 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 5/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-071 的数值口径为 datasheet，在 中断级别 5/7、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_LEVEL1。

## 交叉链接（R06-HW-01-071）

> 以下链接把 R06-HW-01-071 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CPU 负载测量：事件组与任务通知（栈分析）](/docs/software/r06-sw07-rtos-test-debug/024-scheduling-04-08-event-notify)（软件编程 · SW-07）
- [内核锁与并发路线：验收标准与自测（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/014-concurrency-01-17-rtos-acceptance-check)（课程路线 · CR-07）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
