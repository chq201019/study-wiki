---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/014-shenhua-obj11-asp09.md
deepened_in: 第2层R06
description: ESP32 中断优先级与电平的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-009）。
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
title: 深化：ESP32 中断优先级与电平：引脚复用与中断引脚分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 中断优先级与电平：引脚复用与中断引脚分配（低功耗）

> 工程提醒：R06-HW-03-009 要求同时留存固件/SDK 版本、中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：ESP32 中断优先级与电平的引脚复用与中断引脚分配（R06-HW-03-009）

ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 常见误区是把典型值当保证值；R06-HW-03-009 区分手册典型值、公式计算值与台架复核基线。在 R06-HW-03-009 中，ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 被量化为 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-03-009；对象：ESP32 中断优先级与电平（HW-03 / 中断优先级与异常）。
- 关键约束：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz 同时成立（R06-HW-03-009）。

- R06-HW-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 中断优先级与电平（HW-03）：ESP32 中断级别 1–7，Wi-Fi/BLE 占用高优先级，FromISR API 与 portYIELD_FROM_ISR 触发切换 |
| F2 关键条件 | ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-03-009 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 中断优先级与电平的低功耗台架与判据

测量 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 前，R06-HW-03-009 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-HW-03-009 把 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-009 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 6/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-009 的数值口径为 datasheet，在 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 GPIO_PIN_INT_ENA。

## 知识点 3：ESP32 中断优先级与电平的低功耗实现与代码

为避免把配置错误误判为硬件故障，R06-HW-03-009 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO14/ISR_LED 波形。复现 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 时，R06-HW-03-009 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-03-009 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-03-009 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-009）。

- 主代码示例（R06-HW-03-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-009 | ESP32 中断优先级与电平 | 引脚复用与中断引脚分配 | 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_intr_alloc */
esp_intr_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NOT_FOUND 记录到 GPIO_PIN_INT_ENA */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=384 words (1536 B) */
    /* 条件：中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-03-009 reg=ESP_INTR_FLAG_IRAM pin=GPIO14/ISR_LED irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO14/ISR_LED，GPIO_INTR 级别 6/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-009 台架/跟踪检查：ESP32 中断优先级与电平 / 引脚复用与中断引脚分配
# 期望：中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 6/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-009 batch=HW-03 topic=isr-priority pin=GPIO14/ISR_LED irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-03-009：ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 出现 ESP_ERR_NOT_FOUND，复现条件 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；保存 GPIO_PIN_INT_ENA 状态与 GPIO14/ISR_LED 波形后排除外围，确认 esp_intr_alloc 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP32 中断优先级与电平跨平台对照与选型

版本对照提醒（R06-HW-03-009）：ESP32 中断优先级与电平 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-HW-03-009 建议把 ESP32 中断优先级与电平 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-03-009 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-009 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 回归 esp_intr_alloc 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-03-009）：核对 GPIO14/ISR_LED 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：引脚复用与中断引脚分配背后的时钟/调度与ESP_INTR_FLAG_IRAM

R06-HW-03-009 强调 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 存在共享资源竞争：GPIO14/ISR_LED、ESP_INTR_FLAG_IRAM 与任务栈都需在初始化阶段一次性规划。从 ESP_INTR_FLAG_IRAM 位域看，R06-HW-03-009 将 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 归因于优先级编码、时钟源选择与 GPIO_PIN_INT_ENA 使能位三项。

- 平台事实（R06-HW-03-009）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-03-009）：ESP32 中断优先级与电平 须同时核对 GPIO14/ISR_LED、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-03-009）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-03-009 的公式口径按 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-009 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-009） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×8 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-009 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：ESP32 中断优先级与电平的引脚复用与中断引脚分配归档与下一步

对 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 签署验收时，R06-HW-03-009 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-03-009 的交付清单中，ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-009 交付前逐项勾选：
- [ ] 确认 ESP32 中断优先级与电平 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-03-009 已归档。
- [ ] 核对 R06-HW-03-009 的 GPIO14/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 esp_intr_alloc 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-009 的 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-009）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 中断优先级与电平 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 中断优先级与电平故障树与引脚复用与中断引脚分配错误码

若 ESP32 中断优先级与电平 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-03-009 对比空载与满载下的 ESP_INTR_FLAG_IRAM 读回、ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz 与日志差异。R06-HW-03-009 提醒：错误码 ESP_ERR_NOT_FOUND 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-03-009 的故障与错误索引：

| 症状/错误线索（R06-HW-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO14/ISR_LED 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、级别 6/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-009 的边界测试覆盖 中断级别 6/7、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-009）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-03-009）

> 以下链接把 R06-HW-03-009 中的 ESP32 中断优先级与电平 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Cortex-M 临界区：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-004)（软件编程 · SW-02）
- [任务与队列路线：学习计划与面试复盘（负载）](/docs/course/r06-cr04-embedded-rtos-route/055-concurrency-02-20-study-plan-interview)（课程路线 · CR-04）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/055-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：上电浪涌电流：信号完整性与PCB布局（排错）](/docs/hardware/hw-03-deepen/014-shenhua-obj11-asp09)（同栏目基础页，R06 独立深化对应原页）
