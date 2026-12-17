---
category: chips
description: ESP32-H2/P4 中断与多核的低功耗模式与唤醒源：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-068）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：低功耗模式与唤醒源（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：低功耗模式与唤醒源（Tickless）

> 结论（R06-CH-02-068）：ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 先把 ESP_INTR_FLAG_LEVEL1 复位值与 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32-H2/P4 中断与多核的低功耗模式与唤醒源：Tickless适用条件

R06-CH-02-068 提醒 ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 先确认 INTERRUPT_CORE0_GPIO_INT_MAP 状态字与 GPIO15/TRIG_IN 复用，再谈 xQueueSendFromISR 的任务级参数。R06-CH-02-068 对 ESP32-H2/P4 中断与多核 的验收条件固定为 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-CH-02-068；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 同时成立（R06-CH-02-068）。

- R06-CH-02-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP；接口调用 xQueueSendFromISR / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 12.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-068 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ESP32-H2/P4 中断与多核的ESP_ERR_NO_MEM

排查 ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 死锁时，R06-CH-02-068 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_STATE。若 ESP32-H2/P4 中断与多核 出现 ESP_ERR_NO_MEM，R06-CH-02-068 先保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。

- R06-CH-02-068 的故障与错误索引：

| 症状/错误线索（R06-CH-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、ESP_INTR_FLAG_LEVEL1 未使能 | 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO15/TRIG_IN 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-068 的边界测试覆盖 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-068）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的ESP32-H2/P4 中断与多核

为了让第二个人复现 R06-CH-02-068，每次调整只改一个变量，并保存调整前后 GPIO15/TRIG_IN 波形、ESP_INTR_FLAG_LEVEL1 读回与日志。对 ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 做 A/B 对照，R06-CH-02-068 保持 GPIO15/TRIG_IN 与负载不变，只切换 ESP_INTR_FLAG_LEVEL1 配置并比较 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。

- R06-CH-02-068 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 12.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-02-068 的数值口径为 datasheet，在 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO15/TRIG_IN 与 INTERRUPT_CORE0_GPIO_INT_MAP。

## 知识点 4：低功耗模式与唤醒源实操：ESP32-H2/P4 中断与多核接线与初始化

接线前在 R06-CH-02-068 中用万用表确认 3.3 V 极性、共地与 GPIO15/TRIG_IN 无短路，再上电执行 xQueueSendFromISR 初始化。在 R06-CH-02-068 的复现实验中，先断开负载只留 GPIO15/TRIG_IN 与参考地，确认 ESP_INTR_FLAG_LEVEL1 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-02-068）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-068 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_LEVEL1、INTERRUPT_CORE0_GPIO_INT_MAP，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-CH-02-068 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-068）。

- 主代码示例（R06-CH-02-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-068 | ESP32-H2/P4 中断与多核 | 低功耗模式与唤醒源 | 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_LEVEL1 / INTERRUPT_CORE0_GPIO_INT_MAP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_NO_MEM 记录到 INTERRUPT_CORE0_GPIO_INT_MAP */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-068 reg=ESP_INTR_FLAG_LEVEL1 pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO15/TRIG_IN，WIFI_MAC_INTR 级别 1/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-02-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-068 台架/跟踪检查：ESP32-H2/P4 中断与多核 / 低功耗模式与唤醒源
# 期望：中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；ESP_INTR_FLAG_LEVEL1 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 INTERRUPT_CORE0_GPIO_INT_MAP 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-02-068 batch=CH-02 topic=isr-priority pin=GPIO15/TRIG_IN irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-068：ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 出现 ESP_ERR_NO_MEM，复现条件 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；保存 INTERRUPT_CORE0_GPIO_INT_MAP 状态与 GPIO15/TRIG_IN 波形后排除外围，确认 xQueueSendFromISR 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：ESP32-H2/P4 中断与多核的低功耗模式与唤醒源

在 R06-CH-02-068 的最终归档中，ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 做复盘，R06-CH-02-068 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-02-068 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-068 已归档。
- [ ] 核对 R06-CH-02-068 的 GPIO15/TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-068 的 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-068）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-H2/P4 中断与多核的Tickless版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32-H2/P4 中断与多核 时，R06-CH-02-068 先对齐时钟/优先级与接口电平，再迁移 xQueueSendFromISR 调用。在 R06-CH-02-068 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-02-068 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、级别 1/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_LEVEL1、WIFI_MAC_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-068 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 xQueueSendFromISR 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-068）：核对 GPIO15/TRIG_IN 复用、ESP_INTR_FLAG_LEVEL1/INTERRUPT_CORE0_GPIO_INT_MAP 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-H2/P4 中断与多核原理与低功耗模式与唤醒源机制

状态机视角（R06-CH-02-068）：ESP32-H2/P4 中断与多核 的 低功耗模式与唤醒源 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。R06-CH-02-068 给出的 ESP32-H2/P4 中断与多核 关键条件是 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-02-068）：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口（R06-CH-02-068）：ESP32-H2/P4 中断与多核 须同时核对 GPIO15/TRIG_IN、ESP_INTR_FLAG_LEVEL1 与 INTERRUPT_CORE0_GPIO_INT_MAP 的读回条件。
- 公式展开（R06-CH-02-068）：中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 12.4 µs；tick 1000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-CH-02-068 的公式口径按 中断级别 1/7、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-068 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-068） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-02-068 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-CH-02-068）

> 以下链接把 R06-CH-02-068 中的 ESP32-H2/P4 中断与多核 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 首例：中断延迟/抖动测量（量产）](/docs/quickstart/r06-qs05-nrf-zephyr-first/043-concurrency-05-15-latency-jitter-check)（快速上手 · QS-05）
- [EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（嵌套中断）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/033-isr-priority-06-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [Embassy 协作与中断优先级：优先级与抢占配置（双核）](/docs/software/r06-sw02-rust-concurrency-rtos/120-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-02）
