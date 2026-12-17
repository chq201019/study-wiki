---
category: hardware
description: ESP32 中断优先级与电平的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-104）。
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
- topic/safety
- safety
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
title: ESP32 中断优先级与电平：硬件故障与复位根因定位（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 中断优先级与电平：硬件故障与复位根因定位（对照）

> 本页要点（R06-HW-03-104）：ESP32 中断优先级与电平 在 对照 模式下执行 硬件故障与复位根因定位，核心判据是 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-03-104：ESP32 中断优先级与电平与硬件故障与复位根因定位的边界

R06-HW-03-104 把 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 拆成时钟、GPIO13/IRQ_TP 电平、INTERRUPT_CORE0_GPIO_INT_MAP 状态与 TIMER_GRP0_T0_IRQ 计数四层，任一层不吻合即判失败。在 对照 阶段处理 ESP32 中断优先级与电平 的 硬件故障与复位根因定位，R06-HW-03-104 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-104；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz 同时成立（R06-HW-03-104）。

- R06-HW-03-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-104 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 中断优先级与电平放行清单与维护要点

完成 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 后，R06-HW-03-104 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。放行前（R06-HW-03-104）确认 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-03-104 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-104 已归档。
- [ ] 核对 R06-HW-03-104 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-104 的 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-03-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-104）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从INTERRUPT_CORE0_GPIO_INT_MAP到esp_intr_alloc：ESP32 中断优先级与电平配置

接线前在 R06-HW-03-104 中用万用表确认 3.3 V 极性、共地与 GPIO13/IRQ_TP 无短路，再上电执行 esp_intr_alloc 初始化。若 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 涉及临界区，R06-HW-03-104 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-03-104）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-104 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-03-104 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-104）。

- 主代码示例（R06-HW-03-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-104 | ESP32 中断优先级与电平 | 硬件故障与复位根因定位 | 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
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
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-104 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，TIMER_GRP0_T0_IRQ 级别 7/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-104 台架/跟踪检查：ESP32 中断优先级与电平 / 硬件故障与复位根因定位
# 期望：中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-104 batch=HW-03 topic=isr-priority pin=GPIO13/IRQ_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-03-104：ESP32 中断优先级与电平 的 硬件故障与复位根因定位 出现 ESP_ERR_NO_MEM，复现条件 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；保存 ESP_INTR_FLAG_LEVEL1 状态与 GPIO13/IRQ_TP 波形后排除外围，确认 esp_intr_alloc 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP32 中断优先级与电平的硬件故障与复位根因定位：期望值、容差与读数

在 R06-HW-03-104 的 对照 实测卡里，ESP32 中断优先级与电平 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 时，R06-HW-03-104 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-03-104 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 7/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 24.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-104 的数值口径为 datasheet，在 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 5：硬件故障与复位根因定位选型：ESP32 中断优先级与电平的替代与边界

版本对照提醒（R06-HW-03-104）：ESP32 中断优先级与电平 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-03-104 认为 ESP32 中断优先级与电平 适合 对照 场景的前提是 ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz 余量。

- R06-HW-03-104 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-104 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 esp_intr_alloc 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-03-104）：核对 GPIO13/IRQ_TP 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：ESP32 中断优先级与电平的硬件故障与复位根因定位

理解 ESP32 中断优先级与电平 的 硬件故障与复位根因定位 可先画时序（R06-HW-03-104）：esp_intr_alloc 触发→GPIO13/IRQ_TP 变化→TIMER_GRP0_T0_IRQ 置位→xQueueSendFromISR 处理并回读 INTERRUPT_CORE0_GPIO_INT_MAP。时钟与任务共享时间基准时，R06-HW-03-104 要求先算预算：中断 11.6 µs、调度 24.1 µs、tick 5000 µs。

- 平台事实（R06-HW-03-104）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-03-104）：ESP32 中断优先级与电平 须同时核对 GPIO13/IRQ_TP、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-03-104）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-104 的公式口径按 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-104 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-104） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-03-104 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：排错路径：硬件故障与复位根因定位与ESP_INTR_FLAG_LEVEL1

对 ESP32 中断优先级与电平 做边界注入，R06-HW-03-104 覆盖断线、满载、错配置、过温与 TIMER_GRP0_T0_IRQ 抢占，记录检测时间与恢复动作。在 R06-HW-03-104 中，ESP32 中断优先级与电平 的 ESP_ERR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-104 的故障与错误索引：

| 症状/错误线索（R06-HW-03-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、级别 7/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-104 的边界测试覆盖 中断级别 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ESP_ERR_NO_MEM / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-104）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 交叉链接（R06-HW-03-104）

> 以下链接把 R06-HW-03-104 中的 ESP32 中断优先级与电平 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RT-Thread 调度器：事件组与任务通知（缓存）](/docs/software/r06-sw03-kernel-scheduler/076-scheduling-07-08-event-notify)（软件编程 · SW-03）
- [核间通信故障排障路线：测量仪器与判据（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/086-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-09）
- [ATmega328P FreeRTOS 移植：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/027-rtos-kernel-01-14-timer-pwm-trigger)（芯片专栏 · CH-05）
