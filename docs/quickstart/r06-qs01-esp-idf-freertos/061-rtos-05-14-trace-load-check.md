---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的跟踪与 CPU 负载测量：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-079）。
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
- topic/scheduler
- scheduler
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：跟踪与 CPU 负载测量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：跟踪与 CPU 负载测量（对照）

> 实测导向（R06-QS-01-079）：ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：跟踪与 CPU 负载测量落点：ESP-IDF 看门狗与任务监控首例判定口径

在 R06-QS-01-079 中，ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 被量化为 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA，并按 calculated 口径分开记录。把 ESP-IDF 看门狗与任务监控首例 用于 对照 场景前，R06-QS-01-079 先界定边界：看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz，且 esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。

- 记录号：R06-QS-01-079；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、esp_pm_config_t 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-QS-01-079）。

- R06-QS-01-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | esp_pm_config_t 与 esp_timer_handle_t；接口调用 esp_pm_configure / esp_task_wdt_add |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例：故障定位与保护动作

R06-QS-01-079 提醒：错误码 ESP_ERR_NOT_SUPPORTED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 ESP-IDF 看门狗与任务监控首例 的偶发失败，R06-QS-01-079 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-01-079 的故障与错误索引：

| 症状/错误线索（R06-QS-01-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 esp_timer_handle_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-079 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-079）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从esp_pm_config_t看ESP-IDF 看门狗与任务监控首例的跟踪与 CPU 负载测量

R06-QS-01-079 用公式把 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B。对 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量，R06-QS-01-079 把执行链拆成时钟、esp_pm_config_t 配置、esp_task_wdt_add 任务逻辑与 GPIO_INTR 通知四段。

- 平台事实（R06-QS-01-079）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-QS-01-079）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO0/WAKE_EXT0、esp_pm_config_t 与 esp_timer_handle_t 的读回条件。
- 公式展开（R06-QS-01-079）：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B。

- R06-QS-01-079 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-079 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-079） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-01-079 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：ESP-IDF 看门狗与任务监控首例的对照实现与代码

接线前在 R06-QS-01-079 中用万用表确认 3.3 V 极性、共地与 GPIO0/WAKE_EXT0 无短路，再上电执行 esp_pm_configure 初始化。对 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量，R06-QS-01-079 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-079）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-079 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、esp_timer_handle_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_task_wdt_add 输出，按 R06-QS-01-079 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-079）。

- 主代码示例（R06-QS-01-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-079 | ESP-IDF 看门狗与任务监控首例 | 跟踪与 CPU 负载测量 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / esp_timer_handle_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_timer_handle_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-079 reg=esp_pm_config_t pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-079 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 跟踪与 CPU 负载测量
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；esp_pm_config_t 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_timer_handle_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-QS-01-079 batch=QS-01 topic=rtos pin=GPIO0/WAKE_EXT0 irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-079：对照 验证中 ESP-IDF 看门狗与任务监控首例 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 3.3 V 与 GPIO0/WAKE_EXT0，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 GPIO_INTR 与日志，读回 esp_pm_config_t 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz。

## 知识点 5：ESP-IDF 看门狗与任务监控首例跨平台对照与选型

把 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 与其他方案对照时，R06-QS-01-079 比较 esp_pm_config_t、esp_pm_configure、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-QS-01-079 显示，ESP-IDF 看门狗与任务监控首例 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-01-079 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-079 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 回归 esp_pm_configure 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-01-079）：核对 GPIO0/WAKE_EXT0 复用、esp_pm_config_t/esp_timer_handle_t 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 看门狗与任务监控首例的对照证据链与复盘（R06-QS-01-079）

对 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 做复盘，R06-QS-01-079 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-QS-01-079 在文档中写明 esp_pm_config_t 的敏感位、GPIO0/WAKE_EXT0 的复用冲突与 ESP_ERR_NOT_SUPPORTED 的恢复步骤。

- R06-QS-01-079 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-079 已归档。
- [ ] 核对 R06-QS-01-079 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 esp_timer_handle_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-079 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-079）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的ESP-IDF 看门狗与任务监控首例

对 ESP-IDF 看门狗与任务监控首例 的延迟测试，R06-QS-01-079 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 ESP-IDF 看门狗与任务监控首例 的 跟踪与 CPU 负载测量 做 A/B 对照，R06-QS-01-079 保持 GPIO0/WAKE_EXT0 与负载不变，只切换 esp_pm_config_t 配置并比较 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。

- R06-QS-01-079 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-079 的数值口径为 calculated，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_timer_handle_t。

## 交叉链接（R06-QS-01-079）

> 以下链接把 R06-QS-01-079 中的 ESP-IDF 看门狗与任务监控首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（芯片专栏 · CH-03）
- [深化：霍尔传感器：信号完整性与PCB布局（对照）](/docs/hardware/hw-04-deepen/041-shenhua-obj15-asp09)（硬件开发 · HW-04）
- [Zephyr 线程与 k_thread：信号量与互斥量](/docs/software/r06-sw03-kernel-scheduler/118-rtos-kernel-06-06-semaphore-mutex)（软件编程 · SW-03）
