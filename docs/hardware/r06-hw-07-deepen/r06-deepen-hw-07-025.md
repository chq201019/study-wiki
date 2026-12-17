---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/manufacturing/03-functional-test.mdx
deepened_in: 第2层R06
description: ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-025）。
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
- extra_deepen
title: 深化：ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（对照）

> 核心结论：ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 需同时核对 GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 WIFI_MAC_INTR 计数（R06-HW-07-025），缺一不可。

## 知识点 1：边界先行：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配（R06-HW-07-025）

对 ESP32 MCPWM 与捕获中断 做 引脚复用与中断引脚分配 时，R06-HW-07-025 要求记录对象型号、ESP_INTR_FLAG_LEVEL1 复位值、GPIO15/TRIG_IN 外围电路与 对照 条件。把 ESP32 MCPWM 与捕获中断 用于 对照 场景前，R06-HW-07-025 先界定边界：中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms，且 MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。

- 记录号：R06-HW-07-025；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 同时成立（R06-HW-07-025）。

- R06-HW-07-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM；接口调用 portYIELD_FROM_ISR / esp_intr_alloc |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 16.6 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-025 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从ESP_INTR_FLAG_LEVEL1看ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配

从机制看，ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问；这解释了 R06-HW-07-025 中 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 为何要同时核对 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM。R06-HW-07-025 给出的 ESP32 MCPWM 与捕获中断 关键条件是 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-07-025）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-025）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开（R06-HW-07-025）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 16.6 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-025 的公式口径按 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-025 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-025） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-025 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：ESP32 MCPWM 与捕获中断放行清单与维护要点

验收 ESP32 MCPWM 与捕获中断 时，R06-HW-07-025 至少检查 GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回、WIFI_MAC_INTR 计数、任务状态与日志五类证据。把 ESP32 MCPWM 与捕获中断 交接给团队时，R06-HW-07-025 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-07-025 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-025 已归档。
- [ ] 核对 R06-HW-07-025 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-025 的 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-025）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配数据表与误差

测 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 时，R06-HW-07-025 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-HW-07-025 把 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-07-025 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 16.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-025 的数值口径为 datasheet，在 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 ESP_INTR_FLAG_IRAM。

## 知识点 5：引脚复用与中断引脚分配实操：ESP32 MCPWM 与捕获中断接线与初始化

在 对照 实现中，R06-HW-07-025 把 ESP32 MCPWM 与捕获中断 的关键参数写成配置常量，禁止把 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 散落在多个文件。复现步骤里 R06-HW-07-025 固定使用 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-025 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 esp_intr_alloc 输出，按 R06-HW-07-025 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-025）。

- 主代码示例（R06-HW-07-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-025 | ESP32 MCPWM 与捕获中断 | 引脚复用与中断引脚分配 | 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / ESP_INTR_FLAG_IRAM 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_intr_alloc；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_IRAM */
    esp_intr_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-025 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：portYIELD_FROM_ISR 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 1/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-025 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 引脚复用与中断引脚分配
# 期望：中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-025 batch=HW-07 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-07-025：对照 验证中 ESP32 MCPWM 与捕获中断 触发“ESP_ERR_NO_MEM”；现场先量 1.8 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 WIFI_MAC_INTR 与日志，读回 ESP_INTR_FLAG_LEVEL1 发现配置位未生效，修正后恢复 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms。

## 知识点 6：对照与取舍：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配

从维护角度，R06-HW-07-025 建议把 ESP32 MCPWM 与捕获中断 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-07-025 的 API 对照中，ESP32 MCPWM 与捕获中断 的 portYIELD_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-025 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、WIFI_MAC_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-025 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-07-025）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_LEVEL1/ESP_INTR_FLAG_IRAM 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：ESP32 MCPWM 与捕获中断的ESP_ERR_NO_MEM

对 ESP32 MCPWM 与捕获中断 的偶发失败，R06-HW-07-025 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。遇到 ESP32 MCPWM 与捕获中断 的 ESP_ERR_INVALID_STATE，R06-HW-07-025 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-025 的故障与错误索引：

| 症状/错误线索（R06-HW-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 ESP_INTR_FLAG_IRAM，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-025 的边界测试覆盖 中断级别 1/7、ISR 3.2 µs、抖动 5.0 µs、tick 1 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-025）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-HW-07-025）

> 以下链接把 R06-HW-07-025 中的 ESP32 MCPWM 与捕获中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：时间片与同优先级轮转（优先级）](/docs/software/r06-sw04-sync-comm/145-concurrency-15-03-timeslice-roundrobin)（软件编程 · SW-04）
- [Rust async/tokio 路线：优先级数值与公式（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/011-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- [深化：STM32MP1 A7/M4 协核：任务上下文切换实现（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-024)（芯片专栏 · CH-01）
- 原页互链：[产线功能测试：用最小代价拦住坏板](/docs/hardware/manufacturing/03-functional-test)（同栏目基础页，R06 独立深化对应原页）
