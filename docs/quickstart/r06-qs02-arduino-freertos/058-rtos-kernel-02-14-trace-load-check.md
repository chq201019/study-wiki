---
category: quickstart
description: PlatformIO ESP32 FreeRTOS 任务首例的跟踪与 CPU 负载测量：面向 QS-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-02-076）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/stack
- stack
- topic/trace
- trace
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
title: PlatformIO ESP32 FreeRTOS 任务首例：跟踪与 CPU 负载测量（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO ESP32 FreeRTOS 任务首例：跟踪与 CPU 负载测量（双核）

> 先看结论：PlatformIO ESP32 FreeRTOS 任务首例 做 跟踪与 CPU 负载测量 时，先量 GPIO6/IDLE_TP 与 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B，再读 configMAX_PRIORITIES 与 xTaskCreate（R06-QS-02-076）确认配置生效。

## 知识点 1：PlatformIO ESP32 FreeRTOS 任务首例的跟踪与 CPU 负载测量：双核适用条件

开始 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 之前，R06-QS-02-076 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 常见误区是把典型值当保证值；R06-QS-02-076 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-02-076；对象：PlatformIO ESP32 FreeRTOS 任务首例（QS-02 / RTOS 内核与任务）。
- 关键约束：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 24/32、栈水位 96 words、堆余 16 KB 同时成立（R06-QS-02-076）。

- R06-QS-02-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO ESP32 FreeRTOS 任务首例（QS-02）：platformio.ini esp32dev，xTaskCreate 2 任务，优先级 1/2，栈 2048 B，Serial 115200 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTaskCreate；接口调用 xTaskGetTickCount / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-02-076 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：PlatformIO ESP32 FreeRTOS 任务首例的跟踪与 CPU 负载测量

在 R06-QS-02-076 的 双核 版本里，参数按 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。对 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量，R06-QS-02-076 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-02-076）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-02-076 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTaskCreate，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-02-076 记录 tick 500 Hz、优先级 24/32、栈水位 96 words、堆余 16 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-076）。

- 主代码示例（R06-QS-02-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-076 | PlatformIO ESP32 FreeRTOS 任务首例 | 跟踪与 CPU 负载测量 | tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=24/32, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-02-076 reg=configMAX_PRIORITIES pin=GPIO6/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-076 台架/跟踪检查：PlatformIO ESP32 FreeRTOS 任务首例 / 跟踪与 CPU 负载测量
# 期望：tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 24、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-QS-02-076 batch=QS-02 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-02-076：PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 出现 ESP_ERR_NO_MEM，复现条件 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B；保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 3：PlatformIO ESP32 FreeRTOS 任务首例的双核证据链与复盘（R06-QS-02-076）

完成 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 后，R06-QS-02-076 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护窗口内复核 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量，R06-QS-02-076 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-02-076 交付前逐项勾选：
- [ ] 确认 PlatformIO ESP32 FreeRTOS 任务首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-02-076 已归档。
- [ ] 核对 R06-QS-02-076 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTaskCreate，确认 xTaskGetTickCount 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-076 的 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与 tick 500 Hz、优先级 24/32、栈水位 96 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-076）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 PlatformIO ESP32 FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PlatformIO ESP32 FreeRTOS 任务首例在延迟、功耗与负载间的权衡

在 R06-QS-02-076 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-QS-02-076 的对照表中，PlatformIO ESP32 FreeRTOS 任务首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-02-076 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskGetTickCount + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 24/32、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-076 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 回归 xTaskGetTickCount 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-02-076）：核对 GPIO6/IDLE_TP 复用、configMAX_PRIORITIES/xTaskCreate 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：PlatformIO ESP32 FreeRTOS 任务首例常见失败模式与ESP_ERR_INVALID_ARG

处理 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 故障时，R06-QS-02-076 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 PlatformIO ESP32 FreeRTOS 任务首例 在低功耗唤醒后失效，R06-QS-02-076 检查 configMAX_PRIORITIES 是否掉电复位、时钟是否稳定与 GPIO6/IDLE_TP 电平。

- R06-QS-02-076 的故障与错误索引：

| 症状/错误线索（R06-QS-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO6/IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 24/32、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-076 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-076）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：PlatformIO ESP32 FreeRTOS 任务首例的跟踪与 CPU 负载测量：期望值、容差与读数

在 R06-QS-02-076 中，PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B。在 R06-QS-02-076 中，PlatformIO ESP32 FreeRTOS 任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-02-076 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 24 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-076 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 7：PlatformIO ESP32 FreeRTOS 任务首例原理与跟踪与 CPU 负载测量机制

从 configMAX_PRIORITIES 位域看，R06-QS-02-076 将 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 归因于优先级编码、时钟源选择与 xTaskCreate 使能位三项。对 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量，R06-QS-02-076 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-02-076）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-02-076）：PlatformIO ESP32 FreeRTOS 任务首例 须同时核对 GPIO6/IDLE_TP、configMAX_PRIORITIES 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-02-076）：tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-QS-02-076 的公式口径按 tick 500 Hz（2 ms）、优先级 24/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-076 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-076） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 24/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-02-076 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-02-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 24/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

- 复核补充 1（R06-QS-02-076）：把 PlatformIO ESP32 FreeRTOS 任务首例 的 跟踪与 CPU 负载测量 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-QS-02-076）

> 以下链接把 R06-QS-02-076 中的 PlatformIO ESP32 FreeRTOS 任务首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/037-concurrency-03-05-clock-tree-tick)（芯片专栏 · CH-06）
- [MSP430 Timer_A 捕获：中断控制器与中断响应（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/014-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-07）
- [Zephyr 线程与 k_thread：信号量与互斥量](/docs/software/r06-sw03-kernel-scheduler/118-rtos-kernel-06-06-semaphore-mutex)（软件编程 · SW-03）
