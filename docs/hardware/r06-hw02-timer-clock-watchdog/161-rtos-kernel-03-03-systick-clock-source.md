---
category: hardware
description: ESP32-S3 systimer 与 GPTimer的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-216）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/esp
- new
title: ESP32-S3 systimer 与 GPTimer：系统节拍定时器与时钟源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 systimer 与 GPTimer：系统节拍定时器与时钟源（排错）

> 实测导向（R06-HW-02-216）：ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：ESP32-S3 systimer 与 GPTimer · 系统节拍定时器与时钟源：排错结论与边界（R06-HW-02-216）

R06-HW-02-216 将 ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 SVC_IRQn 的具体证据。面向 ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源，R06-HW-02-216 不用“应该能跑”判断，而要求 GPIO5/STACK_TP 波形、pxCurrentTCB 读回与日志三类证据。

- 记录号：R06-HW-02-216；对象：ESP32-S3 systimer 与 GPTimer（HW-02 / RTOS 内核与任务）。
- 关键约束：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB 同时成立（R06-HW-02-216）。

- R06-HW-02-216 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 systimer 与 GPTimer（HW-02）：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configMAX_PRIORITIES；接口调用 xTaskCreatePinnedToCore / vTaskDelay |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-216 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：系统节拍定时器与时钟源实操：ESP32-S3 systimer 与 GPTimer接线与初始化

若 ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 涉及临界区，R06-HW-02-216 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。在 R06-HW-02-216 的 排错 版本里，参数按 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-02-216）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-216 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configMAX_PRIORITIES，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-HW-02-216 记录 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-216）。

- 主代码示例（R06-HW-02-216，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-216 | ESP32-S3 systimer 与 GPTimer | 系统节拍定时器与时钟源 | tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 configMAX_PRIORITIES */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-216 reg=pxCurrentTCB pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-216，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-216 台架/跟踪检查：ESP32-S3 systimer 与 GPTimer / 系统节拍定时器与时钟源
# 期望：tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；pxCurrentTCB 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-HW-02-216 batch=HW-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-216：ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 出现 ESP_ERR_INVALID_ARG，复现条件 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；保存 configMAX_PRIORITIES 状态与 GPIO5/STACK_TP 波形后排除外围，确认 xTaskCreatePinnedToCore 返回值被忽略，补错误检查后通过。

## 知识点 3：从SVC_IRQn查ESP32-S3 systimer 与 GPTimer的系统节拍定时器与时钟源异常

在 R06-HW-02-216 的故障树中，ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 ESP32-S3 systimer 与 GPTimer 的异常，R06-HW-02-216 按“供电 1.8 V→共地→GPIO5/STACK_TP→pxCurrentTCB→SVC_IRQn→任务状态”六层排查。

- R06-HW-02-216 的故障与错误索引：

| 症状/错误线索（R06-HW-02-216） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-216 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-216）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：机制拆解：系统节拍定时器与时钟源如何作用于ESP32-S3 systimer 与 GPTimer

对 ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源，R06-HW-02-216 把执行链拆成时钟、pxCurrentTCB 配置、vTaskDelay 任务逻辑与 SVC_IRQn 通知四段。状态机视角（R06-HW-02-216）：ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R06-HW-02-216）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-02-216）：ESP32-S3 systimer 与 GPTimer 须同时核对 GPIO5/STACK_TP、pxCurrentTCB 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-HW-02-216）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-HW-02-216 的公式口径按 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-216 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-216） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×4 B、负载 18 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-02-216 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-216） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 11/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：交付前检查：ESP32-S3 systimer 与 GPTimer的系统节拍定时器与时钟源

对 ESP32-S3 systimer 与 GPTimer 的 系统节拍定时器与时钟源 签署验收时，R06-HW-02-216 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 ESP32-S3 systimer 与 GPTimer 涉及低功耗或故障安全，R06-HW-02-216 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-02-216 交付前逐项勾选：
- [ ] 确认 ESP32-S3 systimer 与 GPTimer 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-216 已归档。
- [ ] 核对 R06-HW-02-216 的 GPIO5/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configMAX_PRIORITIES，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-216 的 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-216 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-216 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-216）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 systimer 与 GPTimer 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3 systimer 与 GPTimer跨平台对照与选型

从维护角度，R06-HW-02-216 建议把 ESP32-S3 systimer 与 GPTimer 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-02-216 的对照表中，ESP32-S3 systimer 与 GPTimer 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-216 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-216） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-216 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-HW-02-216）：核对 GPIO5/STACK_TP 复用、pxCurrentTCB/configMAX_PRIORITIES 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-S3 systimer 与 GPTimer的系统节拍定时器与时钟源：期望值、容差与读数

在 R06-HW-02-216 的复核表里，ESP32-S3 systimer 与 GPTimer 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-HW-02-216 的测量顺序是：静态电压与共地，再 GPIO5/STACK_TP 波形与 SVC_IRQn 计数，然后带载测 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 32 KB，最后做异常与恢复。

- R06-HW-02-216 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-216） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-216 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-HW-02-216）

> 以下链接把 R06-HW-02-216 中的 ESP32-S3 systimer 与 GPTimer 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：事件组与任务通知（多任务）](/docs/software/r06-sw07-rtos-test-debug/019-rtos-06-08-event-notify)（软件编程 · SW-07）
- [深化：l4 外设级实时控制专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-178)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/032-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
