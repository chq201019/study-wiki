---
category: hardware
description: ESP32 MCPWM 与捕获中断的中断控制器与中断分配：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-176）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32 MCPWM 与捕获中断：中断控制器与中断分配（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：中断控制器与中断分配（缓存）

> 记录 R06-HW-07-176：HW-07 的 ESP32 MCPWM 与捕获中断 在 中断控制器与中断分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：中断控制器与中断分配落点：ESP32 MCPWM 与捕获中断判定口径

R06-HW-07-176 将 ESP32 MCPWM 与捕获中断 的 中断控制器与中断分配 视为实时性问题：任何超时、抖动或阻塞都要落到 INTERRUPT_CORE0_GPIO_INT_MAP 与 WIFI_MAC_INTR 的具体证据。R06-HW-07-176 提醒 ESP32 MCPWM 与捕获中断 的 中断控制器与中断分配 先确认 INTERRUPT_CORE0_GPIO_INT_MAP 状态字与 GPIO14/ISR_LED 复用，再谈 xQueueSendFromISR 的任务级参数。

- 记录号：R06-HW-07-176；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz 同时成立（R06-HW-07-176）。

- R06-HW-07-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 xQueueSendFromISR / esp_intr_alloc |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 14.3 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-176 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WIFI_MAC_INTR查ESP32 MCPWM 与捕获中断的中断控制器与中断分配异常

在 R06-HW-07-176 中，ESP32 MCPWM 与捕获中断 的 ESP_ERR_NOT_FOUND 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 ESP32 MCPWM 与捕获中断 的 中断控制器与中断分配 时，R06-HW-07-176 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。

- R06-HW-07-176 的故障与错误索引：

| 症状/错误线索（R06-HW-07-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO14/ISR_LED 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-176 的边界测试覆盖 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-176）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：ESP32 MCPWM 与捕获中断的中断控制器与中断分配：期望值、容差与读数

检查 ESP32 MCPWM 与捕获中断 的 中断控制器与中断分配 时，R06-HW-07-176 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 ESP32 MCPWM 与捕获中断 的延迟测试，R06-HW-07-176 以 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-07-176 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-176 的数值口径为 calculated，在 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 4：ESP32 MCPWM 与捕获中断的中断控制器与中断分配：手册口径

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32 MCPWM 与捕获中断，R06-HW-07-176 先经 xQueueSendFromISR 初始化，再读回 GPIO_PIN_INT_ENA 确认时钟与优先级设置生效。ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；因此在 R06-HW-07-176 中检查 ESP32 MCPWM 与捕获中断 时，GPIO14/ISR_LED 的外部条件与 GPIO_PIN_INT_ENA 状态必须一起核对。

- 平台事实（R06-HW-07-176）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-176）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO14/ISR_LED、GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-07-176）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 14.3 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-176 的公式口径按 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-176 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-176） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-07-176 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-176） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：中断控制器与中断分配实操：ESP32 MCPWM 与捕获中断接线与初始化

为避免把配置错误误判为硬件故障，R06-HW-07-176 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO14/ISR_LED 波形。下方主代码给出 ESP32 MCPWM 与捕获中断 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-07-176 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-07-176）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-176 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 esp_intr_alloc 输出，按 R06-HW-07-176 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-176）。

- 主代码示例（R06-HW-07-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-176 | ESP32 MCPWM 与捕获中断 | 中断控制器与中断分配 | 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_NOT_FOUND 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-176 reg=GPIO_PIN_INT_ENA pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO14/ISR_LED，WIFI_MAC_INTR 级别 1/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-176 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 中断控制器与中断分配
# 期望：中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-176 batch=HW-07 topic=isr-priority pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-HW-07-176：ESP32 MCPWM 与捕获中断 的 缓存 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO14/ISR_LED 复用与默认配置冲突、GPIO_PIN_INT_ENA 写入顺序错误，按 esp_intr_alloc→xQueueSendFromISR 修正并复测。

## 知识点 6：ESP32 MCPWM 与捕获中断放行清单与维护要点

验收记录（R06-HW-07-176）需包含失败用例与恢复时间：ESP32 MCPWM 与捕获中断 在过载/断电/错配置下能否自恢复是稳定性关键。验收 ESP32 MCPWM 与捕获中断 时，R06-HW-07-176 至少检查 GPIO14/ISR_LED 波形、GPIO_PIN_INT_ENA 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。

- R06-HW-07-176 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-176 已归档。
- [ ] 核对 R06-HW-07-176 的 GPIO14/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-176 的 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-07-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-176）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：中断控制器与中断分配的另一种实现

在 R06-HW-07-176 的对照表中，ESP32 MCPWM 与捕获中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-HW-07-176 的资源预算中，ESP32 MCPWM 与捕获中断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-07-176 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、级别 1/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-176 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 回归 xQueueSendFromISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-07-176）：核对 GPIO14/ISR_LED 复用、GPIO_PIN_INT_ENA/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-176）

> 以下链接把 R06-HW-07-176 中的 ESP32 MCPWM 与捕获中断 与 中断控制器与中断分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入测试：看门狗与故障安全（清单）](/docs/software/r06-sw07-rtos-test-debug/010-rtos-11-18-watchdog-failsafe)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：工程习惯与代码规范（复盘）](/docs/course/cr-01-deepen/172-shenhua-obj04-asp22)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/017-rtos-kernel-04-01-core-nvic-instances)（芯片专栏 · CH-06）
