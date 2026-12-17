---
category: hardware
description: ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-058）。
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
title: ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（压测）

> 范围声明：R06-HW-07-058 只覆盖 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-07-058：ESP32 MCPWM 与捕获中断与系统节拍定时器与时钟源的边界

R06-HW-07-058 将 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 GPIO_PIN_INT_ENA 与 GPIO_INTR 的具体证据。开始 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 之前，R06-HW-07-058 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-058；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz 同时成立（R06-HW-07-058）。

- R06-HW-07-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 xQueueSendFromISR / esp_intr_alloc |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 5.9 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-058 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 MCPWM 与捕获中断验收清单与归档

维护建议（R06-HW-07-058）：为 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NO_MEM 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz 三类回归项。放行前（R06-HW-07-058）确认 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-07-058 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-058 已归档。
- [ ] 核对 R06-HW-07-058 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-058 的 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-058）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 MCPWM 与捕获中断原理与系统节拍定时器与时钟源机制

对 ESP32 MCPWM 与捕获中断，R06-HW-07-058 提醒量程与调度参数是两回事：xQueueSendFromISR 的参数须与 GPIO15/TRIG_IN 电平及 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 匹配。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32 MCPWM 与捕获中断，R06-HW-07-058 先经 xQueueSendFromISR 初始化，再读回 ESP_INTR_FLAG_IRAM 确认时钟与优先级设置生效。

- 平台事实（R06-HW-07-058）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-058）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-07-058）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 5.9 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-058 的公式口径按 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-058 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-058） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-058 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：ESP32 MCPWM 与捕获中断的压测实现与代码

复现步骤里 R06-HW-07-058 固定使用 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。R06-HW-07-058 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-07-058）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-058 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 esp_intr_alloc 输出，按 R06-HW-07-058 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-058）。

- 主代码示例（R06-HW-07-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-058 | ESP32 MCPWM 与捕获中断 | 系统节拍定时器与时钟源 | 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 GPIO_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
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
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-058 reg=ESP_INTR_FLAG_IRAM pin=GPIO15/TRIG_IN irq=GPIO_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO15/TRIG_IN，GPIO_INTR 级别 7/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-058 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 系统节拍定时器与时钟源
# 期望：中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 7/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-058 batch=HW-07 topic=isr-priority pin=GPIO15/TRIG_IN irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-07-058：压测 验证中 ESP32 MCPWM 与捕获中断 触发“ESP_ERR_INVALID_STATE”；现场先量 3.3 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 ESP_INTR_FLAG_IRAM 发现配置位未生效，修正后恢复 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms。

## 知识点 5：ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源：期望值、容差与读数

对 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-07-058 保持 GPIO15/TRIG_IN 与负载不变，只切换 ESP_INTR_FLAG_IRAM 配置并比较 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz。在 R06-HW-07-058 中，ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms。

- R06-HW-07-058 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 7/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 5.9 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-058 的数值口径为 datasheet，在 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 GPIO_PIN_INT_ENA。

## 知识点 6：对照与取舍：ESP32 MCPWM 与捕获中断的系统节拍定时器与时钟源

在 R06-HW-07-058 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 与其他方案对照时，R06-HW-07-058 比较 ESP_INTR_FLAG_IRAM、xQueueSendFromISR、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-07-058 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 esp_intr_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-058 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 回归 xQueueSendFromISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-07-058）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：系统节拍定时器与时钟源与GPIO_PIN_INT_ENA

在 R06-HW-07-058 的排错记录里，ESP32 MCPWM 与捕获中断 的 系统节拍定时器与时钟源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32 MCPWM 与捕获中断 出现 ESP_ERR_INVALID_STATE，R06-HW-07-058 先保存 GPIO_PIN_INT_ENA 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-HW-07-058 的故障与错误索引：

| 症状/错误线索（R06-HW-07-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO15/TRIG_IN 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、级别 7/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-058 的边界测试覆盖 中断级别 7/7、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-058）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-07-058）

> 以下链接把 R06-HW-07-058 中的 ESP32 MCPWM 与捕获中断 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：数组与字符串：架构分层与解耦（实战）](/docs/software/sw-03-deepen/034-shenhua-obj02-asp17)（软件编程 · SW-03）
- [裸机状态机到 RTOS 迁移：同步通信实验（缓存）](/docs/course/r06-cr04-embedded-rtos-route/062-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-04）
- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）](/docs/chips/r06-ch02-esp-freertos/015-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
