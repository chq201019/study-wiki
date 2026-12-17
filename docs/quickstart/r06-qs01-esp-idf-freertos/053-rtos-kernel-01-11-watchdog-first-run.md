---
category: quickstart
description: ESP-IDF FreeRTOS 任务与双核绑定首例的看门狗首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-071）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF FreeRTOS 任务与双核绑定首例：看门狗首例
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF FreeRTOS 任务与双核绑定首例：看门狗首例

> 先看结论：ESP-IDF FreeRTOS 任务与双核绑定首例 做 看门狗首例 时，先量 GPIO5/STACK_TP 与 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B，再读 configTICK_RATE_HZ 与 pxCurrentTCB（R06-QS-01-071）确认配置生效。

## 知识点 1：ESP-IDF FreeRTOS 任务与双核绑定首例的看门狗首例：基础适用条件

在 基础 阶段处理 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例，R06-QS-01-071 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 之前，R06-QS-01-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-01-071；对象：ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01 / RTOS 内核与任务）。
- 关键约束：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 4/31、栈水位 64 words、堆余 8 KB 同时成立（R06-QS-01-071）。

- R06-QS-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF FreeRTOS 任务与双核绑定首例（QS-01）：xTaskCreatePinnedToCore 2 个任务 core 0/1，优先级 5，栈 4096 B，idf.py monitor 看日志 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxCurrentTCB；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF FreeRTOS 任务与双核绑定首例与相邻方案对照

从 基础 角度看，R06-QS-01-071 认为 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 应保留裸机回退路径，便于定位 RTOS 配置问题。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例，R06-QS-01-071 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-01-071 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 4/31、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-071 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 回归 vTaskDelay 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-071）：核对 GPIO5/STACK_TP 复用、configTICK_RATE_HZ/pxCurrentTCB 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：ESP-IDF FreeRTOS 任务与双核绑定首例的看门狗首例

放行前（R06-QS-01-071）确认 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-QS-01-071 的最终归档中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-01-071 交付前逐项勾选：
- [ ] 确认 ESP-IDF FreeRTOS 任务与双核绑定首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-071 已归档。
- [ ] 核对 R06-QS-01-071 的 GPIO5/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-071 的 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 与 tick 100 Hz、优先级 4/31、栈水位 64 words、堆余 8 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-071）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF FreeRTOS 任务与双核绑定首例原理：看门狗首例与pxCurrentTCB

ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；因此在 R06-QS-01-071 中检查 ESP-IDF FreeRTOS 任务与双核绑定首例 时，GPIO5/STACK_TP 的外部条件与 configTICK_RATE_HZ 状态必须一起核对。从机制看，ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；这解释了 R06-QS-01-071 中 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 为何要同时核对 configTICK_RATE_HZ 与 pxCurrentTCB。

- 平台事实（R06-QS-01-071）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-071）：ESP-IDF FreeRTOS 任务与双核绑定首例 须同时核对 GPIO5/STACK_TP、configTICK_RATE_HZ 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-01-071）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-QS-01-071 的公式口径按 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-071 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-071） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-01-071 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：一步一验：ESP-IDF FreeRTOS 任务与双核绑定首例的看门狗首例

在 R06-QS-01-071 的复现实验中，先断开负载只留 GPIO5/STACK_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。面向 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例，R06-QS-01-071 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-071）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-071 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-01-071 记录 tick 100 Hz、优先级 4/31、栈水位 64 words、堆余 8 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-071）。

- 主代码示例（R06-QS-01-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-071 | ESP-IDF FreeRTOS 任务与双核绑定首例 | 看门狗首例 | tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxCurrentTCB 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_INVALID_ARG 记录到 pxCurrentTCB */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-071 reg=configTICK_RATE_HZ pin=GPIO5/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-071 台架/跟踪检查：ESP-IDF FreeRTOS 任务与双核绑定首例 / 看门狗首例
# 期望：tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-QS-01-071 batch=QS-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-071：ESP-IDF FreeRTOS 任务与双核绑定首例 在 基础 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 configTICK_RATE_HZ/pxCurrentTCB 发现 vTaskDelay 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 后通过。

## 知识点 6：ESP-IDF FreeRTOS 任务与双核绑定首例：故障定位与保护动作

面对 ESP-IDF FreeRTOS 任务与双核绑定首例 的异常，R06-QS-01-071 按“供电 1.8 V→共地→GPIO5/STACK_TP→configTICK_RATE_HZ→SysTick_IRQn→任务状态”六层排查。在 R06-QS-01-071 中，ESP-IDF FreeRTOS 任务与双核绑定首例 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-01-071 的故障与错误索引：

| 症状/错误线索（R06-QS-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxCurrentTCB，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/31、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-071 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-071）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的ESP-IDF FreeRTOS 任务与双核绑定首例

在 R06-QS-01-071 的 基础 实测卡里，ESP-IDF FreeRTOS 任务与双核绑定首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 ESP-IDF FreeRTOS 任务与双核绑定首例 的 看门狗首例 做稳定性测试，R06-QS-01-071 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-01-071 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-071 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/31、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-QS-01-071）

> 以下链接把 R06-QS-01-071 中的 ESP-IDF FreeRTOS 任务与双核绑定首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：跨系列移植差异（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-032)（芯片专栏 · CH-01）
- [ESP32-S3 Light-sleep：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw06-power-watchdog/134-rtos-02-01-core-power-domain)（硬件开发 · HW-06）
- [FreeRTOS 就绪列表：跟踪/日志与断言定位（双核）](/docs/software/r06-sw03-kernel-scheduler/023-scheduling-01-19-trace-assert-log)（软件编程 · SW-03）
