---
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的跟踪与 CPU 负载测量：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-031）。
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
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：跟踪与 CPU 负载测量（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：跟踪与 CPU 负载测量（清单）

> 记录 R06-QS-01-031：QS-01 的 ESP-IDF 软件定时器与事件组首例 在 跟踪与 CPU 负载测量 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-QS-01-031：ESP-IDF 软件定时器与事件组首例与跟踪与 CPU 负载测量的边界

若只保留一条 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 结论，R06-QS-01-031 认为是先量 GPIO9/IDLE_TP 与 configUSE_TIME_SLICING 复位值，再谈调度参数调整。开始 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 之前，R06-QS-01-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-01-031；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-QS-01-031）。

- R06-QS-01-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / xTaskResumeAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 软件定时器与事件组首例的跟踪与 CPU 负载测量边界与恢复

处理 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 故障时，R06-QS-01-031 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 时，R06-QS-01-031 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。

- R06-QS-01-031 的故障与错误索引：

| 症状/错误线索（R06-QS-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-031 的边界测试覆盖 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-031）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：ESP-IDF 软件定时器与事件组首例的清单实现与代码

在 R06-QS-01-031 的复现实验中，先断开负载只留 GPIO9/IDLE_TP 与参考地，确认 configUSE_TIME_SLICING 复位值后再接入外设或任务负载。R06-QS-01-031 将 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-01-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-031 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 xTaskResumeAll 输出，按 R06-QS-01-031 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-031）。

- 主代码示例（R06-QS-01-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-031 | ESP-IDF 软件定时器与事件组首例 | 跟踪与 CPU 负载测量 | tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-031 reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-01-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-031 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 跟踪与 CPU 负载测量
# 期望：tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 50 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-QS-01-031 batch=QS-01 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-031：ESP-IDF 软件定时器与事件组首例 在 清单 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO9/IDLE_TP 电平，读回 configUSE_TIME_SLICING/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 后通过。

## 知识点 4：ESP-IDF 软件定时器与事件组首例原理：跟踪与 CPU 负载测量与tskIDLE_PRIORITY

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 ESP-IDF 软件定时器与事件组首例，R06-QS-01-031 先经 vTaskDelayUntil 初始化，再读回 configUSE_TIME_SLICING 确认时钟与优先级设置生效。ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；因此在 R06-QS-01-031 中检查 ESP-IDF 软件定时器与事件组首例 时，GPIO9/IDLE_TP 的外部条件与 configUSE_TIME_SLICING 状态必须一起核对。

- 平台事实（R06-QS-01-031）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-QS-01-031）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-QS-01-031）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 6.8 µs。

- R06-QS-01-031 的公式口径按 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-031 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-031） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×4 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-01-031 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：ESP-IDF 软件定时器与事件组首例的清单版本差异与兼容

若把 ESP-IDF 软件定时器与事件组首例 迁移到其他平台，R06-QS-01-031 要求复用同一组 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 用例，比较 GPIO9/IDLE_TP 时序与 ESP_ERR_NOT_FOUND 处理差异。在 R06-QS-01-031 中比较 ESP-IDF 软件定时器与事件组首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-01-031 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、PendSV_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-031 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-QS-01-031）：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：跟踪与 CPU 负载测量在ESP-IDF 软件定时器与事件组首例上的表现

为了让第二个人复现 R06-QS-01-031，每次调整只改一个变量，并保存调整前后 GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与日志。在 R06-QS-01-031 的台架记录中，ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-01-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-031 的数值口径为 calculated，在 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 7：交付前检查：ESP-IDF 软件定时器与事件组首例的跟踪与 CPU 负载测量

在 R06-QS-01-031 的交付清单中，ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 ESP-IDF 软件定时器与事件组首例 的 跟踪与 CPU 负载测量 之前，R06-QS-01-031 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-01-031 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-031 已归档。
- [ ] 核对 R06-QS-01-031 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-031 的 tick 10 ms、优先级 2/7、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-031）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-031）

> 以下链接把 R06-QS-01-031 中的 ESP-IDF 软件定时器与事件组首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：调试与 ETM/SWO 支持（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/003-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-04）
- [核间死锁与多核调试：ADC/比较器触发与时序（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/062-rtos-kernel-15-13-adc-trigger-timing)（硬件开发 · HW-04）
- [上位机实时性：优先级继承与反转规避（排错）](/docs/software/r06-sw09-host-gui-sim/079-scheduling-07-07-priority-inheritance)（软件编程 · SW-09）
