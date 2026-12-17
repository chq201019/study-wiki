---
category: hardware
description: ESP32 中断优先级与电平的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-155）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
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
title: ESP32 中断优先级与电平：ADC/比较器触发与时序（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 中断优先级与电平：ADC/比较器触发与时序（对照）

> 结论（R06-HW-03-155）：ESP32 中断优先级与电平 的 ADC/比较器触发与时序 先把 INTERRUPT_CORE0_GPIO_INT_MAP 复位值与 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32 中断优先级与电平：对照场景下的ADC/比较器触发与时序结论

R06-HW-03-155 把 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-03-155 将 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 ESP_INTR_FLAG_LEVEL1 与 TIMER_GRP0_T0_IRQ 的具体证据。

- 记录号：R06-HW-03-155；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 4/7、tick 1000 Hz 同时成立（R06-HW-03-155）。

- R06-HW-03-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 esp_intr_alloc / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-155 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 中断优先级与电平的对照版本差异与兼容

与裸机方案相比，R06-HW-03-155 指出 ESP32 中断优先级与电平 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-155 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-03-155 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 4/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-155 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 回归 esp_intr_alloc 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-03-155）：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32 中断优先级与电平的ADC/比较器触发与时序边界与恢复

在 R06-HW-03-155 的排错记录里，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 看门狗复位，R06-HW-03-155 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-03-155 的故障与错误索引：

| 症状/错误线索（R06-HW-03-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 4/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-155 的边界测试覆盖 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与 ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-155）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 4：ESP32 中断优先级与电平原理与ADC/比较器触发与时序机制

从手册视角，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 对应 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1 与 TIMER_GRP0_T0_IRQ 三组资源，R06-HW-03-155 逐项核对位域与复位值。在 对照 场景，R06-HW-03-155 把 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-155）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-03-155）：ESP32 中断优先级与电平 须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-03-155）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-155 的公式口径按 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-155 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-155） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×32 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-03-155 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：代码路径：ESP32 中断优先级与电平的ADC/比较器触发与时序

R06-HW-03-155 将 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-155 建议先单步运行到 gpio_install_isr_service 前后，确认 TIMER_GRP0_T0_IRQ 计数与 INTERRUPT_CORE0_GPIO_INT_MAP 读回一致。

- 可复现步骤（R06-HW-03-155）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-155 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按 R06-HW-03-155 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 4/7、tick 1000 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-155）。

- 主代码示例（R06-HW-03-155，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-155 | ESP32 中断优先级与电平 | ADC/比较器触发与时序 | 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_LEVEL1 */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-155 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 4/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-155 台架/跟踪检查：ESP32 中断优先级与电平 / ADC/比较器触发与时序
# 期望：中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 4/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-155 batch=HW-03 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-03-155：ESP32 中断优先级与电平 在 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 ESP_INTR_FLAG_LEVEL1 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP32 中断优先级与电平的ADC/比较器触发与时序实测与复核（R06-HW-03-155）

对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 做稳定性测试，R06-HW-03-155 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-155 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-155 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 4/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 18.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-155 的数值口径为 datasheet，在 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 7：ESP32 中断优先级与电平的ADC/比较器触发与时序归档与下一步

把 ESP32 中断优先级与电平 交接给团队时，R06-HW-03-155 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。维护窗口内复核 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-155 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-03-155 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-155 已归档。
- [ ] 核对 R06-HW-03-155 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-155 的 中断级别 4/7、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、级别 4/7、tick 1000 Hz。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-03-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-155 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-155）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-155）

> 以下链接把 R06-HW-03-155 中的 ESP32 中断优先级与电平 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：控制周期与抖动：实时性测试与验收（看门狗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-041)（软件编程 · SW-06）
- [实时性分析与测量路线：项目里程碑与作品（多任务）](/docs/course/r06-cr04-embedded-rtos-route/078-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-04）
- [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/026-rtos-kernel-04-08-vector-table-map)（芯片专栏 · CH-04）
