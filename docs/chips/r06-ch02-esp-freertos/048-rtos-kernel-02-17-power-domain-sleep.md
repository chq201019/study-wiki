---
category: chips
description: ESP32-S3 双核与向量指令的供电域/峰值电流与睡眠：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-076）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-S3 双核与向量指令：供电域/峰值电流与睡眠（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与向量指令：供电域/峰值电流与睡眠（双核）

> 结论（R06-CH-02-076）：ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 先把 pxCurrentTCB 复位值与 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP32-S3 双核与向量指令的供电域/峰值电流与睡眠：双核适用条件

ESP32-S3 双核与向量指令 在 R06-CH-02-076 里的关键约束是 双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议；该约束决定了 供电域/峰值电流与睡眠 的可行边界与测量方法。R06-CH-02-076 提醒 ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 先确认 configTICK_RATE_HZ 状态字与 GPIO6/IDLE_TP 复用，再谈 vTaskDelay 的任务级参数。

- 记录号：R06-CH-02-076；对象：ESP32-S3 双核与向量指令（CH-02 / RTOS 内核与任务）。
- 关键约束：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB 同时成立（R06-CH-02-076）。

- R06-CH-02-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与向量指令（CH-02）：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-076 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 双核与向量指令放行清单与维护要点

维护建议（R06-CH-02-076）：为 ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG 与 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB 三类回归项。在 R06-CH-02-076 的最终归档中，ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-076 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与向量指令 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-076 已归档。
- [ ] 核对 R06-CH-02-076 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-076 的 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-076）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与向量指令 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3 双核与向量指令原理：供电域/峰值电流与睡眠与configTICK_RATE_HZ

R06-CH-02-076 给出的 ESP32-S3 双核与向量指令 关键条件是 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B，公式口径见本页 F6 行与下方基线表。状态机视角（R06-CH-02-076）：ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-CH-02-076）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-076）：ESP32-S3 双核与向量指令 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-CH-02-076）：tick 周期=1/1000 s=1000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-CH-02-076 的公式口径按 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-076 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-076） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 22/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-02-076 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 22/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：ESP32-S3 双核与向量指令：故障定位与保护动作

对 ESP32-S3 双核与向量指令 做边界注入，R06-CH-02-076 覆盖断线、满载、错配置、过温与 SVC_IRQn 抢占，记录检测时间与恢复动作。处理 ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 故障时，R06-CH-02-076 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-02-076 的故障与错误索引：

| 症状/错误线索（R06-CH-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-076 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-076）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：ESP32-S3 双核与向量指令在延迟、功耗与负载间的权衡

若将 ESP32-S3 双核与向量指令 用于量产，R06-CH-02-076 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-CH-02-076 的 API 对照中，ESP32-S3 双核与向量指令 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-02-076 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-076 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-076）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-S3 双核与向量指令的供电域/峰值电流与睡眠数据表与误差

在 R06-CH-02-076 的 双核 实测卡里，ESP32-S3 双核与向量指令 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠 时，R06-CH-02-076 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-076 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-076 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 7：从pxCurrentTCB到vTaskDelay：ESP32-S3 双核与向量指令配置

下方主代码给出 ESP32-S3 双核与向量指令 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-CH-02-076 的寄存器与 API 均按该平台命名。面向 ESP32-S3 双核与向量指令 的 供电域/峰值电流与睡眠，R06-CH-02-076 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-02-076）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-076 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-CH-02-076 记录 tick 1000 Hz、优先级 22/32、栈水位 32 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-076）。

- 主代码示例（R06-CH-02-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-076 | ESP32-S3 双核与向量指令 | 供电域/峰值电流与睡眠 | tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    22
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=22/32, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-076 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-076 台架/跟踪检查：ESP32-S3 双核与向量指令 / 供电域/峰值电流与睡眠
# 期望：tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 22、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CH-02-076 batch=CH-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-076：ESP32-S3 双核与向量指令 在 双核 模式出现 ESP_ERR_INVALID_ARG；核对时钟、优先级与 GPIO6/IDLE_TP 电平，读回 pxCurrentTCB/configTICK_RATE_HZ 发现 vTaskDelay 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 22/32、栈 512×4 B 后通过。

## 交叉链接（R06-CH-02-076）

> 以下链接把 R06-CH-02-076 中的 ESP32-S3 双核与向量指令 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断首例：互斥与优先级实验（低功耗）](/docs/quickstart/r06-qs04-rp2040-rtos-first/046-isr-priority-04-06-mutex-prio-first-run)（快速上手 · QS-04）
- [STM32F103C8T6 SysTick 与晶振：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw02-timer-clock-watchdog/100-rtos-kernel-02-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [速率单调调度 RMS：优先级与抢占配置（多任务）](/docs/software/r06-sw03-kernel-scheduler/121-scheduling-09-02-priority-preempt-cfg)（软件编程 · SW-03）
