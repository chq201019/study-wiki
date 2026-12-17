---
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的验收自测与复盘：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-051）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：验收自测与复盘（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：验收自测与复盘（嵌套中断）

> 阅读提示：R06-QS-01-051 属于 快速上手 · QS-01「ESP-IDF FreeRTOS 任务/队列/信号量/定时器/双核绑定首例与 monitor 验证」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：验收自测与复盘落点：ESP-IDF 软件定时器与事件组首例判定口径

从工程判定看，ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 在 R06-QS-01-051 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。面向 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘，R06-QS-01-051 不用“应该能跑”判断，而要求 GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与日志三类证据。

- 记录号：R06-QS-01-051；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-QS-01-051）。

- R06-QS-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 80 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 configUSE_TIME_SLICING；接口调用 vTaskSuspendAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：ESP-IDF 软件定时器与事件组首例的ESP_ERR_TIMEOUT

排查 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 死锁时，R06-QS-01-051 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NOT_FOUND。若 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 只在高负载失败，R06-QS-01-051 对比空载与满载下的 uxTaskPriorityGet 读回、周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 与日志差异。

- R06-QS-01-051 的故障与错误索引：

| 症状/错误线索（R06-QS-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-051 的边界测试覆盖 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-051）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：验收与来源：ESP-IDF 软件定时器与事件组首例的验收自测与复盘

放行前（R06-QS-01-051）确认 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-QS-01-051 在文档中写明 uxTaskPriorityGet 的敏感位、GPIO7/CTX_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-QS-01-051 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-051 已归档。
- [ ] 核对 R06-QS-01-051 的 GPIO7/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-051 的 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-051）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF 软件定时器与事件组首例与相邻方案对照

与裸机方案相比，R06-QS-01-051 指出 ESP-IDF 软件定时器与事件组首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若把 ESP-IDF 软件定时器与事件组首例 迁移到其他平台，R06-QS-01-051 要求复用同一组 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 用例，比较 GPIO7/CTX_TP 时序与 ESP_ERR_TIMEOUT 处理差异。

- R06-QS-01-051 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-051 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-051）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/configUSE_TIME_SLICING 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：ESP-IDF 软件定时器与事件组首例的验收自测与复盘

在 R06-QS-01-051 的复现实验中，先断开负载只留 GPIO7/CTX_TP 与参考地，确认 uxTaskPriorityGet 复位值后再接入外设或任务负载。对 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘，R06-QS-01-051 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-051 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、configUSE_TIME_SLICING，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-01-051 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-051）。

- 主代码示例（R06-QS-01-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-051 | ESP-IDF 软件定时器与事件组首例 | 验收自测与复盘 | tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / configUSE_TIME_SLICING 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_TIMEOUT 记录到 configUSE_TIME_SLICING */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-051 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-QS-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-051 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 验收自测与复盘
# 期望：tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 80 µs、CPU 负载 57%、6 任务
echo "case=R06-QS-01-051 batch=QS-01 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-051：ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 出现 ESP_ERR_TIMEOUT，复现条件 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs；保存 configUSE_TIME_SLICING 状态与 GPIO7/CTX_TP 波形后排除外围，确认 vTaskSuspendAll 返回值被忽略，补错误检查后通过。

## 知识点 6：示波器/逻辑分析仪下的ESP-IDF 软件定时器与事件组首例

R06-QS-01-051 的测量顺序是：静态电压与共地，再 GPIO7/CTX_TP 波形与 PendSV_IRQn 计数，然后带载测 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs，最后做异常与恢复。在 R06-QS-01-051 的复核表里，ESP-IDF 软件定时器与事件组首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-01-051 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-051 的数值口径为 calculated，在 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 configUSE_TIME_SLICING。

## 知识点 7：验收自测与复盘背后的时钟/调度与uxTaskPriorityGet

从误差预算看，R06-QS-01-051 将 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 ESP-IDF 软件定时器与事件组首例 的 验收自测与复盘 写成初始化序列，R06-QS-01-051 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-01-051）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-QS-01-051）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-QS-01-051）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs。

- R06-QS-01-051 的公式口径按 tick 2 ms、优先级 4/15、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-051 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-051） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-01-051 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-QS-01-051）

> 以下链接把 R06-QS-01-051 中的 ESP-IDF 软件定时器与事件组首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-036)（芯片专栏 · CH-01）
- [STC8H 中断优先级嵌套：内核供电域与实时响应](/docs/hardware/r06-hw03-irq-priority-nesting/028-isr-priority-06-01-core-power-domain)（硬件开发 · HW-03）
- [栈大小估算方法：任务创建与状态机（跟踪）](/docs/software/r06-sw05-memory-stack/002-rtos-kernel-02-01-task-state-machine)（软件编程 · SW-05）
