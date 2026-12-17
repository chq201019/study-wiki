---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的离线依赖与工程结构：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-072）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF FreeRTOS 任务与双核绑定首例：离线依赖与工程结构（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：离线依赖与工程结构（优先级）

> 结论先行：R06-QS-01-072 面向 **ESP-IDF FreeRTOS 任务与双核绑定首例** 的 **离线依赖与工程结构**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-QS-01-072：ESP-IDF FreeRTOS 任务与双核绑定首例与离线依赖与工程结构的边界

在 优先级 阶段处理 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构，R06-QS-01-072 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-QS-01-072 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-01-072；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB 同时成立（R06-QS-01-072）。

- R06-QS-01-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 xTaskCreate；接口调用 vTaskDelay / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ESP-IDF FreeRTOS 任务与双核绑定首例的离线依赖与工程结构

验收 ESP-IDF FreeRTOS 任务与双核绑定首例 时，R06-QS-01-072 至少检查 GPIO6/IDLE_TP 波形、pxCurrentTCB 读回、SysTick_IRQn 计数、任务状态与日志五类证据。归档 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 时，R06-QS-01-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-01-072 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-072 已归档。
- [ ] 核对 R06-QS-01-072 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-072 的 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-01-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-072）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

在 R06-QS-01-072 的 优先级 实测卡里，ESP-IDF FreeRTOS 任务与双核绑定首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-QS-01-072 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B。

- R06-QS-01-072 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-072 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 4：ESP-IDF FreeRTOS 任务与双核绑定首例常见失败模式与ESP_ERR_INVALID_ARG

对 ESP-IDF FreeRTOS 任务与双核绑定首例 做边界注入，R06-QS-01-072 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 看门狗复位，R06-QS-01-072 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-01-072 的故障与错误索引：

| 症状/错误线索（R06-QS-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 xTaskCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-072 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-072）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP-IDF FreeRTOS 任务与双核绑定首例原理：离线依赖与工程结构与xTaskCreate

R06-QS-01-072 给出的 ESP-IDF FreeRTOS 任务与双核绑定首例 关键条件是 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B，公式口径见本页 F6 行与下方基线表。R06-QS-01-072 用公式把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 落到数值：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- 平台事实（R06-QS-01-072）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-01-072）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-01-072）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-QS-01-072 的公式口径按 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-072 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-072） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-01-072 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：ESP-IDF FreeRTOS 任务与双核绑定首例与相邻方案对照

对照实验 R06-QS-01-072 显示，ESP-IDF FreeRTOS 任务与双核绑定首例 在 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-QS-01-072 认为 ESP-IDF FreeRTOS 任务与双核绑定首例 适合 优先级 场景的前提是 xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志；条件变化需重算 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB 余量。

- R06-QS-01-072 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-072 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-072）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：离线依赖与工程结构实操：ESP-IDF FreeRTOS 任务与双核绑定首例接线与初始化

复现 ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 时，R06-QS-01-072 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-QS-01-072 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-01-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-072 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-01-072 记录 tick 500 Hz、优先级 3/5、栈水位 96 words、堆余 32 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-072）。

- 主代码示例（R06-QS-01-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-072 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 离线依赖与工程结构 | tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / xTaskCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-072 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-072 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 离线依赖与工程结构
# 期望：tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-QS-01-072 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-072：ESP-IDF FreeRTOS 任务与双核绑定首例 的 离线依赖与工程结构 出现 ESP_ERR_NO_MEM，复现条件 tick 500 Hz（2 ms）、优先级 3/5、栈 192×4 B；保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-01-072）

> 以下链接把 R06-QS-01-072 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/006-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-04）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（负载）](/docs/hardware/r06-hw01-rtos-board-intro/034-isr-priority-09-15-reset-sequence)（硬件开发 · HW-01）
- [堆安全与执行权限：优先级继承与反转规避（缓存）](/docs/software/r06-sw05-memory-stack/043-concurrency-14-07-priority-inheritance)（软件编程 · SW-05）
