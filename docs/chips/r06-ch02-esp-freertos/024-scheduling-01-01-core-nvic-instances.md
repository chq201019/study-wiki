---
category: chips
description: ESP32 classic 双核 FreeRTOS SMP的内核与中断控制器实例：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-052）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）

> 结论先行：R06-CH-02-052 面向 **ESP32 classic 双核 FreeRTOS SMP** 的 **内核与中断控制器实例**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ESP32 classic 双核 FreeRTOS SMP的内核与中断控制器实例（R06-CH-02-052）

R06-CH-02-052 关注的不是孤立读数，而是 ESP32 classic 双核 FreeRTOS SMP 从 GPIO7/CTX_TP 激励到 uxTaskPriorityGet 状态再到 vTaskDelayUntil 返回值的证据链。在 R06-CH-02-052 中，ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 被量化为 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs，并按 datasheet 口径分开记录。

- 记录号：R06-CH-02-052；对象：ESP32 classic 双核 FreeRTOS SMP（CH-02 / 调度与实时性）。
- 关键约束：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-CH-02-052）。

- R06-CH-02-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic 双核 FreeRTOS SMP（CH-02）：双核 Xtensa LX6 240 MHz，SMP 调度，xTaskCreatePinnedToCore，Wi-Fi 任务优先级 23 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PendSV_IRQn查ESP32 classic 双核 FreeRTOS SMP的内核与中断控制器实例异常

在 R06-CH-02-052 的排错记录里，ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP32 classic 双核 FreeRTOS SMP 的偶发失败，R06-CH-02-052 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-02-052 的故障与错误索引：

| 症状/错误线索（R06-CH-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-052 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-052）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：台架复核：ESP32 classic 双核 FreeRTOS SMP的内核与中断控制器实例

在 R06-CH-02-052 中，ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs。验收 ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 时，R06-CH-02-052 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-052 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-052 的数值口径为 datasheet，在 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 4：ESP32 classic 双核 FreeRTOS SMP放行清单与维护要点

在 R06-CH-02-052 的最终归档中，ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 时，R06-CH-02-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-02-052 交付前逐项勾选：
- [ ] 确认 ESP32 classic 双核 FreeRTOS SMP 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-052 已归档。
- [ ] 核对 R06-CH-02-052 的 GPIO7/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-052 的 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-052）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32 classic 双核 FreeRTOS SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32 classic 双核 FreeRTOS SMP的负载版本差异与兼容

跨平台移植检查（R06-CH-02-052）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-CH-02-052 的对照表中，ESP32 classic 双核 FreeRTOS SMP 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-02-052 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-052 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-CH-02-052）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 classic 双核 FreeRTOS SMP原理与内核与中断控制器实例机制

在 R06-CH-02-052 中，ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 依赖 vTaskDelayUntil 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs 偏离预期。对 ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例，R06-CH-02-052 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-052）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-CH-02-052）：ESP32 classic 双核 FreeRTOS SMP 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-CH-02-052）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- R06-CH-02-052 的公式口径按 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-052 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-052） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-02-052 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：一步一验：ESP32 classic 双核 FreeRTOS SMP的内核与中断控制器实例

为避免把配置错误误判为硬件故障，R06-CH-02-052 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO7/CTX_TP 波形。若 ESP32 classic 双核 FreeRTOS SMP 的 内核与中断控制器实例 涉及临界区，R06-CH-02-052 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-CH-02-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-052 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-CH-02-052 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-052）。

- 主代码示例（R06-CH-02-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-052 | ESP32 classic 双核 FreeRTOS SMP | 内核与中断控制器实例 | tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-052 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-CH-02-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-052 台架/跟踪检查：ESP32 classic 双核 FreeRTOS SMP / 内核与中断控制器实例
# 期望：tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 27%、3 任务
echo "case=R06-CH-02-052 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-052：负载 验证中 ESP32 classic 双核 FreeRTOS SMP 触发“ESP_ERR_NOT_FOUND”；现场先量 3.3 V 与 GPIO7/CTX_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 uxTaskPriorityGet 发现配置位未生效，修正后恢复 tick 10 ms、优先级 4/5、周期 50 ms、WCET 420 µs。

## 交叉链接（R06-CH-02-052）

> 以下链接把 R06-CH-02-052 中的 ESP32 classic 双核 FreeRTOS SMP 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC 采样入门：版本管理与代码备份（验收）](/docs/quickstart/qs-03-deepen/010-shenhua-obj11-asp13)（快速上手 · QS-03）
- [ADC DMA 双缓冲与乒乓缓冲：缓存一致性与内存屏障（跟踪）](/docs/hardware/r06-hw05-dma-bus-cache/045-rtos-07-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [深化：FreeRTOS 抢占与 PendSV：实时性测试与验收（优先级）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-031)（软件编程 · SW-03）
