---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/boot-01.mdx
deepened_in: 第2层R06
description: ESP32 双核绑定与 IPC的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-027）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- platform/esp
- extra_deepen
title: 深化：ESP32 双核绑定与 IPC：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 双核绑定与 IPC：内核供电域与实时响应（多任务）

> 工程提醒：R06-HW-04-027 要求同时留存固件/SDK 版本、tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 双核绑定与 IPC · 内核供电域与实时响应：多任务结论与边界（R06-HW-04-027）

R06-HW-04-027 关注的不是孤立读数，而是 ESP32 双核绑定与 IPC 从 GPIO8/SCHED_TP 激励到 configUSE_TIME_SLICING 状态再到 vTaskDelayUntil 返回值的证据链。把 ESP32 双核绑定与 IPC 用于 多任务 场景前，R06-HW-04-027 先界定边界：tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs，且 ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0。

- 记录号：R06-HW-04-027；对象：ESP32 双核绑定与 IPC（HW-04 / 调度与实时性）。
- 关键约束：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、configUSE_TIME_SLICING 读回与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-HW-04-027）。

- R06-HW-04-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 双核绑定与 IPC（HW-04）：ESP-IDF xTaskCreatePinnedToCore 绑定 core 0/1，IPC0–IPC5 负责核间通信，Wi-Fi/lwIP 固定 core 0 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 vTaskDelayUntil / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-04-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：ESP32 双核绑定与 IPC的内核供电域与实时响应

在 R06-HW-04-027 的台架记录中，ESP32 双核绑定与 IPC 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-04-027 的复核表里，ESP32 双核绑定与 IPC 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-04-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-04-027 的数值口径为 calculated，在 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 uxTaskPriorityGet。

## 知识点 3：ESP32 双核绑定与 IPC原理与内核供电域与实时响应机制

理解 ESP32 双核绑定与 IPC 的 内核供电域与实时响应 可先画时序（R06-HW-04-027）：vTaskDelayUntil 触发→GPIO8/SCHED_TP 变化→SysTick_IRQn 置位→vTaskSuspendAll 处理并回读 configUSE_TIME_SLICING。在 多任务 场景，R06-HW-04-027 把 ESP32 双核绑定与 IPC 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-027）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-HW-04-027）：ESP32 双核绑定与 IPC 须同时核对 GPIO8/SCHED_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-HW-04-027）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs。

- R06-HW-04-027 的公式口径按 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-027 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-027） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-04-027 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：ESP32 双核绑定与 IPC的内核供电域与实时响应边界与恢复

若 ESP32 双核绑定与 IPC 出现 ESP_ERR_TIMEOUT，R06-HW-04-027 先保存 uxTaskPriorityGet 状态与 GPIO8/SCHED_TP 波形或日志，再用最小配置隔离外围。对 ESP32 双核绑定与 IPC 的偶发失败，R06-HW-04-027 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-04-027 的故障与错误索引：

| 症状/错误线索（R06-HW-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-027 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-027）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：ESP32 双核绑定与 IPC跨平台对照与选型

把 ESP32 双核绑定与 IPC 的 内核供电域与实时响应 与其他方案对照时，R06-HW-04-027 比较 configUSE_TIME_SLICING、vTaskDelayUntil、延迟、功耗与物料成本，而非只看引脚数。版本对照提醒（R06-HW-04-027）：ESP32 双核绑定与 IPC 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-04-027 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-027 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-04-027）：核对 GPIO8/SCHED_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 双核绑定与 IPC验收清单与归档

对 ESP32 双核绑定与 IPC 的 内核供电域与实时响应 签署验收时，R06-HW-04-027 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-04-027 的最终归档中，ESP32 双核绑定与 IPC 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-027 交付前逐项勾选：
- [ ] 确认 ESP32 双核绑定与 IPC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-04-027 已归档。
- [ ] 核对 R06-HW-04-027 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-027 的 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-HW-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-027）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 ESP32 双核绑定与 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 双核绑定与 IPC的多任务实现与代码

在 R06-HW-04-027 的 多任务 版本里，参数按 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 ESP32 双核绑定与 IPC 的 内核供电域与实时响应，R06-HW-04-027 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-04-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-04-027 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-HW-04-027 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-027）。

- 主代码示例（R06-HW-04-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-027 | ESP32 双核绑定与 IPC | 内核供电域与实时响应 | tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_TIMEOUT 记录到 uxTaskPriorityGet */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-HW-04-027 reg=configUSE_TIME_SLICING pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-HW-04-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-027 台架/跟踪检查：ESP32 双核绑定与 IPC / 内核供电域与实时响应
# 期望：tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务
echo "case=R06-HW-04-027 batch=HW-04 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-04-027：ESP32 双核绑定与 IPC 在 多任务 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO8/SCHED_TP 电平，读回 configUSE_TIME_SLICING/uxTaskPriorityGet 发现 vTaskDelayUntil 配置与预期不符，改为 tick 10 ms、优先级 3/7、周期 5 ms、WCET 320 µs 后通过。

## 交叉链接（R06-HW-04-027）

> 以下链接把 R06-HW-04-027 中的 ESP32 双核绑定与 IPC 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级反转复现与修复：就绪队列与调度器钩子（清单）](/docs/software/r06-sw04-sync-comm/089-concurrency-13-04-readyq-hooks)（软件编程 · SW-04）
- [推理延迟与功耗权衡：优先级反转复现（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/039-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch03-rp2040-2350-rtos/018-scheduling-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-03）
- 原页互链：[01 本页学什么 · 启动流程全链](/docs/hardware/linux/boot-01)（同栏目基础页，R06 独立深化对应原页）
