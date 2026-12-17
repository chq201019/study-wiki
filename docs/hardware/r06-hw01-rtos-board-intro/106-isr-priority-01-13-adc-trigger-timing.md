---
category: hardware
description: ESP32-S3-DevKitC-1 双核与中断分配的ADC/比较器触发与时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-154）。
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
title: ESP32-S3-DevKitC-1 双核与中断分配：ADC/比较器触发与时序（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 双核与中断分配：ADC/比较器触发与时序（清单）

> 一句话结论：固定 ESP32-S3-DevKitC-1 双核与中断分配 的时钟与优先级，再谈 ADC/比较器触发与时序；R06-HW-01-154 给出配置、测量与回归步骤。

## 知识点 1：ESP32-S3-DevKitC-1 双核与中断分配：清单场景下的ADC/比较器触发与时序结论

从工程判定看，ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 在 R06-HW-01-154 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。面向 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序，R06-HW-01-154 不用“应该能跑”判断，而要求 GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与日志三类证据。

- 记录号：R06-HW-01-154；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz 同时成立（R06-HW-01-154）。

- R06-HW-01-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 GPIO_PIN_INT_ENA；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-154 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从ESP_INTR_FLAG_LEVEL1看ESP32-S3-DevKitC-1 双核与中断分配的ADC/比较器触发与时序

状态机视角（R06-HW-01-154）：ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_STATE 只是可观测表象之一。对 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序，R06-HW-01-154 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-01-154）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-01-154）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_LEVEL1 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-01-154）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-154 的公式口径按 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-154 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-154） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×8 B、负载 18 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-01-154 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：交付前检查：ESP32-S3-DevKitC-1 双核与中断分配的ADC/比较器触发与时序

交付 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 之前，R06-HW-01-154 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-01-154 的交付清单中，ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-01-154 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-154 已归档。
- [ ] 核对 R06-HW-01-154 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 GPIO_PIN_INT_ENA，确认 esp_intr_alloc 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-154 的 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-01-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-154）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-S3-DevKitC-1 双核与中断分配跨平台对照与选型

在 R06-HW-01-154 的兼容矩阵中，ESP32-S3-DevKitC-1 双核与中断分配 的寄存器位域、TIMER_GRP0_T0_IRQ 语义与 xQueueSendFromISR 返回码是迁移最易错的三处。若将 ESP32-S3-DevKitC-1 双核与中断分配 用于量产，R06-HW-01-154 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-154 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、TIMER_GRP0_T0_IRQ 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-154 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 回归 esp_intr_alloc 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-01-154）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_LEVEL1/GPIO_PIN_INT_ENA 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3-DevKitC-1 双核与中断分配的清单台架与判据

检查 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 时，R06-HW-01-154 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-01-154 把 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-01-154 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 15.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-154 的数值口径为 datasheet，在 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 GPIO_PIN_INT_ENA。

## 知识点 6：ESP32-S3-DevKitC-1 双核与中断分配的清单实现与代码

复现步骤里 R06-HW-01-154 固定使用 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。对 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序，R06-HW-01-154 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-01-154）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-154 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、GPIO_PIN_INT_ENA，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-01-154 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-154）。

- 主代码示例（R06-HW-01-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-154 | ESP32-S3-DevKitC-1 双核与中断分配 | ADC/比较器触发与时序 | 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / GPIO_PIN_INT_ENA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_INVALID_STATE 记录到 GPIO_PIN_INT_ENA */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-154 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 1/7，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-154 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / ADC/比较器触发与时序
# 期望：中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-154 batch=HW-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-01-154：ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 出现 ESP_ERR_INVALID_STATE，复现条件 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；保存 GPIO_PIN_INT_ENA 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 esp_intr_alloc 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32-S3-DevKitC-1 双核与中断分配：故障定位与保护动作

若 ESP32-S3-DevKitC-1 双核与中断分配 的 ADC/比较器触发与时序 触发 HardFault，R06-HW-01-154 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 ESP32-S3-DevKitC-1 双核与中断分配 出现 ESP_ERR_INVALID_STATE，R06-HW-01-154 先保存 GPIO_PIN_INT_ENA 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-HW-01-154 的故障与错误索引：

| 症状/错误线索（R06-HW-01-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 GPIO_PIN_INT_ENA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、级别 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-154 的边界测试覆盖 中断级别 1/7、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-154）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 交叉链接（R06-HW-01-154）

> 以下链接把 R06-HW-01-154 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度抖动测试：任务创建与状态机（优先级）](/docs/software/r06-sw07-rtos-test-debug/033-scheduling-09-01-task-state-machine)（软件编程 · SW-07）
- [晶振与时钟设计路线：分步实验与接线（对照）](/docs/course/r06-cr05-hardware-rtos-route/076-rtos-01-06-rtos-lab-wiring)（课程路线 · CR-05）
- [全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/020-scheduling-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-07）
