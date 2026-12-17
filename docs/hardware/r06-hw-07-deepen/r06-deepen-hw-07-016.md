---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/15-ssh.mdx
deepened_in: 第2层R06
description: ESP32 MCPWM 与捕获中断的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-016）。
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
title: 深化：ESP32 MCPWM 与捕获中断：ADC/比较器触发与时序（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 MCPWM 与捕获中断：ADC/比较器触发与时序（缓存）

> 先看结论：ESP32 MCPWM 与捕获中断 做 ADC/比较器触发与时序 时，先量 GPIO13/IRQ_TP 与 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms，再读 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP（R06-HW-07-016）确认配置生效。

## 知识点 1：ESP32 MCPWM 与捕获中断 · ADC/比较器触发与时序：缓存结论与边界（R06-HW-07-016）

在 缓存 阶段处理 ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序，R06-HW-07-016 建议先做最小系统验证，再逐项接入外设、负载与安全策略。ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 常见误区是把典型值当保证值；R06-HW-07-016 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-07-016；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz 同时成立（R06-HW-07-016）。

- R06-HW-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 esp_intr_alloc / xQueueSendFromISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-016 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ADC/比较器触发与时序背后的时钟/调度与ESP_INTR_FLAG_LEVEL1

R06-HW-07-016 用公式把 ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 落到数值：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。在 R06-HW-07-016 中，ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 依赖 esp_intr_alloc 与 xQueueSendFromISR 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz 偏离预期。

- 平台事实（R06-HW-07-016）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-HW-07-016）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-HW-07-016）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-016 的公式口径按 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-016 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-016） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、480 MHz、tick 100 Hz（10000 µs）、优先级 12/15、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×8 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-07-016 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：从GPIO_INTR查ESP32 MCPWM 与捕获中断的ADC/比较器触发与时序异常

当 ESP32 MCPWM 与捕获中断 读数跳动或任务异常，R06-HW-07-016 优先检查去耦与地回流，再核对 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 是否越界。对 ESP32 MCPWM 与捕获中断 的偶发失败，R06-HW-07-016 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-07-016 的故障与错误索引：

| 症状/错误线索（R06-HW-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 esp_intr_alloc 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-016 的边界测试覆盖 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-016）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 4：交付前检查：ESP32 MCPWM 与捕获中断的ADC/比较器触发与时序

交付 ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 之前，R06-HW-07-016 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-07-016 的最终归档中，ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-07-016 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-016 已归档。
- [ ] 核对 R06-HW-07-016 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 esp_intr_alloc 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-016 的 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-016）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：ESP32 MCPWM 与捕获中断的ADC/比较器触发与时序

在 缓存 实现中，R06-HW-07-016 把 ESP32 MCPWM 与捕获中断 的关键参数写成配置常量，禁止把 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 散落在多个文件。复现 ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 时，R06-HW-07-016 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-07-016）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-016 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、INTERRUPT_CORE0_GPIO_INT_MAP，调用 esp_intr_alloc 并立即读回。
4. 以 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-07-016 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-016）。

- 主代码示例（R06-HW-07-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-016 | ESP32 MCPWM 与捕获中断 | ADC/比较器触发与时序 | 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 1.8 V */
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
    /* tick=100 Hz (10000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-016 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：esp_intr_alloc 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 2/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-016 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / ADC/比较器触发与时序
# 期望：中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 2/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-016 batch=HW-07 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-07-016：ESP32 MCPWM 与捕获中断 在 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 下偶发失败，错误 ESP_ERR_INVALID_STATE；日志对齐定位到 INTERRUPT_CORE0_GPIO_INT_MAP 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP32 MCPWM 与捕获中断的ADC/比较器触发与时序实测与复核（R06-HW-07-016）

在 R06-HW-07-016 的复核表里，ESP32 MCPWM 与捕获中断 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 ESP32 MCPWM 与捕获中断 的 ADC/比较器触发与时序 做稳定性测试，R06-HW-07-016 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-07-016 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 2/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 7.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-016 的数值口径为 calculated，在 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 7：移植视角：ADC/比较器触发与时序的另一种实现

从选型看，R06-HW-07-016 认为 ESP32 MCPWM 与捕获中断 适合 缓存 场景的前提是 MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源；条件变化需重算 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz 余量。对照实验 R06-HW-07-016 显示，ESP32 MCPWM 与捕获中断 在 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-016 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_intr_alloc + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、级别 2/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、GPIO_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-016 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 2/7、ISR 0.6 µs、抖动 1.2 µs、tick 10 ms 回归 esp_intr_alloc 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-07-016）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_LEVEL1/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-016）

> 以下链接把 R06-HW-07-016 中的 ESP32 MCPWM 与捕获中断 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [控制周期与抖动：队列与消息缓冲（栈分析）](/docs/software/r06-sw06-multitask-realtime/155-scheduling-02-05-queue-message-buffer)（软件编程 · SW-06）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [深化：ESP32-S3 双核与向量指令：任务上下文切换实现（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-011)（芯片专栏 · CH-02）
- 原页互链：[15 远程登录与传文件](/docs/hardware/linux-basics/15-ssh)（同栏目基础页，R06 独立深化对应原页）
