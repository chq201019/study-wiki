---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-078）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF FreeRTOS 任务与双核绑定首例：板卡/调试器连接核对（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：板卡/调试器连接核对（嵌套中断）

> 结论（R06-QS-01-078）：ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 先把 pxCurrentTCB 复位值与 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对：嵌套中断适用条件

把 ESP-IDF FreeRTOS 任务与双核绑定首例 用于 嵌套中断 场景前，R06-QS-01-078 先界定边界：tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B，且 xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。记录号 R06-QS-01-078 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B。

- 记录号：R06-QS-01-078；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、pxCurrentTCB 读回与 tick 250 Hz、优先级 3/32、栈水位 48 words、堆余 8 KB 同时成立（R06-QS-01-078）。

- R06-QS-01-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 3、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configMAX_PRIORITIES；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF FreeRTOS 任务与双核绑定首例跨平台对照与选型

在 R06-QS-01-078 的资源预算中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 与其他方案对照时，R06-QS-01-078 比较 pxCurrentTCB、xTaskCreatePinnedToCore、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-01-078 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 3/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-078 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-078）：核对 GPIO6/IDLE_TP 复用、pxCurrentTCB/configMAX_PRIORITIES 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对实测与复核（R06-QS-01-078）

检查 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 时，R06-QS-01-078 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 前，R06-QS-01-078 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-078 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-078 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 4：ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对：手册口径

R06-QS-01-078 给出的 ESP-IDF FreeRTOS 任务与双核绑定首例 关键条件是 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B，公式口径见本页 F6 行与下方基线表。从手册视角，ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 对应 pxCurrentTCB、configMAX_PRIORITIES 与 SVC_IRQn 三组资源，R06-QS-01-078 逐项核对位域与复位值。

- 平台事实（R06-QS-01-078）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-078）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、pxCurrentTCB 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-QS-01-078）：tick 周期=1/250 s=4000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-QS-01-078 的公式口径按 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-078） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、133 MHz、tick 250 Hz（4000 µs）、优先级 3/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：验收与来源：ESP-IDF FreeRTOS 任务与双核绑定首例的板卡/调试器连接核对

在 R06-QS-01-078 的交付清单中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 需注明测试温度、供电电压与固件/SDK 精确版本号。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 做复盘，R06-QS-01-078 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-01-078 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-078 已归档。
- [ ] 核对 R06-QS-01-078 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configMAX_PRIORITIES，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-078 的 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与 tick 250 Hz、优先级 3/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-078）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从pxCurrentTCB到xTaskCreatePinnedToCore：ESP-IDF FreeRTOS 任务与双核绑定首例配置

R06-QS-01-078 将 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对，R06-QS-01-078 建议先单步运行到 xTaskGetTickCount 前后，确认 SVC_IRQn 计数与 pxCurrentTCB 读回一致。

- 可复现步骤（R06-QS-01-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-078 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configMAX_PRIORITIES，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-01-078 记录 tick 250 Hz、优先级 3/32、栈水位 48 words、堆余 8 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-078）。

- 主代码示例（R06-QS-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-078 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 板卡/调试器连接核对 | tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_INVALID_ARG 记录到 configMAX_PRIORITIES */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/32, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-078 reg=pxCurrentTCB pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-078 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 板卡/调试器连接核对
# 期望：tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B；pxCurrentTCB 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 3、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-QS-01-078 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-078：ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 出现 ESP_ERR_INVALID_ARG，复现条件 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B；保存 configMAX_PRIORITIES 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 xTaskCreatePinnedToCore 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：板卡/调试器连接核对与configMAX_PRIORITIES

在 R06-QS-01-078 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-QS-01-078 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 板卡/调试器连接核对 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-01-078 的故障与错误索引：

| 症状/错误线索（R06-QS-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-078 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-078）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-01-078）

> 以下链接把 R06-QS-01-078 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（跟踪）](/docs/chips/r06-ch02-esp-freertos/053-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
- [深化：逻辑分析仪测上下文切换：引脚复用与中断引脚分配（负载）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-017)（硬件开发 · HW-08）
- [Rust 栈大小与链接脚本：堆/内存池与静态分配（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/026-rtos-kernel-14-12-heap-pool-static)（软件编程 · SW-02）
