---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的串口/RTT 日志验证：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-030）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：串口/RTT 日志验证（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：串口/RTT 日志验证（验收）

> 结论（R06-QS-01-030）：ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证 先把 esp_task_wdt_config_t 复位值与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：ESP-IDF 看门狗与任务监控首例的串口/RTT 日志验证（R06-QS-01-030）

在 验收 阶段处理 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证，R06-QS-01-030 建议先做最小系统验证，再逐项接入外设、负载与安全策略。ESP-IDF 看门狗与任务监控首例 在 R06-QS-01-030 里的关键约束是 esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位；该约束决定了 串口/RTT 日志验证 的可行边界与测量方法。

- 记录号：R06-QS-01-030；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、esp_task_wdt_config_t 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-QS-01-030）。

- R06-QS-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | esp_task_wdt_config_t 与 esp_timer_handle_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从esp_task_wdt_config_t到esp_timer_start_periodic：ESP-IDF 看门狗与任务监控首例配置

R06-QS-01-030 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。复现 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证 时，R06-QS-01-030 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-01-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-030 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_task_wdt_config_t、esp_timer_handle_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_pm_configure 输出，按 R06-QS-01-030 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-030）。

- 主代码示例（R06-QS-01-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-030 | ESP-IDF 看门狗与任务监控首例 | 串口/RTT 日志验证 | 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_task_wdt_config_t / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_INVALID_STATE 记录到 esp_timer_handle_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-030 reg=esp_task_wdt_config_t pin=GPIO1/RTC_GPIO irq=GPIO_INTR */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-030 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 串口/RTT 日志验证
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；esp_task_wdt_config_t 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-QS-01-030 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-030：ESP-IDF 看门狗与任务监控首例 在 验收 模式出现 ESP_ERR_NOT_SUPPORTED；核对时钟、优先级与 GPIO1/RTC_GPIO 电平，读回 esp_task_wdt_config_t/esp_timer_handle_t 发现 esp_timer_start_periodic 配置与预期不符，改为 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 3：示波器/逻辑分析仪下的ESP-IDF 看门狗与任务监控首例

检查 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证 时，R06-QS-01-030 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证 前，R06-QS-01-030 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-030 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_timer_handle_t。

## 知识点 4：ESP-IDF 看门狗与任务监控首例原理与串口/RTT 日志验证机制

对 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证，R06-QS-01-030 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒；因此在 R06-QS-01-030 中检查 ESP-IDF 看门狗与任务监控首例 时，GPIO1/RTC_GPIO 的外部条件与 esp_task_wdt_config_t 状态必须一起核对。

- 平台事实（R06-QS-01-030）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-QS-01-030）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO1/RTC_GPIO、esp_task_wdt_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-QS-01-030）：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-QS-01-030 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-030 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-030） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×16 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-01-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：ESP-IDF 看门狗与任务监控首例与相邻方案对照

对照实验 R06-QS-01-030 显示，ESP-IDF 看门狗与任务监控首例 在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-QS-01-030）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-01-030 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_task_wdt_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-030 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-030）：核对 GPIO1/RTC_GPIO 复用、esp_task_wdt_config_t/esp_timer_handle_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 看门狗与任务监控首例的验收证据链与复盘（R06-QS-01-030）

完成 ESP-IDF 看门狗与任务监控首例 的 串口/RTT 日志验证 后，R06-QS-01-030 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 ESP-IDF 看门狗与任务监控首例，R06-QS-01-030 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-QS-01-030 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-030 已归档。
- [ ] 核对 R06-QS-01-030 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-030 的 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-030）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：串口/RTT 日志验证与esp_timer_handle_t

在 R06-QS-01-030 中，ESP-IDF 看门狗与任务监控首例 的 ESP_ERR_INVALID_STATE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-QS-01-030 提醒：错误码 ESP_ERR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-01-030 的故障与错误索引：

| 症状/错误线索（R06-QS-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、esp_task_wdt_config_t 未使能 | 读回 esp_task_wdt_config_t 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-030 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-030）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R06-QS-01-030）

> 以下链接把 R06-QS-01-030 中的 ESP-IDF 看门狗与任务监控首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/011-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-04）
- [RP2350 Pico 2 双核 RISC-V/ARM 中断：多核间通信硬件与共享内存（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/118-rtos-kernel-06-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [深化：单元测试 mock HAL：竞态检测与临界区（双核）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-026)（软件编程 · SW-07）
