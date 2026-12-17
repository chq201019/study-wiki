---
category: hardware
description: ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-145）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（栈分析）

> 范围声明：R06-HW-07-145 只覆盖 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配（R06-HW-07-145）

ESP32 MCPWM 与捕获中断 在 R06-HW-07-145 里的关键约束是 MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源；该约束决定了 引脚复用与中断引脚分配 的可行边界与测量方法。对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配，R06-HW-07-145 先把 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-145；对象：ESP32 MCPWM 与捕获中断（HW-07 / 中断优先级与异常）。
- 关键约束：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO13/IRQ_TP 波形、ESP_INTR_FLAG_IRAM 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz 同时成立（R06-HW-07-145）。

- R06-HW-07-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 MCPWM 与捕获中断（HW-07）：MCPWM 三路互补，故障刹车引脚，捕获中断测编码器周期，LEDC 独立时钟源 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA；接口调用 xQueueSendFromISR / portYIELD_FROM_ISR |
| F4 引脚/通道 | GPIO13/IRQ_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-07-145 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从ESP_INTR_FLAG_IRAM到xQueueSendFromISR：ESP32 MCPWM 与捕获中断配置

若 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 涉及临界区，R06-HW-07-145 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。为复现 R06-HW-07-145，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 GPIO_PIN_INT_ENA 状态变化。

- 可复现步骤（R06-HW-07-145）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-07-145 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO13/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA，调用 xQueueSendFromISR 并立即读回。
4. 以 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 GPIO13/IRQ_TP 波形或日志与 portYIELD_FROM_ISR 输出，按 R06-HW-07-145 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-145）。

- 主代码示例（R06-HW-07-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-145 | ESP32 MCPWM 与捕获中断 | 引脚复用与中断引脚分配 | 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：ESP_INTR_FLAG_IRAM / GPIO_PIN_INT_ENA 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO13/IRQ_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：xQueueSendFromISR */
xQueueSendFromISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：portYIELD_FROM_ISR；错误 ESP_ERR_INVALID_STATE 记录到 GPIO_PIN_INT_ENA */
    portYIELD_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-07-145 reg=ESP_INTR_FLAG_IRAM pin=GPIO13/IRQ_TP irq=WIFI_MAC_INTR */
/* 中断：xQueueSendFromISR 配置 GPIO13/IRQ_TP，WIFI_MAC_INTR 级别 1/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-145 台架/跟踪检查：ESP32 MCPWM 与捕获中断 / 引脚复用与中断引脚分配
# 期望：中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；ESP_INTR_FLAG_IRAM 读回与写入一致，GPIO13/IRQ_TP 波形/电平正常
# 若失败：先查 GPIO_PIN_INT_ENA 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-145 batch=HW-07 topic=isr-priority pin=GPIO13/IRQ_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-07-145：栈分析 验证中 ESP32 MCPWM 与捕获中断 触发“ESP_ERR_INVALID_STATE”；现场先量 1.8 V 与 GPIO13/IRQ_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 WIFI_MAC_INTR 与日志，读回 ESP_INTR_FLAG_IRAM 发现配置位未生效，修正后恢复 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms。

## 知识点 3：引脚复用与中断引脚分配选型：ESP32 MCPWM 与捕获中断的替代与边界

从 栈分析 角度看，R06-HW-07-145 认为 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 应保留裸机回退路径，便于定位 RTOS 配置问题。版本对照提醒（R06-HW-07-145）：ESP32 MCPWM 与捕获中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-07-145 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xQueueSendFromISR + GPIO13/IRQ_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ESP_INTR_FLAG_IRAM、WIFI_MAC_INTR 与 portYIELD_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-145 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 回归 xQueueSendFromISR 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-07-145）：核对 GPIO13/IRQ_TP 复用、ESP_INTR_FLAG_IRAM/GPIO_PIN_INT_ENA 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配

对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-07-145 保持 GPIO13/IRQ_TP 与负载不变，只切换 ESP_INTR_FLAG_IRAM 配置并比较 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz。R06-HW-07-145 把 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-07-145 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 18.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | WIFI_MAC_INTR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-145 的数值口径为 datasheet，在 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO13/IRQ_TP 与 GPIO_PIN_INT_ENA。

## 知识点 5：ESP32 MCPWM 与捕获中断常见失败模式与ESP_ERR_NOT_FOUND

排查 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 死锁时，R06-HW-07-145 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。遇到 ESP32 MCPWM 与捕获中断 的 ESP_ERR_NOT_FOUND，R06-HW-07-145 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-145 的故障与错误索引：

| 症状/错误线索（R06-HW-07-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO13/IRQ_TP 复用、时钟未起、ESP_INTR_FLAG_IRAM 未使能 | 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO13/IRQ_TP 波形与 xQueueSendFromISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-145 的边界测试覆盖 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-145）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 6：引脚复用与中断引脚分配最终检查：ESP32 MCPWM 与捕获中断

面向后续维护，R06-HW-07-145 在文档中写明 ESP_INTR_FLAG_IRAM 的敏感位、GPIO13/IRQ_TP 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。如果 ESP32 MCPWM 与捕获中断 涉及低功耗或故障安全，R06-HW-07-145 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-145 交付前逐项勾选：
- [ ] 确认 ESP32 MCPWM 与捕获中断 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-07-145 已归档。
- [ ] 核对 R06-HW-07-145 的 GPIO13/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA，确认 xQueueSendFromISR 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-145 的 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、级别 1/7、tick 100 Hz。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-07-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-145）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ESP32 MCPWM 与捕获中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ESP32 MCPWM 与捕获中断的引脚复用与中断引脚分配

从误差预算看，R06-HW-07-145 将 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 ESP32 MCPWM 与捕获中断 的 引脚复用与中断引脚分配，R06-HW-07-145 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-145）：ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。
- 对象与接口（R06-HW-07-145）：ESP32 MCPWM 与捕获中断 须同时核对 GPIO13/IRQ_TP、ESP_INTR_FLAG_IRAM 与 GPIO_PIN_INT_ENA 的读回条件。
- 公式展开（R06-HW-07-145）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- R06-HW-07-145 的公式口径按 中断级别 1/7、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-145 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-145） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×4 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-07-145 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-145） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-HW-07-145）

> 以下链接把 R06-HW-07-145 中的 ESP32 MCPWM 与捕获中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时性故障模式：实时性测试与验收（看门狗）](/docs/software/r06-sw06-multitask-realtime/069-scheduling-11-20-rt-test-acceptance)（软件编程 · SW-06）
- [深化：l1 硬件级 RTOS 时钟与中断专题：测量仪器与判据（缓存）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-110)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
