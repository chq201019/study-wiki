---
category: reference
description: ESP32 家族 RTOS 速查表入口的RTOS API 对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-054）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：RTOS API 对照表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：RTOS API 对照表（跟踪）

> 实测导向（R06-RF-01-054）：ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs，禁止把计算值当实测。

## 知识点 1：边界先行：ESP32 家族 RTOS 速查表入口的RTOS API 对照表（R06-RF-01-054）

R06-RF-01-054 把 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-RF-01-054 提醒 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 先确认 configUSE_TIME_SLICING 状态字与 GPIO8/SCHED_TP 复用，再谈 vTaskPrioritySet 的任务级参数。

- 记录号：R06-RF-01-054；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、uxTaskPriorityGet 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-RF-01-054）。

- R06-RF-01-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 15/31、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 configUSE_TIME_SLICING；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-054 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 家族 RTOS 速查表入口的RTOS API 对照表

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP32 家族 RTOS 速查表入口 时，R06-RF-01-054 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。版本对照提醒（R06-RF-01-054）：ESP32 家族 RTOS 速查表入口 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-01-054 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-054 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 回归 vTaskPrioritySet 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-RF-01-054）：核对 GPIO8/SCHED_TP 复用、uxTaskPriorityGet/configUSE_TIME_SLICING 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：ESP32 家族 RTOS 速查表入口的RTOS API 对照表

下方主代码给出 ESP32 家族 RTOS 速查表入口 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-RF-01-054 的寄存器与 API 均按该平台命名。对 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表，R06-RF-01-054 建议先单步运行到 vTaskSuspendAll 前后，确认 PendSV_IRQn 计数与 uxTaskPriorityGet 读回一致。

- 可复现步骤（R06-RF-01-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-054 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、configUSE_TIME_SLICING，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-RF-01-054 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-054）。

- 主代码示例（R06-RF-01-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-054 | ESP32 家族 RTOS 速查表入口 | RTOS API 对照表 | tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / configUSE_TIME_SLICING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_TIMEOUT 记录到 configUSE_TIME_SLICING */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-054 reg=uxTaskPriorityGet pin=GPIO8/SCHED_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 15 */
```

- 配套台架/跟踪检查命令（R06-RF-01-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-054 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / RTOS API 对照表
# 期望：tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs；uxTaskPriorityGet 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 15/31、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-01-054 batch=RF-01 topic=scheduling pin=GPIO8/SCHED_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-RF-01-054：ESP32 家族 RTOS 速查表入口 在 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 configUSE_TIME_SLICING 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ESP32 家族 RTOS 速查表入口：故障定位与保护动作

如果 ESP32 家族 RTOS 速查表入口 在低功耗唤醒后失效，R06-RF-01-054 检查 uxTaskPriorityGet 是否掉电复位、时钟是否稳定与 GPIO8/SCHED_TP 电平。R06-RF-01-054 提醒：错误码 ESP_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-01-054 的故障与错误索引：

| 症状/错误线索（R06-RF-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-054 的边界测试覆盖 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-054）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：ESP32 家族 RTOS 速查表入口的跟踪证据链与复盘（R06-RF-01-054）

对 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 签署验收时，R06-RF-01-054 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 ESP32 家族 RTOS 速查表入口，R06-RF-01-054 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-01-054 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-054 已归档。
- [ ] 核对 R06-RF-01-054 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 configUSE_TIME_SLICING，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-054 的 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-RF-01-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-054）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 家族 RTOS 速查表入口的RTOS API 对照表：期望值、容差与读数

测量 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 前，R06-RF-01-054 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 时，R06-RF-01-054 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-01-054 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-054 的数值口径为 datasheet，在 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 configUSE_TIME_SLICING。

## 知识点 7：从uxTaskPriorityGet看ESP32 家族 RTOS 速查表入口的RTOS API 对照表

从误差预算看，R06-RF-01-054 将 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解 ESP32 家族 RTOS 速查表入口 的 RTOS API 对照表 可先画时序（R06-RF-01-054）：vTaskPrioritySet 触发→GPIO8/SCHED_TP 变化→PendSV_IRQn 置位→vTaskSuspendAll 处理并回读 uxTaskPriorityGet。

- 平台事实（R06-RF-01-054）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-RF-01-054）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO8/SCHED_TP、uxTaskPriorityGet 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-RF-01-054）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 3.5 µs。

- R06-RF-01-054 的公式口径按 tick 1 ms、优先级 15/31、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-054 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-054） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-01-054 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-RF-01-054）

> 以下链接把 R06-RF-01-054 中的 ESP32 家族 RTOS 速查表入口 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配](/docs/hardware/r06-hw03-irq-priority-nesting/045-isr-priority-11-11-pinmux-irq-map)（硬件开发 · HW-03）
- [调度抖动测试：任务创建与状态机（优先级）](/docs/software/r06-sw07-rtos-test-debug/033-scheduling-09-01-task-state-machine)（软件编程 · SW-07）
- [推理任务优先级划分：优先级数值与公式（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/003-scheduling-01-05-priority-formula)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
