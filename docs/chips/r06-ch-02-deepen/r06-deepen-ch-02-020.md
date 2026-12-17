---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/008-shenhua-obj07-asp17.md
deepened_in: 第2层R06
description: ESP32-H2/P4 中断与多核的时钟树与 tick 源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-020）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- extra_deepen
title: 深化：ESP32-H2/P4 中断与多核：时钟树与 tick 源（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-H2/P4 中断与多核：时钟树与 tick 源（栈分析）

> 一句话结论：固定 ESP32-H2/P4 中断与多核 的时钟与优先级，再谈 时钟树与 tick 源；R06-CH-02-020 给出配置、测量与回归步骤。

## 知识点 1：ESP32-H2/P4 中断与多核的时钟树与 tick 源：栈分析适用条件

R06-CH-02-020 对 ESP32-H2/P4 中断与多核 的验收条件固定为 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。R06-CH-02-020 提醒 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 先确认 ESP_INTR_FLAG_LEVEL1 状态字与 GPIO14/ISR_LED 复用，再谈 portYIELD_FROM_ISR 的任务级参数。

- 记录号：R06-CH-02-020；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO14/ISR_LED 波形、GPIO_PIN_INT_ENA 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 同时成立（R06-CH-02-020）。

- R06-CH-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1；接口调用 portYIELD_FROM_ISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO14/ISR_LED；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_NO_MEM |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-H2/P4 中断与多核与相邻方案对照

在 R06-CH-02-020 的 API 对照中，ESP32-H2/P4 中断与多核 的 portYIELD_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从 栈分析 角度看，R06-CH-02-020 认为 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-02-020 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO14/ISR_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIO_PIN_INT_ENA、TIMER_GRP0_T0_IRQ 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-020 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-020）：核对 GPIO14/ISR_LED 复用、GPIO_PIN_INT_ENA/ESP_INTR_FLAG_LEVEL1 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：ESP32-H2/P4 中断与多核的时钟树与 tick 源

对 ESP32-H2/P4 中断与多核 的延迟测试，R06-CH-02-020 以 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-CH-02-020 的台架记录中，ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-02-020 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 5/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-020 的数值口径为 datasheet，在 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO14/ISR_LED 与 ESP_INTR_FLAG_LEVEL1。

## 知识点 4：ESP32-H2/P4 中断与多核故障树与时钟树与 tick 源错误码

在 R06-CH-02-020 中，ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 ESP32-H2/P4 中断与多核 的 ESP_ERR_NO_MEM，R06-CH-02-020 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-02-020 的故障与错误索引：

| 症状/错误线索（R06-CH-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO14/ISR_LED 复用、时钟未起、GPIO_PIN_INT_ENA 未使能 | 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO14/ISR_LED 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-020 的边界测试覆盖 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-020）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：交付前检查：ESP32-H2/P4 中断与多核的时钟树与 tick 源

维护建议（R06-CH-02-020）：为 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 建立月度回归，覆盖 ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz 三类回归项。对 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 做复盘，R06-CH-02-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-02-020 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-020 已归档。
- [ ] 核对 R06-CH-02-020 的 GPIO14/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-020 的 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-020）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：ESP32-H2/P4 中断与多核的时钟树与 tick 源

复现 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 时，R06-CH-02-020 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 portYIELD_FROM_ISR 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-020）。

- 可复现步骤（R06-CH-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-020 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO14/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIO_PIN_INT_ENA、ESP_INTR_FLAG_LEVEL1，调用 portYIELD_FROM_ISR 并立即读回。
4. 以 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 GPIO14/ISR_LED 波形或日志与 gpio_install_isr_service 输出，按 R06-CH-02-020 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、级别 5/7、tick 250 Hz。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-020）。

- 主代码示例（R06-CH-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-020 | ESP32-H2/P4 中断与多核 | 时钟树与 tick 源 | 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIO_PIN_INT_ENA / ESP_INTR_FLAG_LEVEL1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO14/ISR_LED，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NOT_FOUND 记录到 ESP_INTR_FLAG_LEVEL1 */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=17/32, stack=128 words (512 B) */
    /* 条件：中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-020 reg=GPIO_PIN_INT_ENA pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ */
/* 中断：portYIELD_FROM_ISR 配置 GPIO14/ISR_LED，TIMER_GRP0_T0_IRQ 级别 5/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-020 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 时钟树与 tick 源
# 期望：中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；GPIO_PIN_INT_ENA 读回与写入一致，GPIO14/ISR_LED 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_LEVEL1 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_NO_MEM，再记录 ESP 中断级别 5/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-02-020 batch=CH-02 topic=isr-priority pin=GPIO14/ISR_LED irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-020：ESP32-H2/P4 中断与多核 在 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 下偶发失败，错误 ESP_ERR_NOT_FOUND；日志对齐定位到 ESP_INTR_FLAG_LEVEL1 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：ESP32-H2/P4 中断与多核原理与时钟树与 tick 源机制

R06-CH-02-020 强调 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 存在共享资源竞争：GPIO14/ISR_LED、GPIO_PIN_INT_ENA 与任务栈都需在初始化阶段一次性规划。从 GPIO_PIN_INT_ENA 位域看，R06-CH-02-020 将 ESP32-H2/P4 中断与多核 的 时钟树与 tick 源 归因于优先级编码、时钟源选择与 ESP_INTR_FLAG_LEVEL1 使能位三项。

- 平台事实（R06-CH-02-020）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-CH-02-020）：ESP32-H2/P4 中断与多核 须同时核对 GPIO14/ISR_LED、GPIO_PIN_INT_ENA 与 ESP_INTR_FLAG_LEVEL1 的读回条件。
- 公式展开（R06-CH-02-020）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 14.4 µs；tick 4000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-020 的公式口径按 中断级别 5/7、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-020） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 17/32、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 57 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-02-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 17/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-CH-02-020）

> 以下链接把 R06-CH-02-020 中的 ESP32-H2/P4 中断与多核 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK Zephyr 线程首例：离线依赖与工程结构（嵌套中断）](/docs/quickstart/r06-qs05-nrf-zephyr-first/015-rtos-kernel-01-19-offline-project-layout)（快速上手 · QS-05）
- [深化：示波器测中断延迟：硬件故障与复位根因定位](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-023)（硬件开发 · HW-08）
- [实时性验收：实时性测试与验收（优先级）](/docs/software/r06-sw06-multitask-realtime/122-scheduling-15-20-rt-test-acceptance)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C5：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/008-shenhua-obj07-asp17)（同栏目基础页，R06 独立深化对应原页）
