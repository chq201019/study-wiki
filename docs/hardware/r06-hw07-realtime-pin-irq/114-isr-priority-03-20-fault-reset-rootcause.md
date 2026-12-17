---
category: hardware
description: ESP32 MCPWM 与捕获中断的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-157）。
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
title: ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（压测）

> 核心结论：ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 需同时核对 GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 WIFI_MAC_INTR 计数（R06-HW-07-157），缺一不可。

## 知识点 1：ESP32 MCPWM 与捕获中断：压测场景下的硬件故障与复位根因定位结论

ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-07-157 区分手册典型值、公式计算值与台架复核基线。R06-HW-07-157 提醒 ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 先确认 ESP_INTR_FLAG_LEVEL1 状态字与 GPIO14/ISR_LED 复用，再谈 portYIELD_FROM_ISR 的任务级参数。

- 记录号：R06-HW-07-157；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz 同时成立（R06-HW-07-157）。

- R06-HW-07-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1；接口调用 portYIELD_FROM_ISR / xQueueSendFromISR |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 15.2 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-157 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件故障与复位根因定位最终检查：ESP32 MCPWM 与捕获中断

放行前（R06-HW-07-157）确认 ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。如果 ESP32 MCPWM 与捕获中断 涉及低功耗或故障安全，R06-HW-07-157 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-157 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-157 已归档。
- [ ] 核对 R06-HW-07-157 的 GPIO14/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-157 的 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-157）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：ESP32 MCPWM 与捕获中断的硬件故障与复位根因定位

对 ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位，R06-HW-07-157 把执行链拆成时钟、INTERRUPT_CORE0_GPIO_INT_MAP 配置、xQueueSendFromISR 任务逻辑与 WIFI_MAC_INTR 通知四段。对 ESP32 MCPWM 与捕获中断，R06-HW-07-157 提醒量程与调度参数是两回事：portYIELD_FROM_ISR 的参数须与 GPIO14/ISR_LED 电平及 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 匹配。

- 平台事实（R06-HW-07-157）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-157）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO14/ISR_LED、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-HW-07-157）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 15.2 µs；tick 5000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-157 的公式口径按 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-157 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-157） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-07-157 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：硬件故障与复位根因定位选型：ESP32 MCPWM 与捕获中断的替代与边界

在 R06-HW-07-157 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 MCPWM 与捕获中断 时，R06-HW-07-157 先对齐时钟/优先级与接口电平，再迁移 portYIELD_FROM_ISR 调用。

- R06-HW-07-157 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、WIFI_MAC_INTR 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-157 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-HW-07-157）：核对 GPIO14/ISR_LED 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_LEVEL1 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：ESP32 MCPWM 与捕获中断的硬件故障与复位根因定位

在 R06-HW-07-157 的 压测 版本里，参数按 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 ESP32 MCPWM 与捕获中断 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-HW-07-157 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-07-157）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-157 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_LEVEL1，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 xQueueSendFromISR 输出，按 R06-HW-07-157 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-157）。

- 主代码示例（R06-HW-07-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-157 | ESP32 MCPWM 与捕获中断 | 硬件故障与复位根因定位 | 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_LEVEL1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSendFromISR；错误 ESP_ERR_NOT_FOUND 记录到 ESP_INTR_FLAG_LEVEL1 */
    xQueueSendFromISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-157 reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR */
/* 中断：portYIELD_FROM_ISR 配置 GPIO14/ISR_LED，WIFI_MAC_INTR 级别 1/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-157 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 硬件故障与复位根因定位
# 期望：中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-157 batch=HW-07 topic=isr-priority pin=GPIO14/ISR_LED irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-07-157：压测 验证中 ESP32 MCPWM 与捕获中断 触发“ESP_ERR_NOT_FOUND”；现场先量 3.3 V 与 GPIO14/ISR_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 WIFI_MAC_INTR 与日志，读回 INTERRUPT_CORE0_GPIO_INT_MAP 发现配置位未生效，修正后恢复 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms。

## 知识点 6：异常定位：ESP32 MCPWM 与捕获中断的ESP_ERR_NOT_FOUND

在 R06-HW-07-157 的排错记录里，ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-07-157 对比空载与满载下的 INTERRUPT_CORE0_GPIO_INT_MAP 读回、ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz 与日志差异。

- R06-HW-07-157 的故障与错误索引：

| 症状/错误线索（R06-HW-07-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_LEVEL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO14/ISR_LED 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-157 的边界测试覆盖 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-157）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 7：ESP32 MCPWM 与捕获中断的硬件故障与复位根因定位实测与复核（R06-HW-07-157）

在 R06-HW-07-157 中，ESP32 MCPWM 与捕获中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 ESP32 MCPWM 与捕获中断 的 硬件故障与复位根因定位 时，R06-HW-07-157 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-157 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 15.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-157 的数值口径为 calculated，在 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 5 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_LEVEL1。

## 交叉链接（R06-HW-07-157）

> 以下链接把 R06-HW-07-157 中的 ESP32 MCPWM 与捕获中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python threading 调度仿真：时间片与同优先级轮转（负载）](/docs/software/r06-sw01-rtos-programming/044-scheduling-12-03-timeslice-roundrobin)（软件编程 · SW-01）
- [阶段项目：多任务采集控制器：工具链与跟踪环境（验收）](/docs/course/r06-cr04-embedded-rtos-route/015-rtos-06-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/011-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-04）
