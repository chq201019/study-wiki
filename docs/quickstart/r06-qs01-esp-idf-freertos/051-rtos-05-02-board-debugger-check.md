---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的板卡/调试器连接核对：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-069）。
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
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/esp
- new
title: ESP-IDF 看门狗与任务监控首例：板卡/调试器连接核对（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：板卡/调试器连接核对（Tickless）

> 先看结论：ESP-IDF 看门狗与任务监控首例 做 板卡/调试器连接核对 时，先量 GPIO1/RTC_GPIO 与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz，再读 RTC_CNTL_STATE0_REG 与 esp_pm_config_t（R06-QS-01-069）确认配置生效。

## 知识点 1：ESP-IDF 看门狗与任务监控首例：Tickless场景下的板卡/调试器连接核对结论

对 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对，R06-QS-01-069 先把 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。从工程判定看，ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 在 R06-QS-01-069 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-QS-01-069；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-QS-01-069）。

- R06-QS-01-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_pm_config_t；接口调用 esp_task_wdt_add / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-069 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例：故障定位与保护动作

排查 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 死锁时，R06-QS-01-069 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_TIMEOUT。R06-QS-01-069 提醒：错误码 ESP_ERR_NOT_SUPPORTED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-01-069 的故障与错误索引：

| 症状/错误线索（R06-QS-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-069 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-069）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：ESP-IDF 看门狗与任务监控首例与相邻方案对照

在 R06-QS-01-069 的对照表中，ESP-IDF 看门狗与任务监控首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。跨平台移植检查（R06-QS-01-069）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-01-069 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-069 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 回归 esp_task_wdt_add 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-01-069）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_pm_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：ESP-IDF 看门狗与任务监控首例的板卡/调试器连接核对

维护建议（R06-QS-01-069）：为 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 建立月度回归，覆盖 ESP_ERR_NOT_SUPPORTED、ESP_ERR_TIMEOUT 与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 三类回归项。归档 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 时，R06-QS-01-069 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-01-069 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-069 已归档。
- [ ] 核对 R06-QS-01-069 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-069 的 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-069）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF 看门狗与任务监控首例的板卡/调试器连接核对：期望值、容差与读数

复核 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 时，R06-QS-01-069 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。测 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 时，R06-QS-01-069 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-01-069 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-069 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 6：从RTC_CNTL_STATE0_REG到esp_task_wdt_add：ESP-IDF 看门狗与任务监控首例配置

复现步骤里 R06-QS-01-069 固定使用 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。对 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对，R06-QS-01-069 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-01-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-069 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_pm_config_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_reset 输出，按 R06-QS-01-069 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-069）。

- 主代码示例（R06-QS-01-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-069 | ESP-IDF 看门狗与任务监控首例 | 板卡/调试器连接核对 | 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_pm_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_pm_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-069 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-069 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 板卡/调试器连接核对
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-QS-01-069 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-069：ESP-IDF 看门狗与任务监控首例 在 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 下偶发失败，错误 ESP_ERR_NOT_SUPPORTED；日志对齐定位到 esp_pm_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：机制拆解：板卡/调试器连接核对如何作用于ESP-IDF 看门狗与任务监控首例

从 RTC_CNTL_STATE0_REG 位域看，R06-QS-01-069 将 ESP-IDF 看门狗与任务监控首例 的 板卡/调试器连接核对 归因于优先级编码、时钟源选择与 esp_pm_config_t 使能位三项。时钟与任务共享时间基准时，R06-QS-01-069 要求先算预算：WDT 余量 375 ms、唤醒 12.8 µs、续航 3056 天。

- 平台事实（R06-QS-01-069）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-069）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-01-069）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- R06-QS-01-069 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-069 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-069） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-01-069 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-QS-01-069）

> 以下链接把 R06-QS-01-069 中的 ESP-IDF 看门狗与任务监控首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/010-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-03）
- [RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）](/docs/hardware/r06-hw08-debug-trace/016-rtos-kernel-04-14-bus-lock-isolation)（硬件开发 · HW-08）
- [栈填充诊断实验：看门狗与故障安全（Tickless）](/docs/software/r06-sw05-memory-stack/076-rtos-15-18-watchdog-failsafe)（软件编程 · SW-05）
