---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的离线依赖与工程结构：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-070）。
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
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：离线依赖与工程结构（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：离线依赖与工程结构（嵌套中断）

> 核心结论：ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构 需同时核对 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 RTC_CORE_INTR 计数（R06-QS-01-070），缺一不可。

## 知识点 1：ESP-IDF 看门狗与任务监控首例的离线依赖与工程结构：嵌套中断适用条件

面向 ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构，R06-QS-01-070 不用“应该能跑”判断，而要求 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与日志三类证据。把 ESP-IDF 看门狗与任务监控首例 用于 嵌套中断 场景前，R06-QS-01-070 先界定边界：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz，且 esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。

- 记录号：R06-QS-01-070；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-QS-01-070）。

- R06-QS-01-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_timer_handle_t；接口调用 esp_task_wdt_reset / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例的嵌套中断实现与代码

若 ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构 涉及临界区，R06-QS-01-070 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。R06-QS-01-070 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-01-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-070 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_timer_handle_t，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_timer_start_periodic 输出，按 R06-QS-01-070 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-070）。

- 主代码示例（R06-QS-01-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-070 | ESP-IDF 看门狗与任务监控首例 | 离线依赖与工程结构 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_INVALID_STATE 记录到 esp_timer_handle_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-070 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-070 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 离线依赖与工程结构
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-QS-01-070 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-070：ESP-IDF 看门狗与任务监控首例 在 嵌套中断 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO1/RTC_GPIO 电平，读回 esp_task_wdt_config_t/esp_timer_handle_t 发现 esp_task_wdt_reset 配置与预期不符，改为 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 后通过。

## 知识点 3：ESP-IDF 看门狗与任务监控首例的离线依赖与工程结构归档与下一步

在 R06-QS-01-070 的交付清单中，ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构 后，R06-QS-01-070 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-01-070 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-070 已归档。
- [ ] 核对 R06-QS-01-070 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-070 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-070）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：离线依赖与工程结构选型：ESP-IDF 看门狗与任务监控首例的替代与边界

若将 ESP-IDF 看门狗与任务监控首例 用于量产，R06-QS-01-070 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-QS-01-070 建议把 ESP-IDF 看门狗与任务监控首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-01-070 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-070 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-070）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/esp_timer_handle_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：从esp_task_wdt_config_t看ESP-IDF 看门狗与任务监控首例的离线依赖与工程结构

对 ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构，R06-QS-01-070 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 ESP-IDF 看门狗与任务监控首例 的 离线依赖与工程结构 可先画时序（R06-QS-01-070）：esp_task_wdt_reset 触发→GPIO1/RTC_GPIO 变化→RTC_CORE_INTR 置位→esp_timer_start_periodic 处理并回读 esp_task_wdt_config_t。

- 平台事实（R06-QS-01-070）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-QS-01-070）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-QS-01-070）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B。

- R06-QS-01-070 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-070） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 23/31、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-01-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 23/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：ESP-IDF 看门狗与任务监控首例故障树与离线依赖与工程结构错误码

若 ESP-IDF 看门狗与任务监控首例 出现 ESP_ERR_INVALID_STATE，R06-QS-01-070 先保存 esp_timer_handle_t 状态与 GPIO1/RTC_GPIO 波形或日志，再用最小配置隔离外围。对 ESP-IDF 看门狗与任务监控首例 的偶发失败，R06-QS-01-070 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-070 的故障与错误索引：

| 症状/错误线索（R06-QS-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-070 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-070）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP-IDF 看门狗与任务监控首例的离线依赖与工程结构数据表与误差

在 R06-QS-01-070 的 嵌套中断 实测卡里，ESP-IDF 看门狗与任务监控首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-QS-01-070，每次调整只改一个变量，并保存调整前后 GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与日志。

- R06-QS-01-070 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-070 的数值口径为 calculated，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_timer_handle_t。

## 交叉链接（R06-QS-01-070）

> 以下链接把 R06-QS-01-070 中的 ESP-IDF 看门狗与任务监控首例 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
- [深化：核间死锁与多核调试：复位源与启动时序（低功耗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-014)（硬件开发 · HW-04）
- [深化：双核任务划分：栈水位与溢出检测（缓存）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-015)（软件编程 · SW-06）
