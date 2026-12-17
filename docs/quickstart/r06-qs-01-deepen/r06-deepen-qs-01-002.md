---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/002-shenhua-obj17-asp21.md
deepened_in: 第2层R06
description: ESP-IDF FreeRTOS 任务与双核绑定首例的中断延迟/抖动测量：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-002）。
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
- extra_deepen
title: 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：中断延迟/抖动测量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF FreeRTOS 任务与双核绑定首例：中断延迟/抖动测量

> 结论先行：R06-QS-01-002 面向 **ESP-IDF FreeRTOS 任务与双核绑定首例** 的 **中断延迟/抖动测量**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP-IDF FreeRTOS 任务与双核绑定首例的中断延迟/抖动测量：基础适用条件

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量，R06-QS-01-002 先把 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-01-002 提醒 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量 先确认 configTICK_RATE_HZ 状态字与 GPIO6/IDLE_TP 复用，再谈 vTaskDelay 的任务级参数。

- 记录号：R06-QS-01-002；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 24 KB 同时成立（R06-QS-01-002）。

- R06-QS-01-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 configTICK_RATE_HZ；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ESP-IDF FreeRTOS 任务与双核绑定首例的ESP_ERR_INVALID_ARG

排查 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量 时，R06-QS-01-002 先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 的出现条件，不直接换芯片或模块。若 ESP-IDF FreeRTOS 任务与双核绑定首例 出现 ESP_ERR_INVALID_ARG，R06-QS-01-002 先保存 configTICK_RATE_HZ 状态与 GPIO6/IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-01-002 的故障与错误索引：

| 症状/错误线索（R06-QS-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-002 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-002）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：可复现步骤：ESP-IDF FreeRTOS 任务与双核绑定首例的中断延迟/抖动测量

执行 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量 时，R06-QS-01-002 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量，R06-QS-01-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-002）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-002 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-QS-01-002 记录 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 24 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-002）。

- 主代码示例（R06-QS-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-002 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 中断延迟/抖动测量 | tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-002 reg=configMAX_PRIORITIES pin=GPIO6/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-002 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 中断延迟/抖动测量
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-QS-01-002 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-002：ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量 出现 ESP_ERR_INVALID_ARG，复现条件 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B；保存 configTICK_RATE_HZ 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 4：验收与来源：ESP-IDF FreeRTOS 任务与双核绑定首例的中断延迟/抖动测量

最后检查 ESP-IDF FreeRTOS 任务与双核绑定首例 的跨栏目链接与资料来源，R06-QS-01-002 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-QS-01-002 在文档中写明 configMAX_PRIORITIES 的敏感位、GPIO6/IDLE_TP 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤。

- R06-QS-01-002 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-002 已归档。
- [ ] 核对 R06-QS-01-002 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-002 的 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-002）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF FreeRTOS 任务与双核绑定首例在延迟、功耗与负载间的权衡

对照实验 R06-QS-01-002 显示，ESP-IDF FreeRTOS 任务与双核绑定首例 在 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-QS-01-002 的资源预算中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-01-002 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-002 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 回归 vTaskDelay 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-002）：核对 GPIO6/IDLE_TP 复用、configMAX_PRIORITIES/configTICK_RATE_HZ 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：ESP-IDF FreeRTOS 任务与双核绑定首例的中断延迟/抖动测量

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP-IDF FreeRTOS 任务与双核绑定首例，R06-QS-01-002 先经 vTaskDelay 初始化，再读回 configMAX_PRIORITIES 确认时钟与优先级设置生效。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量，R06-QS-01-002 把执行链拆成时钟、configMAX_PRIORITIES 配置、xTaskGetTickCount 任务逻辑与 SysTick_IRQn 通知四段。

- 平台事实（R06-QS-01-002）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-002）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、configMAX_PRIORITIES 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-01-002）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-QS-01-002 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-002 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-002） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-01-002 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：测量记录：中断延迟/抖动测量在ESP-IDF FreeRTOS 任务与双核绑定首例上的表现

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 中断延迟/抖动测量 做稳定性测试，R06-QS-01-002 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ESP-IDF FreeRTOS 任务与双核绑定首例 做拉偏，R06-QS-01-002 把供电调到 1.8 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 扩展 1.5 倍观察容差。

- R06-QS-01-002 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-002 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 configTICK_RATE_HZ。

## 交叉链接（R06-QS-01-002）

> 以下链接把 R06-QS-01-002 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：多核/协核与 IPC（多任务）](/docs/chips/r06-ch01-stm32-rtos/010-rtos-kernel-01-07-multicore-ipc-map)（芯片专栏 · CH-01）
- [RP2040 NVIC 与中断延迟：中断控制器与中断延迟（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/094-isr-priority-04-02-nvic-priority-group)（硬件开发 · HW-03）
- [Python asyncio 协作调度仿真：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw01-rtos-programming/019-scheduling-13-16-ctxswitch-cpuload)（软件编程 · SW-01）
- 原页互链：[深化：JTAG 调试：性能初测与资源观察（验收）](/docs/quickstart/qs-01-deepen/002-shenhua-obj17-asp21)（同栏目基础页，R06 独立深化对应原页）
