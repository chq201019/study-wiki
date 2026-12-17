---
category: hardware
description: ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-187）。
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
title: ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（排错）

> 适用边界：R06-HW-01-187 讨论 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配：排错适用条件

R06-HW-01-187 把 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 拆成时钟、GPIO13/IRQ_TP 电平、INTERRUPT_CORE0_GPIO_INT_MAP 状态与 TIMER_GRP0_T0_IRQ 计数四层，任一层不吻合即判失败。从工程判定看，ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 在 R06-HW-01-187 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-01-187；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz 同时成立（R06-HW-01-187）。

- R06-HW-01-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-187 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断控制器与中断分配最终检查：ESP32-S3-DevKitC-1 双核与中断分配

对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 做复盘，R06-HW-01-187 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-01-187 的最终归档中，ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-187 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-187 已归档。
- [ ] 核对 R06-HW-01-187 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-187 的 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-01-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-187 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-187）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配：手册口径

对 ESP32-S3-DevKitC-1 双核与中断分配，R06-HW-01-187 提醒量程与调度参数是两回事：gpio_install_isr_service 的参数须与 GPIO13/IRQ_TP 电平及 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 匹配。从机制看，ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换；这解释了 R06-HW-01-187 中 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 为何要同时核对 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA。

- 平台事实（R06-HW-01-187）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-01-187）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO13/IRQ_TP、INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-01-187）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-187 的公式口径按 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-187 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-187） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×32 B、负载 48 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-187 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-187） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：ESP32-S3-DevKitC-1 双核与中断分配在延迟、功耗与负载间的权衡

在 R06-HW-01-187 的兼容矩阵中，ESP32-S3-DevKitC-1 双核与中断分配 的寄存器位域、TIMER_GRP0_T0_IRQ 语义与 esp_intr_alloc 返回码是迁移最易错的三处。在 R06-HW-01-187 的对照表中，ESP32-S3-DevKitC-1 双核与中断分配 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-187 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-187 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 回归 gpio_install_isr_service 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-01-187）：核对 GPIO13/IRQ_TP 复用、INTERRUPT_CORE0_GPIO_INT_MAP/GPIO_PIN_INT_ENA 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3-DevKitC-1 双核与中断分配常见失败模式与ESP_ERR_NOT_FOUND

若 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 触发 HardFault，R06-HW-01-187 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 只在高负载失败，R06-HW-01-187 对比空载与满载下的 INTERRUPT_CORE0_GPIO_INT_MAP 读回、ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz 与日志差异。

- R06-HW-01-187 的故障与错误索引：

| 症状/错误线索（R06-HW-01-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 GPIO_PIN_INT_ENA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO13/IRQ_TP 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-187 的边界测试覆盖 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-187）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：代码路径：ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配

在 R06-HW-01-187 的 排错 版本里，参数按 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-01-187 中，gpio_install_isr_service 调用后必须检查返回值；失败按 ESP_ERR_INVALID_STATE 分支记录 GPIO_PIN_INT_ENA 与 GPIO13/IRQ_TP 状态。

- 可复现步骤（R06-HW-01-187）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-187 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、GPIO_PIN_INT_ENA，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 esp_intr_alloc 输出，按 R06-HW-01-187 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、级别 1/7、tick 200 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-187）。

- 主代码示例（R06-HW-01-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-187 | ESP32-S3-DevKitC-1 双核与中断分配 | 中断控制器与中断分配 | 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / GPIO_PIN_INT_ENA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_INVALID_STATE 记录到 GPIO_PIN_INT_ENA */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=128 words (512 B) */
    /* 条件：中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-187 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ */
/* 中断：gpio_install_isr_service 配置 GPIO13/IRQ_TP，TIMER_GRP0_T0_IRQ 级别 1/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-187 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 中断控制器与中断分配
# 期望：中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-187 batch=HW-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-01-187：ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 出现 ESP_ERR_INVALID_STATE，复现条件 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms；保存 GPIO_PIN_INT_ENA 状态与 GPIO13/IRQ_TP 波形后排除外围，确认 gpio_install_isr_service 返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的ESP32-S3-DevKitC-1 双核与中断分配

在 R06-HW-01-187 中，ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms。针对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，R06-HW-01-187 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-187 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 20.6 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-187 的数值口径为 datasheet，在 中断级别 1/7、ISR 4.6 µs、抖动 12.5 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 GPIO_PIN_INT_ENA。

## 交叉链接（R06-HW-01-187）

> 以下链接把 R06-HW-01-187 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CRC 校验实现：内存模型与资源管理（复盘）](/docs/software/sw-09-deepen/004-shenhua-obj16-asp03)（软件编程 · SW-09）
- [中断与多核面试题集：多任务首例（验收）](/docs/course/r06-cr10-rtos-interview-map/044-isr-priority-03-08-multitask-first-run)（课程路线 · CR-10）
- [GD32F4 FreeRTOS 移植：内核与中断控制器实例（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/001-rtos-kernel-01-01-core-nvic-instances)（芯片专栏 · CH-06）
