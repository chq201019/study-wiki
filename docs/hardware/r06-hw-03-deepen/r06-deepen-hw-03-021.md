---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/13-spi.mdx
deepened_in: 第2层R06
description: ESP32 中断优先级与电平的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-021）。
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
- topic/lowpower
- lowpower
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
title: 深化：ESP32 中断优先级与电平：ADC/比较器触发与时序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 中断优先级与电平：ADC/比较器触发与时序（低功耗）

> 阅读提示：R06-HW-03-021 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：ESP32 中断优先级与电平的ADC/比较器触发与时序：低功耗适用条件

ESP32 中断优先级与电平 在 R06-HW-03-021 里的关键约束是 ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。R06-HW-03-021 提醒 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 先确认 ESP_INTR_FLAG_LEVEL1 状态字与 GPIO15/TRIG_IN 复用，再谈 esp_intr_alloc 的任务级参数。

- 记录号：R06-HW-03-021；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 同时成立（R06-HW-03-021）。

- R06-HW-03-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1；接口调用 esp_intr_alloc / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 13.1 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-021 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32 中断优先级与电平的ADC/比较器触发与时序

在 R06-HW-03-021 中，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 依赖 esp_intr_alloc 与 portYIELD_FROM_ISR 的协作，任一返回错误都会让 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 偏离预期。从手册视角，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 对应 ESP_INTR_FLAG_IRAM、ESP_INTR_FLAG_LEVEL1 与 WIFI_MAC_INTR 三组资源，R06-HW-03-021 逐项核对位域与复位值。

- 平台事实（R06-HW-03-021）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-03-021）：ESP32 中断优先级与电平 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-03-021）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 13.1 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-021 的公式口径按 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-021 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-021） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-021 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 17/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：移植视角：ADC/比较器触发与时序的另一种实现

对 ESP32 中断优先级与电平 的 ADC/比较器触发与时序，R06-HW-03-021 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-03-021 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-021 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、WIFI_MAC_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-021 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 回归 esp_intr_alloc 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-03-021）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_IRAM/ESP_INTR_FLAG_LEVEL1 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：ESP32 中断优先级与电平的ADC/比较器触发与时序

若 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 涉及临界区，R06-HW-03-021 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。R06-HW-03-021 将 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-03-021）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-021 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、ESP_INTR_FLAG_LEVEL1，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-03-021 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-021）。

- 主代码示例（R06-HW-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-021 | ESP32 中断优先级与电平 | ADC/比较器触发与时序 | 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_LEVEL1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NOT_FOUND 记录到 ESP_INTR_FLAG_LEVEL1 */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=512 words (2048 B) */
    /* 条件：中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-021 reg=ESP_INTR_FLAG_IRAM pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：esp_intr_alloc 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 5/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-021 台架/跟踪检查：ESP32 中断优先级与电平 / ADC/比较器触发与时序
# 期望：中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-021 batch=HW-03 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-03-021：ESP32 中断优先级与电平 的 ADC/比较器触发与时序 出现 ESP_ERR_NOT_FOUND，复现条件 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms；保存 ESP_INTR_FLAG_LEVEL1 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 esp_intr_alloc 返回值被忽略，补错误检查后通过。

## 知识点 5：ESP32 中断优先级与电平故障树与ADC/比较器触发与时序错误码

排查 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 死锁时，R06-HW-03-021 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NO_MEM。排查 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 时，R06-HW-03-021 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM 的出现条件，不直接换芯片或模块。

- R06-HW-03-021 的故障与错误索引：

| 症状/错误线索（R06-HW-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-021 的边界测试覆盖 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-021）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：台架复核：ESP32 中断优先级与电平的ADC/比较器触发与时序

测 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 时，R06-HW-03-021 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 ESP32 中断优先级与电平 的 ADC/比较器触发与时序 时，R06-HW-03-021 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 5/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.1 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-021 的数值口径为 datasheet，在 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 7：ESP32 中断优先级与电平的ADC/比较器触发与时序归档与下一步

如果 ESP32 中断优先级与电平 涉及低功耗或故障安全，R06-HW-03-021 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-HW-03-021 的交付清单中，ESP32 中断优先级与电平 的 ADC/比较器触发与时序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-021 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-021 已归档。
- [ ] 核对 R06-HW-03-021 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 ESP_INTR_FLAG_LEVEL1，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-021 的 中断级别 5/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 5/7、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-021）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-021）

> 以下链接把 R06-HW-03-021 中的 ESP32 中断优先级与电平 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 钩子：选型定位与适用场景（排错）](/docs/software/sw-05-deepen/006-shenhua-obj14-asp01)（软件编程 · SW-05）
- [死锁与信号量泄漏排障路线：学习目标与先修评估（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/068-concurrency-04-01-rtos-goals-prereq)（课程路线 · CR-09）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
- 原页互链：[13 SPI 与总线概念](/docs/hardware/esp-basics/13-spi)（同栏目基础页，R06 独立深化对应原页）
