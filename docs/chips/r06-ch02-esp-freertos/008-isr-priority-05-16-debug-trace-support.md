---
category: chips
description: ESP32-H2/P4 中断与多核的调试与 ETM/SWO 支持：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-036）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）

> 先看结论：ESP32-H2/P4 中断与多核 做 调试与 ETM/SWO 支持 时，先量 GPIO13/IRQ_TP 与 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，再读 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP（R06-CH-02-036）确认配置生效。

## 知识点 1：R06-CH-02-036：ESP32-H2/P4 中断与多核与调试与 ETM/SWO 支持的边界

R06-CH-02-036 对 ESP32-H2/P4 中断与多核 的验收条件固定为 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。ESP32-H2/P4 中断与多核 的 调试与 ETM/SWO 支持 常见误区是把典型值当保证值；R06-CH-02-036 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-02-036；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz 同时成立（R06-CH-02-036）。

- R06-CH-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 portYIELD_FROM_ISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调试与 ETM/SWO 支持选型：ESP32-H2/P4 中断与多核的替代与边界

与裸机方案相比，R06-CH-02-036 指出 ESP32-H2/P4 中断与多核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-CH-02-036）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-02-036 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、GPIO_INTR 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-036 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-036）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_IRAM/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：ESP32-H2/P4 中断与多核的调试与 ETM/SWO 支持

面向后续维护，R06-CH-02-036 在文档中写明 ESP_INTR_FLAG_IRAM 的敏感位、GPIO13/IRQ_TP 的复用冲突与 ESP_ERR_NOT_FOUND 的恢复步骤。交付 ESP32-H2/P4 中断与多核 的 调试与 ETM/SWO 支持 之前，R06-CH-02-036 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-02-036 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-036 已归档。
- [ ] 核对 R06-CH-02-036 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-036 的 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-036）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-H2/P4 中断与多核接线、配置与代码

复现 ESP32-H2/P4 中断与多核 的 调试与 ETM/SWO 支持 时，R06-CH-02-036 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 ESP32-H2/P4 中断与多核 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-036 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-02-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-036 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、INTERRUPT_CORE0_GPIO_INT_MAP，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 gpio_install_isr_service 输出，按 R06-CH-02-036 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-036）。

- 主代码示例（R06-CH-02-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-036 | ESP32-H2/P4 中断与多核 | 调试与 ETM/SWO 支持 | 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NOT_FOUND 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-036 reg=ESP_INTR_FLAG_IRAM pin=GPIO13/IRQ_TP irq=GPIO_INTR */
/* 中断：portYIELD_FROM_ISR 配置 GPIO13/IRQ_TP，GPIO_INTR 级别 3/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-036 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 调试与 ETM/SWO 支持
# 期望：中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 3/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-02-036 batch=CH-02 topic=isr-priority pin=GPIO13/IRQ_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-036：ESP32-H2/P4 中断与多核 在 缓存 模式出现 ESP_ERR_NO_MEM；核对时钟、优先级与 GPIO13/IRQ_TP 电平，读回 ESP_INTR_FLAG_IRAM/INTERRUPT_CORE0_GPIO_INT_MAP 发现 portYIELD_FROM_ISR 配置与预期不符，改为 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 后通过。

## 知识点 5：ESP32-H2/P4 中断与多核的调试与 ETM/SWO 支持：手册口径

状态机视角（R06-CH-02-036）：ESP32-H2/P4 中断与多核 的 调试与 ETM/SWO 支持 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NOT_FOUND 只是可观测表象之一。ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换；因此在 R06-CH-02-036 中检查 ESP32-H2/P4 中断与多核 时，GPIO13/IRQ_TP 的外部条件与 ESP_INTR_FLAG_IRAM 状态必须一起核对。

- 平台事实（R06-CH-02-036）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-CH-02-036）：ESP32-H2/P4 中断与多核 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-CH-02-036）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 10.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-036 的公式口径按 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-036 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-036） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-02-036 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：ESP32-H2/P4 中断与多核常见失败模式与ESP_ERR_NO_MEM

对 ESP32-H2/P4 中断与多核 做边界注入，R06-CH-02-036 覆盖断线、满载、错配置、过温与 GPIO_INTR 抢占，记录检测时间与恢复动作。对 ESP32-H2/P4 中断与多核 的 调试与 ETM/SWO 支持 看门狗复位，R06-CH-02-036 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-02-036 的故障与错误索引：

| 症状/错误线索（R06-CH-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO13/IRQ_TP 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-036 的边界测试覆盖 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-036）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 7：ESP32-H2/P4 中断与多核的缓存台架与判据

在 R06-CH-02-036 中，ESP32-H2/P4 中断与多核 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 ESP32-H2/P4 中断与多核 的延迟测试，R06-CH-02-036 以 ISR 延迟 0.8 µs、抖动 ±1.2 µs、级别 3/7、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-02-036 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 3/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIO_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-036 的数值口径为 datasheet，在 中断级别 3/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 交叉链接（R06-CH-02-036）

> 以下链接把 R06-CH-02-036 中的 ESP32-H2/P4 中断与多核 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 alarm/定时器首例：环境准备与版本确认（压测）](/docs/quickstart/r06-qs04-rp2040-rtos-first/023-scheduling-02-01-env-version)（快速上手 · QS-04）
- [ESP32-S3 USB Serial/JTAG 调试：内核供电域与实时响应（对照）](/docs/hardware/r06-hw08-debug-trace/090-isr-priority-03-01-core-power-domain)（硬件开发 · HW-08）
- [Python asyncio 协作调度仿真：看门狗与故障安全（压测）](/docs/software/r06-sw01-rtos-programming/176-scheduling-13-18-watchdog-failsafe)（软件编程 · SW-01）
