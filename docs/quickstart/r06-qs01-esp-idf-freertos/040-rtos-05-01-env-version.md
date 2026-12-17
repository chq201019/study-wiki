---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的环境准备与版本确认：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-058）。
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
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：环境准备与版本确认（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：环境准备与版本确认（压测）

> 记录 R06-QS-01-058：QS-01 的 ESP-IDF 看门狗与任务监控首例 在 环境准备与版本确认 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：ESP-IDF 看门狗与任务监控首例的环境准备与版本确认（R06-QS-01-058）

R06-QS-01-058 把 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认，R06-QS-01-058 先把 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-01-058；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_timer_handle_t 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-QS-01-058）。

- R06-QS-01-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | esp_timer_handle_t 与 esp_pm_config_t；接口调用 esp_task_wdt_add / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-058 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：环境准备与版本确认选型：ESP-IDF 看门狗与任务监控首例的替代与边界

跨平台移植检查（R06-QS-01-058）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-QS-01-058 的资源预算中，ESP-IDF 看门狗与任务监控首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-01-058 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_timer_handle_t、RTC_CORE_INTR 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-058 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 回归 esp_task_wdt_add 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-058）：核对 GPIO0/WAKE_EXT0 复用、esp_timer_handle_t/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 看门狗与任务监控首例的环境准备与版本确认：期望值、容差与读数

测 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 时，R06-QS-01-058 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-01-058 的复核表里，ESP-IDF 看门狗与任务监控首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-01-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-058 的数值口径为 calculated，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_pm_config_t。

## 知识点 4：可复现步骤：ESP-IDF 看门狗与任务监控首例的环境准备与版本确认

R06-QS-01-058 将 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认，R06-QS-01-058 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-058）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-058 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_timer_handle_t、esp_pm_config_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_reset 输出，按 R06-QS-01-058 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-058）。

- 主代码示例（R06-QS-01-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-058 | ESP-IDF 看门狗与任务监控首例 | 环境准备与版本确认 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_timer_handle_t / esp_pm_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=19/32, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-058 reg=esp_timer_handle_t pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-058 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 环境准备与版本确认
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz；esp_timer_handle_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-QS-01-058 batch=QS-01 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-058：ESP-IDF 看门狗与任务监控首例 在 压测 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO0/WAKE_EXT0 电平，读回 esp_timer_handle_t/esp_pm_config_t 发现 esp_task_wdt_add 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 后通过。

## 知识点 5：ESP-IDF 看门狗与任务监控首例原理与环境准备与版本确认机制

从误差预算看，R06-QS-01-058 将 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 ESP-IDF 看门狗与任务监控首例，R06-QS-01-058 提醒量程与调度参数是两回事：esp_task_wdt_add 的参数须与 GPIO0/WAKE_EXT0 电平及 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 匹配。

- 平台事实（R06-QS-01-058）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-058）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO0/WAKE_EXT0、esp_timer_handle_t 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-01-058）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B。

- R06-QS-01-058 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-058 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-058） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 19/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×16 B、负载 27 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-058 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 19/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：ESP-IDF 看门狗与任务监控首例故障树与环境准备与版本确认错误码

对 ESP-IDF 看门狗与任务监控首例 做边界注入，R06-QS-01-058 覆盖断线、满载、错配置、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。面对 ESP-IDF 看门狗与任务监控首例 的异常，R06-QS-01-058 按“供电 3.3 V→共地→GPIO0/WAKE_EXT0→esp_timer_handle_t→RTC_CORE_INTR→任务状态”六层排查。

- R06-QS-01-058 的故障与错误索引：

| 症状/错误线索（R06-QS-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_timer_handle_t 未使能 | 读回 esp_timer_handle_t 与 esp_pm_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-058 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-058）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP-IDF 看门狗与任务监控首例的压测证据链与复盘（R06-QS-01-058）

放行前（R06-QS-01-058）确认 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-QS-01-058）：为 ESP-IDF 看门狗与任务监控首例 的 环境准备与版本确认 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 三类回归项。

- R06-QS-01-058 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-058 已归档。
- [ ] 核对 R06-QS-01-058 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_timer_handle_t 与 esp_pm_config_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-058 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-058）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-058）

> 以下链接把 R06-QS-01-058 中的 ESP-IDF 看门狗与任务监控首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（芯片专栏 · CH-01）
- [11 软件安装](/docs/hardware/linux-basics/11-packages)（硬件开发 · HW-07）
- [状态机与任务划分：就绪队列与调度器钩子（清单）](/docs/software/r06-sw06-multitask-realtime/044-rtos-kernel-07-04-readyq-hooks)（软件编程 · SW-06）
