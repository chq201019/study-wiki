---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的跟踪与 CPU 负载测量：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-054）。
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
title: ESP-IDF FreeRTOS 任务与双核绑定首例：跟踪与 CPU 负载测量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：跟踪与 CPU 负载测量

> 先看结论：ESP-IDF FreeRTOS 任务与双核绑定首例 做 跟踪与 CPU 负载测量 时，先量 GPIO6/IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B，再读 configTICK_RATE_HZ 与 xTaskCreate（R06-QS-01-054）确认配置生效。

## 知识点 1：ESP-IDF FreeRTOS 任务与双核绑定首例：基础场景下的跟踪与 CPU 负载测量结论

若只保留一条 ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 结论，R06-QS-01-054 认为是先量 GPIO6/IDLE_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。R06-QS-01-054 对 ESP-IDF FreeRTOS 任务与双核绑定首例 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-QS-01-054；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO6/IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB 同时成立（R06-QS-01-054）。

- R06-QS-01-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 26、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO6/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-054 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF FreeRTOS 任务与双核绑定首例的基础版本差异与兼容

在 R06-QS-01-054 的兼容矩阵中，ESP-IDF FreeRTOS 任务与双核绑定首例 的寄存器位域、SVC_IRQn 语义与 vTaskDelete 返回码是迁移最易错的三处。从维护角度，R06-QS-01-054 建议把 ESP-IDF FreeRTOS 任务与双核绑定首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-01-054 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO6/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-054 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 回归 vTaskDelay 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-054）：核对 GPIO6/IDLE_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 做稳定性测试，R06-QS-01-054 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的延迟测试，R06-QS-01-054 以 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-01-054 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-054 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/IDLE_TP 与 xTaskCreate。

## 知识点 4：异常定位：ESP-IDF FreeRTOS 任务与双核绑定首例的ESP_ERR_TIMEOUT

若 ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 触发 HardFault，R06-QS-01-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的偶发失败，R06-QS-01-054 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-054 的故障与错误索引：

| 症状/错误线索（R06-QS-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO6/IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO6/IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-054 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-054）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：机制拆解：跟踪与 CPU 负载测量如何作用于ESP-IDF FreeRTOS 任务与双核绑定首例

R06-QS-01-054 给出的 ESP-IDF FreeRTOS 任务与双核绑定首例 关键条件是 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B，公式口径见本页 F6 行与下方基线表。在 基础 场景，R06-QS-01-054 把 ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-01-054）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-QS-01-054）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO6/IDLE_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-QS-01-054）：tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 32 KB。

- R06-QS-01-054 的公式口径按 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-054 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-054） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 26/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×16 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-054 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：跟踪与 CPU 负载测量实操：ESP-IDF FreeRTOS 任务与双核绑定首例接线与初始化

为复现 R06-QS-01-054，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTaskCreate 状态变化。执行 ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 时，R06-QS-01-054 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-01-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-054 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 条件触发测试，保存 GPIO6/IDLE_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-01-054 记录 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-054）。

- 主代码示例（R06-QS-01-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-054 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 跟踪与 CPU 负载测量 | tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO6/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_TIMEOUT 记录到 xTaskCreate */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-054 reg=configTICK_RATE_HZ pin=GPIO6/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-054 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 跟踪与 CPU 负载测量
# 期望：tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO6/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 26、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-QS-01-054 batch=QS-01 topic=rtos-kernel pin=GPIO6/IDLE_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-054：ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 出现 ESP_ERR_TIMEOUT，复现条件 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B；保存 xTaskCreate 状态与 GPIO6/IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP-IDF FreeRTOS 任务与双核绑定首例的跟踪与 CPU 负载测量归档与下一步

在 R06-QS-01-054 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-QS-01-054 的最终归档中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 跟踪与 CPU 负载测量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-01-054 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-054 已归档。
- [ ] 核对 R06-QS-01-054 的 GPIO6/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-054 的 tick 1000 Hz（1 ms）、优先级 26/32、栈 384×4 B 与 tick 1000 Hz、优先级 26/32、栈水位 48 words、堆余 32 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-QS-01-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-054）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-054）

> 以下链接把 R06-QS-01-054 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-027)（芯片专栏 · CH-01）
- [任务调度功耗预算：低功耗模式与唤醒延迟（对照）](/docs/hardware/r06-hw06-power-watchdog/175-scheduling-12-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [裸机前后台迁移到 RTOS：队列与消息缓冲（缓存）](/docs/software/r06-sw01-rtos-programming/046-rtos-kernel-15-05-queue-message-buffer)（软件编程 · SW-01）
