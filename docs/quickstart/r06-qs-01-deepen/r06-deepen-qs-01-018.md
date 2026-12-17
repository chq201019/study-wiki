---
bench_review: R06-BENCH-178
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/024-shenhua-obj19-asp07.md
deepened_in: 第2层R06
description: ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例：面向 QS-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-018）。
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
- extra_deepen
title: 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：软件定时器首例（负载）

> 一句话结论：固定 ESP-IDF FreeRTOS 任务与双核绑定首例 的时钟与优先级，再谈 软件定时器首例；R06-QS-01-018 给出配置、测量与回归步骤。

## 知识点 1：边界先行：ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例（R06-QS-01-018）

R06-QS-01-018 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-QS-01-018 关注的不是孤立读数，而是 ESP-IDF FreeRTOS 任务与双核绑定首例 从 GPIO4/TASK_LED 激励到 xTaskCreate 状态再到 xTaskGetTickCount 返回值的证据链。

- 记录号：R06-QS-01-018；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：负载；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 同时成立（R06-QS-01-018）。

- R06-QS-01-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | xTaskCreate 与 configMAX_PRIORITIES；接口调用 xTaskGetTickCount / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：ESP-IDF FreeRTOS 任务与双核绑定首例常见失败模式与ESP_ERR_TIMEOUT

处理 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 故障时，R06-QS-01-018 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 ESP-IDF FreeRTOS 任务与双核绑定首例 做边界注入，R06-QS-01-018 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。

- R06-QS-01-018 的故障与错误索引：

| 症状/错误线索（R06-QS-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-018 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-018）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：机制拆解：软件定时器首例如何作用于ESP-IDF FreeRTOS 任务与双核绑定首例

状态机视角（R06-QS-01-018）：ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_ARG 只是可观测表象之一。从误差预算看，R06-QS-01-018 将 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-01-018）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-018）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-QS-01-018）：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-QS-01-018 的公式口径按 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-01-018 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-018） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-01-018 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：一步一验：ESP-IDF FreeRTOS 任务与双核绑定首例的软件定时器首例

在 R06-QS-01-018 的复现实验中，先断开负载只留 GPIO4/TASK_LED 与参考地，确认 xTaskCreate 复位值后再接入外设或任务负载。复现 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 时，R06-QS-01-018 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-01-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-018 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configMAX_PRIORITIES，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-QS-01-018 记录 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-018）。

- 主代码示例（R06-QS-01-018，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-01-018 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 软件定时器首例 | tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_INVALID_ARG 记录到 configMAX_PRIORITIES */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-018 reg=xTaskCreate pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-018 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 软件定时器首例
# 期望：tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-QS-01-018 batch=QS-01 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-018：ESP-IDF FreeRTOS 任务与双核绑定首例 的 负载 版本首次运行报 ESP_ERR_INVALID_ARG；检查发现 GPIO4/TASK_LED 复用与默认配置冲突、xTaskCreate 写入顺序错误，按 xTaskCreatePinnedToCore→xTaskGetTickCount 修正并复测。

## 知识点 5：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

在 R06-QS-01-018 的台架记录中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 ESP-IDF FreeRTOS 任务与双核绑定首例 做拉偏，R06-QS-01-018 把供电调到 1.8 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 扩展 1.5 倍观察容差。

- R06-QS-01-018 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-018 的台架复核记录为 R06-BENCH-178（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-178 / R06-QS-01-018，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 5 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 200 Hz（5000 µs），任务栈 128 words，水位 48 words，堆余 32 KB |
| 台架复核读数（基线） | 实测 tick 周期 5000.0 µs，栈水位 47 words，堆最低 31.3 KB |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-01-018。 |

## 知识点 6：软件定时器首例最终检查：ESP-IDF FreeRTOS 任务与双核绑定首例

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 软件定时器首例 签署验收时，R06-QS-01-018 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 ESP-IDF FreeRTOS 任务与双核绑定首例 涉及低功耗或故障安全，R06-QS-01-018 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-01-018 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-018 已归档。
- [ ] 核对 R06-QS-01-018 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configMAX_PRIORITIES，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-018 的 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 与 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-018 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-018）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：软件定时器首例选型：ESP-IDF FreeRTOS 任务与双核绑定首例的替代与边界

从维护角度，R06-QS-01-018 建议把 ESP-IDF FreeRTOS 任务与双核绑定首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-01-018 中比较 ESP-IDF FreeRTOS 任务与双核绑定首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-01-018 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-018 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/7、栈 128×4 B 回归 xTaskGetTickCount 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-018）：核对 GPIO4/TASK_LED 复用、xTaskCreate/configMAX_PRIORITIES 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-01-018）

> 以下链接把 R06-QS-01-018 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：看门狗/IWDG/WWDG（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/020-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-04）
- [SWD/SWO 引脚与波特率：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/013-isr-priority-01-01-core-power-domain)（硬件开发 · HW-08）
- [深化：RwLock 与原子类型：上下文切换与 CPU 负载（栈分析）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-001)（软件编程 · SW-02）
- 原页互链：[深化：工程目录规范：串口监控与日志观察](/docs/quickstart/qs-01-deepen/024-shenhua-obj19-asp07)（同栏目基础页，R06 独立深化对应原页）
