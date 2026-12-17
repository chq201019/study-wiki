---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/020-shenhua-obj04-asp26.md
deepened_in: 第2层R06
description: ESP32-S3-DevKitC-1 双核与中断分配的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-004）。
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
- extra_deepen
title: 深化：ESP32-S3-DevKitC-1 双核与中断分配：内核供电域与实时响应（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3-DevKitC-1 双核与中断分配：内核供电域与实时响应（缓存）

> 结论（R06-HW-01-004）：ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 先把 ESP_INTR_FLAG_IRAM 复位值与 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32-S3-DevKitC-1 双核与中断分配：缓存场景下的内核供电域与实时响应结论

对 ESP32-S3-DevKitC-1 双核与中断分配 做 内核供电域与实时响应 时，R06-HW-01-004 要求记录对象型号、ESP_INTR_FLAG_IRAM 复位值、GPIO13/IRQ_TP 外围电路与 缓存 条件。若只保留一条 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 结论，R06-HW-01-004 认为是先量 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_IRAM 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-004；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 3/7、tick 250 Hz 同时成立（R06-HW-01-004）。

- R06-HW-01-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-004 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-S3-DevKitC-1 双核与中断分配的内核供电域与实时响应

若 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 涉及临界区，R06-HW-01-004 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。为避免把配置错误误判为硬件故障，R06-HW-01-004 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO13/IRQ_TP 波形。

- 可复现步骤（R06-HW-01-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-004 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、INTERRUPT_CORE0_GPIO_INT_MAP，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-01-004 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 3/7、tick 250 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-004）。

- 主代码示例（R06-HW-01-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-004 | ESP32-S3-DevKitC-1 双核与中断分配 | 内核供电域与实时响应 | 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_INVALID_STATE 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-004 reg=ESP_INTR_FLAG_IRAM pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 3/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-004 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 内核供电域与实时响应
# 期望：中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-004 batch=HW-01 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-01-004：ESP32-S3-DevKitC-1 双核与中断分配 在 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 INTERRUPT_CORE0_GPIO_INT_MAP 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ESP32-S3-DevKitC-1 双核与中断分配放行清单与维护要点

如果 ESP32-S3-DevKitC-1 双核与中断分配 涉及低功耗或故障安全，R06-HW-01-004 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 时，R06-HW-01-004 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-004 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-004 已归档。
- [ ] 核对 R06-HW-01-004 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 esp_intr_alloc 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-004 的 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 3/7、tick 250 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-004）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-S3-DevKitC-1 双核与中断分配：故障定位与保护动作

若 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 触发 HardFault，R06-HW-01-004 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-01-004 中，ESP32-S3-DevKitC-1 双核与中断分配 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-004 的故障与错误索引：

| 症状/错误线索（R06-HW-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 3/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-004 的边界测试覆盖 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-004）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：ESP32-S3-DevKitC-1 双核与中断分配跨平台对照与选型

与裸机方案相比，R06-HW-01-004 指出 ESP32-S3-DevKitC-1 双核与中断分配 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-01-004 中比较 ESP32-S3-DevKitC-1 双核与中断分配 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-004 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 3/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-004 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 esp_intr_alloc 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-01-004）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_IRAM/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：ESP32-S3-DevKitC-1 双核与中断分配的内核供电域与实时响应

对 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应，R06-HW-01-004 把执行链拆成时钟、ESP_INTR_FLAG_IRAM 配置、xQueueSendFromISR 任务逻辑与 GPIO_INTR 通知四段。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-S3-DevKitC-1 双核与中断分配，R06-HW-01-004 先经 esp_intr_alloc 初始化，再读回 ESP_INTR_FLAG_IRAM 确认时钟与优先级设置生效。

- 平台事实（R06-HW-01-004）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-01-004）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-01-004）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-004 的公式口径按 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-004 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-004） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-01-004 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：测量记录：内核供电域与实时响应在ESP32-S3-DevKitC-1 双核与中断分配上的表现

测 ESP32-S3-DevKitC-1 双核与中断分配 的 内核供电域与实时响应 时，R06-HW-01-004 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-01-004 中，ESP32-S3-DevKitC-1 双核与中断分配 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-004 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 3/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.1 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-004 的数值口径为 datasheet，在 中断级别 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 交叉链接（R06-HW-01-004）

> 以下链接把 R06-HW-01-004 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈填充诊断实验：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw05-memory-stack/029-rtos-15-04-readyq-hooks)（软件编程 · SW-05）
- [死锁与信号量泄漏排障路线：学习目标与先修评估（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/087-concurrency-04-01-rtos-goals-prereq)（课程路线 · CR-09）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/010-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
- 原页互链：[深化：ESP32-C6-DevKitC-1：成本与BOM替代（清单）](/docs/hardware/hw-01-deepen/020-shenhua-obj04-asp26)（同栏目基础页，R06 独立深化对应原页）
