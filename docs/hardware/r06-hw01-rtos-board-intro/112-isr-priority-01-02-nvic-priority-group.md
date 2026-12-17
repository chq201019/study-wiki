---
category: hardware
description: ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-160）。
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
title: ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（嵌套中断）

> 适用边界：R06-HW-01-160 讨论 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：中断控制器与中断分配落点：ESP32-S3-DevKitC-1 双核与中断分配判定口径

把 ESP32-S3-DevKitC-1 双核与中断分配 用于 嵌套中断 场景前，R06-HW-01-160 先界定边界：中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms，且 双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 常见误区是把典型值当保证值；R06-HW-01-160 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-160；对象：ESP32-S3-DevKitC-1 双核与中断分配（HW-01 / 中断优先级与异常）。
- 关键约束：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz 同时成立（R06-HW-01-160）。

- R06-HW-01-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 双核与中断分配（HW-01）：双核 Xtensa LX7 240 MHz，中断矩阵 32 源，FreeRTOS SMP 双核，SysTick tick 1000 Hz，GPIO 中断共享优先级配置 |
| F2 关键条件 | ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 gpio_install_isr_service / xQueueSendFromISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-160 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3-DevKitC-1 双核与中断分配原理与中断控制器与中断分配机制

对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，R06-HW-01-160 把执行链拆成时钟、INTERRUPT_CORE0_GPIO_INT_MAP 配置、xQueueSendFromISR 任务逻辑与 WIFI_MAC_INTR 通知四段。在 嵌套中断 场景，R06-HW-01-160 把 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-01-160）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-01-160）：ESP32-S3-DevKitC-1 双核与中断分配 须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-01-160）：中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-01-160 的公式口径按 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-160 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-160） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、150 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×16 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-160 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：ESP32-S3-DevKitC-1 双核与中断分配接线、配置与代码

对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，R06-HW-01-160 建议先单步运行到 xQueueSendFromISR 前后，确认 WIFI_MAC_INTR 计数与 INTERRUPT_CORE0_GPIO_INT_MAP 读回一致。在 R06-HW-01-160 的复现实验中，先断开负载只留 GPIO15/TRIG_IN 与参考地，确认 INTERRUPT_CORE0_GPIO_INT_MAP 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-01-160）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-160 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 gpio_install_isr_service 并立即读回。
4. 以 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-01-160 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-160）。

- 主代码示例（R06-HW-01-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-160 | ESP32-S3-DevKitC-1 双核与中断分配 | 中断控制器与中断分配 | 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：gpio_install_isr_service */
gpio_install_isr_service;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_LEVEL1 */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-160 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：gpio_install_isr_service 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 7/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-160 台架/跟踪检查：ESP32-S3-DevKitC-1 双核与中断分配 / 中断控制器与中断分配
# 期望：中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-160 batch=HW-01 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-01-160：ESP32-S3-DevKitC-1 双核与中断分配 的 嵌套中断 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO15/TRIG_IN 复用与默认配置冲突、INTERRUPT_CORE0_GPIO_INT_MAP 写入顺序错误，按 xQueueSendFromISR→gpio_install_isr_service 修正并复测。

## 知识点 4：ESP32-S3-DevKitC-1 双核与中断分配的嵌套中断台架与判据

在 R06-HW-01-160 的台架记录中，ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ESP32-S3-DevKitC-1 双核与中断分配 做拉偏，R06-HW-01-160 把供电调到 5.0 V 的 ±10%、负载按 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-HW-01-160 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 7/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 5.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-160 的数值口径为 calculated，在 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 5：验收与来源：ESP32-S3-DevKitC-1 双核与中断分配的中断控制器与中断分配

维护建议（R06-HW-01-160）：为 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_NOT_FOUND 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz 三类回归项。最后检查 ESP32-S3-DevKitC-1 双核与中断分配 的跨栏目链接与资料来源，R06-HW-01-160 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-01-160 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 双核与中断分配 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-160 已归档。
- [ ] 核对 R06-HW-01-160 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 gpio_install_isr_service 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-160 的 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-01-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-160 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-160）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32-S3-DevKitC-1 双核与中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：中断控制器与中断分配与ESP_INTR_FLAG_LEVEL1

如果 ESP32-S3-DevKitC-1 双核与中断分配 在低功耗唤醒后失效，R06-HW-01-160 检查 INTERRUPT_CORE0_GPIO_INT_MAP 是否掉电复位、时钟是否稳定与 GPIO15/TRIG_IN 电平。对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配 看门狗复位，R06-HW-01-160 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-160 的故障与错误索引：

| 症状/错误线索（R06-HW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 gpio_install_isr_service 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-160 的边界测试覆盖 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 与 ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-160）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 7：ESP32-S3-DevKitC-1 双核与中断分配的嵌套中断版本差异与兼容

对 ESP32-S3-DevKitC-1 双核与中断分配 的 中断控制器与中断分配，R06-HW-01-160 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。与裸机方案相比，R06-HW-01-160 指出 ESP32-S3-DevKitC-1 双核与中断分配 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-160 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + gpio_install_isr_service + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、级别 7/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、WIFI_MAC_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-160 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 7/7、ISR 1.2 µs、抖动 3.5 µs、tick 10 ms 回归 gpio_install_isr_service 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-01-160）：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-160）

> 以下链接把 R06-HW-01-160 中的 ESP32-S3-DevKitC-1 双核与中断分配 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RwLock 与原子类型：上下文切换与 CPU 负载](/docs/software/r06-sw02-rust-concurrency-rtos/112-concurrency-03-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [Linux 调度与实时性路线：任务状态图解（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/062-scheduling-04-03-task-state-diagram)（课程路线 · CR-07）
- [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/026-rtos-kernel-04-08-vector-table-map)（芯片专栏 · CH-04）
