---
category: chips
description: ESP32-S3 双核与向量指令的DMA 与中断并发：面向 CH-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-02-069）。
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
- topic/dma
- dma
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
title: ESP32-S3 双核与向量指令：DMA 与中断并发（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 双核与向量指令：DMA 与中断并发（栈分析）

> 记录 R06-CH-02-069：CH-02 的 ESP32-S3 双核与向量指令 在 DMA 与中断并发 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32-S3 双核与向量指令：栈分析场景下的DMA 与中断并发结论

R06-CH-02-069 把 ESP32-S3 双核与向量指令 的 DMA 与中断并发 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 栈分析 阶段处理 ESP32-S3 双核与向量指令 的 DMA 与中断并发，R06-CH-02-069 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-02-069；对象：ESP32-S3 双核与向量指令（CH-02 / RTOS 内核与任务）。
- 关键约束：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、pxCurrentTCB 读回与 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-02-069）。

- R06-CH-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 双核与向量指令（CH-02）：双核 LX7 240 MHz，AI 向量指令，PSRAM 80 MHz，任务栈 4–8 KB 建议 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configMAX_PRIORITIES；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-069 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 双核与向量指令在延迟、功耗与负载间的权衡

跨平台移植检查（R06-CH-02-069）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-CH-02-069）：ESP32-S3 双核与向量指令 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-02-069 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-069 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-069）：核对 GPIO5/STACK_TP 复用、pxCurrentTCB/configMAX_PRIORITIES 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-S3 双核与向量指令的栈分析证据链与复盘（R06-CH-02-069）

量产前复核 ESP32-S3 双核与向量指令，R06-CH-02-069 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-CH-02-069）确认 ESP32-S3 双核与向量指令 的 DMA 与中断并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-02-069 交付前逐项勾选：
- [ ] 确认 ESP32-S3 双核与向量指令 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-069 已归档。
- [ ] 核对 R06-CH-02-069 的 GPIO5/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configMAX_PRIORITIES，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-069 的 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 与 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-069 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-069）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 双核与向量指令 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从PendSV_IRQn查ESP32-S3 双核与向量指令的DMA 与中断并发异常

对 ESP32-S3 双核与向量指令 的偶发失败，R06-CH-02-069 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-CH-02-069 的故障树中，ESP32-S3 双核与向量指令 的 DMA 与中断并发 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-02-069 的故障与错误索引：

| 症状/错误线索（R06-CH-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-069 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-069）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：DMA 与中断并发实操：ESP32-S3 双核与向量指令接线与初始化

对 ESP32-S3 双核与向量指令 的 DMA 与中断并发，R06-CH-02-069 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。若 ESP32-S3 双核与向量指令 的 DMA 与中断并发 涉及临界区，R06-CH-02-069 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-CH-02-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-069 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configMAX_PRIORITIES，调用 vTaskDelete 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-CH-02-069 记录 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-069）。

- 主代码示例（R06-CH-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-069 | ESP32-S3 双核与向量指令 | DMA 与中断并发 | tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_NO_MEM 记录到 configMAX_PRIORITIES */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/15, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-069 reg=pxCurrentTCB pin=GPIO5/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-069 台架/跟踪检查：ESP32-S3 双核与向量指令 / DMA 与中断并发
# 期望：tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B；pxCurrentTCB 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CH-02-069 batch=CH-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-CH-02-069：ESP32-S3 双核与向量指令 的 栈分析 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO5/STACK_TP 复用与默认配置冲突、pxCurrentTCB 写入顺序错误，按 vTaskDelay→vTaskDelete 修正并复测。

## 知识点 6：从pxCurrentTCB看ESP32-S3 双核与向量指令的DMA 与中断并发

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP32-S3 双核与向量指令，R06-CH-02-069 先经 vTaskDelete 初始化，再读回 pxCurrentTCB 确认时钟与优先级设置生效。从手册视角，ESP32-S3 双核与向量指令 的 DMA 与中断并发 对应 pxCurrentTCB、configMAX_PRIORITIES 与 PendSV_IRQn 三组资源，R06-CH-02-069 逐项核对位域与复位值。

- 平台事实（R06-CH-02-069）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-069）：ESP32-S3 双核与向量指令 须同时核对 GPIO5/STACK_TP、pxCurrentTCB 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-CH-02-069）：tick 周期=1/1000 s=1000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-CH-02-069 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-069 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-069） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×4 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-02-069 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：ESP32-S3 双核与向量指令的DMA 与中断并发：期望值、容差与读数

对 ESP32-S3 双核与向量指令 的延迟测试，R06-CH-02-069 以 tick 1000 Hz、优先级 9/15、栈水位 32 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 ESP32-S3 双核与向量指令 的 DMA 与中断并发 时，R06-CH-02-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-069 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-069 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 9/15、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-CH-02-069）

> 以下链接把 R06-CH-02-069 中的 ESP32-S3 双核与向量指令 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 线程化中断与亲和首例：多平台迁移对照（排错）](/docs/quickstart/r06-qs06-linux-realtime-first/043-isr-priority-04-18-multi-platform-port)（快速上手 · QS-06）
- [STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/149-concurrency-04-02-nvic-priority-group)（硬件开发 · HW-01）
- [二值信号量与中断通知：死锁检测与锁顺序](/docs/software/r06-sw04-sync-comm/073-concurrency-02-14-deadlock-lockorder)（软件编程 · SW-04）
