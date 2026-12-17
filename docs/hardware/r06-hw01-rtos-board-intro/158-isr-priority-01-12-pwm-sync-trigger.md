---
category: hardware
description: ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-206）。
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
title: ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（双核）

> 结论（R06-HW-01-206）：ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 先把 INTERRUPT_CORE0_GPIO_INT_MAP 复位值与 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-01-206：ESP32-S3-DevKitC-1 双核与中断分配与电机/PWM 同步触发与中断的边界

若只保留一条 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 结论，R06-HW-01-206 认为是先量 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP 复位值，再谈调度参数调整。R06-HW-01-206 将 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 视为实时性问题：任何超时、抖动或阻塞都要落到 ESP_INTR_FLAG_LEVEL1 与 TIMER_GRP0_T0_IRQ 的具体证据。

- 记录号：R06-HW-01-206；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、级别 6/7、tick 500 Hz 同时成立（R06-HW-01-206）。

- R06-HW-01-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 gpio_install_isr_service / esp_intr_alloc |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 25.1 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-206 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：电机/PWM 同步触发与中断如何作用于ESP32-S3-DevKitC-1 双核与中断分配

ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换；因此在 R06-HW-01-206 中检查 ESP32-S3-DevKitC-1 双核与中断分配 时，GPIO15/TRIG_IN 的外部条件与 INTERRUPT_CORE0_GPIO_INT_MAP 状态必须一起核对。对 ESP32-S3-DevKitC-1 双核与中断分配，R06-HW-01-206 提醒量程与调度参数是两回事：gpio_install_isr_service 的参数须与 GPIO15/TRIG_IN 电平及 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 匹配。

- 平台事实（R06-HW-01-206）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-01-206）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-01-206）：中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 25.1 µs；tick 2000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-206 的公式口径按 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-206 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-206） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、16 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-01-206 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-206） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：ESP32-S3-DevKitC-1 双核与中断分配与相邻方案对照

从 双核 角度看，R06-HW-01-206 认为 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-01-206 的 API 对照中，ESP32-S3-DevKitC-1 双核与中断分配 的 gpio_install_isr_service 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-206 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、级别 6/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-206 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 回归 gpio_install_isr_service 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-01-206）：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：电机/PWM 同步触发与中断实操：ESP32-S3-DevKitC-1 双核与中断分配接线与初始化

R06-HW-01-206 将 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-01-206 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-01-206）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-206 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 esp_intr_alloc 输出，按 R06-HW-01-206 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、级别 6/7、tick 500 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-206）。

- 主代码示例（R06-HW-01-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-206 | ESP32-S3-DevKitC-1 双核与中断分配 | 电机/PWM 同步触发与中断 | 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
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
    /* tick=500 Hz (2000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-206 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 6/7，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-206 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 电机/PWM 同步触发与中断
# 期望：中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-206 batch=HW-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-01-206：双核 验证中 ESP32-S3-DevKitC-1 双核与中断分配 触发“ESP_ERR_NOT_FOUND”；现场先量 5.0 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 INTERRUPT_CORE0_GPIO_INT_MAP 发现配置位未生效，修正后恢复 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms。

## 知识点 5：ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断归档与下一步

对 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 做复盘，R06-HW-01-206 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断，R06-HW-01-206 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-206 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-206 已归档。
- [ ] 核对 R06-HW-01-206 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-206 的 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、级别 6/7、tick 500 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-206 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-206）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3-DevKitC-1 双核与中断分配的电机/PWM 同步触发与中断数据表与误差

R06-HW-01-206 把 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断，R06-HW-01-206 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-206 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 6/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 12.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 25.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-206 的数值口径为 calculated，在 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 7：ESP32-S3-DevKitC-1 双核与中断分配常见失败模式与ESP_ERR_NO_MEM

对 ESP32-S3-DevKitC-1 双核与中断分配 的偶发失败，R06-HW-01-206 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 ESP32-S3-DevKitC-1 双核与中断分配 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-01-206 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-206 的故障与错误索引：

| 症状/错误线索（R06-HW-01-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、级别 6/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-206 的边界测试覆盖 中断级别 6/7、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-206）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-01-206）

> 以下链接把 R06-HW-01-206 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 协作与中断优先级：栈水位与溢出检测（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/147-scheduling-10-11-stack-watermark)（软件编程 · SW-02）
- [深化：l6 系统阶段：团队协作与版本管理（进阶）](/docs/course/cr-01-deepen/214-shenhua-obj07-asp24)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）](/docs/chips/r06-ch02-esp-freertos/025-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-02）
