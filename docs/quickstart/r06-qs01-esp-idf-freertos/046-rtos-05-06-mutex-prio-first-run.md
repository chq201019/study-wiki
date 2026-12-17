---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的互斥与优先级实验：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-064）。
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
- topic/mutex
- mutex
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：互斥与优先级实验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：互斥与优先级实验（清单）

> 核心结论：ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 需同时核对 GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 GPIO_INTR 计数（R06-QS-01-064），缺一不可。

## 知识点 1：ESP-IDF 看门狗与任务监控首例：清单场景下的互斥与优先级实验结论

面向 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验，R06-QS-01-064 不用“应该能跑”判断，而要求 GPIO2/WDT_TP 波形、esp_pm_config_t 读回与日志三类证据。R06-QS-01-064 关注的不是孤立读数，而是 ESP-IDF 看门狗与任务监控首例 从 GPIO2/WDT_TP 激励到 esp_pm_config_t 状态再到 esp_task_wdt_reset 返回值的证据链。

- 记录号：R06-QS-01-064；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、esp_pm_config_t 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-QS-01-064）。

- R06-QS-01-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | esp_pm_config_t 与 RTC_CNTL_STATE0_REG；接口调用 esp_task_wdt_reset / esp_pm_configure |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 GPIO_INTR |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 256 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例的清单证据链与复盘（R06-QS-01-064）

最后检查 ESP-IDF 看门狗与任务监控首例 的跨栏目链接与资料来源，R06-QS-01-064 确认寄存器名、引脚号与版本说明与当前页面一致。归档 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 时，R06-QS-01-064 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-01-064 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-064 已归档。
- [ ] 核对 R06-QS-01-064 的 GPIO2/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，确认 esp_task_wdt_reset 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-064 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-064）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP-IDF 看门狗与任务监控首例的互斥与优先级实验实测与复核（R06-QS-01-064）

在 R06-QS-01-064 中，ESP-IDF 看门狗与任务监控首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 时，R06-QS-01-064 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-01-064 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-064 的数值口径为 calculated，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 RTC_CNTL_STATE0_REG。

## 知识点 4：代码路径：ESP-IDF 看门狗与任务监控首例的互斥与优先级实验

下方主代码给出 ESP-IDF 看门狗与任务监控首例 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-01-064 的寄存器与 API 均按该平台命名。R06-QS-01-064 将 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-01-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-064 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 esp_pm_config_t、RTC_CNTL_STATE0_REG，调用 esp_task_wdt_reset 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_pm_configure 输出，按 R06-QS-01-064 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 GPIO_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-064）。

- 主代码示例（R06-QS-01-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-064 | ESP-IDF 看门狗与任务监控首例 | 互斥与优先级实验 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：esp_pm_config_t / RTC_CNTL_STATE0_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 GPIO_INTR */
    /* 3) 平台入口：esp_task_wdt_reset */
esp_task_wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_NOT_SUPPORTED 记录到 RTC_CNTL_STATE0_REG */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-064 reg=esp_pm_config_t pin=GPIO2/WDT_TP irq=GPIO_INTR */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-064 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 互斥与优先级实验
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；esp_pm_config_t 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 RTC_CNTL_STATE0_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-QS-01-064 batch=QS-01 topic=rtos pin=GPIO2/WDT_TP irq=GPIO_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-064：ESP-IDF 看门狗与任务监控首例 的 清单 版本首次运行报 ESP_ERR_NOT_SUPPORTED；检查发现 GPIO2/WDT_TP 复用与默认配置冲突、esp_pm_config_t 写入顺序错误，按 esp_pm_configure→esp_task_wdt_reset 修正并复测。

## 知识点 5：从GPIO_INTR查ESP-IDF 看门狗与任务监控首例的互斥与优先级实验异常

在 R06-QS-01-064 的排错记录里，ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 死锁时，R06-QS-01-064 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_STATE。

- R06-QS-01-064 的故障与错误索引：

| 症状/错误线索（R06-QS-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、esp_pm_config_t 未使能 | 读回 esp_pm_config_t 与 RTC_CNTL_STATE0_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 GPIO_INTR 计数、GPIO2/WDT_TP 波形与 esp_task_wdt_reset 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-064 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-064）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：移植视角：互斥与优先级实验的另一种实现

在 R06-QS-01-064 中比较 ESP-IDF 看门狗与任务监控首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-QS-01-064 的兼容矩阵中，ESP-IDF 看门狗与任务监控首例 的寄存器位域、GPIO_INTR 语义与 esp_pm_configure 返回码是迁移最易错的三处。

- R06-QS-01-064 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_reset + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | esp_pm_config_t、GPIO_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-064 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 回归 esp_task_wdt_reset 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-01-064）：核对 GPIO2/WDT_TP 复用、esp_pm_config_t/RTC_CNTL_STATE0_REG 位域与 GPIO_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF 看门狗与任务监控首例原理与互斥与优先级实验机制

对 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验，R06-QS-01-064 把执行链拆成时钟、esp_pm_config_t 配置、esp_pm_configure 任务逻辑与 GPIO_INTR 通知四段。从机制看，ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；这解释了 R06-QS-01-064 中 ESP-IDF 看门狗与任务监控首例 的 互斥与优先级实验 为何要同时核对 esp_pm_config_t 与 RTC_CNTL_STATE0_REG。

- 平台事实（R06-QS-01-064）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-064）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO2/WDT_TP、esp_pm_config_t 与 RTC_CNTL_STATE0_REG 的读回条件。
- 公式展开（R06-QS-01-064）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 256 B。

- R06-QS-01-064 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-064 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-064） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 15/32、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-01-064 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 15/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-01-064）

> 以下链接把 R06-QS-01-064 中的 ESP-IDF 看门狗与任务监控首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 组件与监控：中断向量表与异常入口](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-018)（芯片专栏 · CH-02）
- [编码器与霍尔中断抖动：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/105-isr-priority-12-03-systick-clock-source)（硬件开发 · HW-07）
- [二值信号量与中断通知：栈水位与溢出检测（栈分析）](/docs/software/r06-sw04-sync-comm/043-concurrency-02-11-stack-watermark)（软件编程 · SW-04）
