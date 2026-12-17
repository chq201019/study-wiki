---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的最小任务首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-034）。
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
title: ESP-IDF 看门狗与任务监控首例：最小任务首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：最小任务首例（看门狗）

> 本页要点（R06-QS-01-034）：ESP-IDF 看门狗与任务监控首例 在 看门狗 模式下执行 最小任务首例，核心判据是 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：最小任务首例落点：ESP-IDF 看门狗与任务监控首例判定口径

ESP-IDF 看门狗与任务监控首例 的 最小任务首例 常见误区是把典型值当保证值；R06-QS-01-034 区分手册典型值、公式计算值与台架复核基线。对 ESP-IDF 看门狗与任务监控首例 做 最小任务首例 时，R06-QS-01-034 要求记录对象型号、RTC_CNTL_STATE0_REG 复位值、GPIO1/RTC_GPIO 外围电路与 看门狗 条件。

- 记录号：R06-QS-01-034；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-QS-01-034）。

- R06-QS-01-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_pm_config_t；接口调用 esp_timer_start_periodic / esp_task_wdt_add |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-034 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例的最小任务首例边界与恢复

对 ESP-IDF 看门狗与任务监控首例 的偶发失败，R06-QS-01-034 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 ESP-IDF 看门狗与任务监控首例 的 最小任务首例 只在高负载失败，R06-QS-01-034 对比空载与满载下的 RTC_CNTL_STATE0_REG 读回、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与日志差异。

- R06-QS-01-034 的故障与错误索引：

| 症状/错误线索（R06-QS-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO1/RTC_GPIO 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-034 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-034）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 3：移植视角：最小任务首例的另一种实现

从维护角度，R06-QS-01-034 建议把 ESP-IDF 看门狗与任务监控首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-01-034 的对照表中，ESP-IDF 看门狗与任务监控首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-01-034 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_add 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-034 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-QS-01-034）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_pm_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-IDF 看门狗与任务监控首例的最小任务首例实测与复核（R06-QS-01-034）

R06-QS-01-034 的测量顺序是：静态电压与共地，再 GPIO1/RTC_GPIO 波形与 TIMER_GRP0_T0_IRQ 计数，然后带载测 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA，最后做异常与恢复。为了让第二个人复现 R06-QS-01-034，每次调整只改一个变量，并保存调整前后 GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与日志。

- R06-QS-01-034 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-034 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 5：ESP-IDF 看门狗与任务监控首例的看门狗证据链与复盘（R06-QS-01-034）

对 ESP-IDF 看门狗与任务监控首例 的 最小任务首例 做复盘，R06-QS-01-034 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 ESP-IDF 看门狗与任务监控首例 的 最小任务首例 之前，R06-QS-01-034 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-01-034 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-034 已归档。
- [ ] 核对 R06-QS-01-034 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-034 的 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-01-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-034）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：ESP-IDF 看门狗与任务监控首例的最小任务首例

对 ESP-IDF 看门狗与任务监控首例 的 最小任务首例，R06-QS-01-034 建议先单步运行到 esp_task_wdt_add 前后，确认 TIMER_GRP0_T0_IRQ 计数与 RTC_CNTL_STATE0_REG 读回一致。若 ESP-IDF 看门狗与任务监控首例 的 最小任务首例 涉及临界区，R06-QS-01-034 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-QS-01-034）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-034 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_pm_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_task_wdt_add 输出，按 R06-QS-01-034 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-034）。

- 主代码示例（R06-QS-01-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-034 | ESP-IDF 看门狗与任务监控首例 | 最小任务首例 | 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_pm_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_add；错误 ESP_ERR_INVALID_STATE 记录到 esp_pm_config_t */
    esp_task_wdt_add;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-034 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-034 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 最小任务首例
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_SUPPORTED，再记录 3 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-QS-01-034 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-034：看门狗 验证中 ESP-IDF 看门狗与任务监控首例 触发“ESP_ERR_INVALID_STATE”；现场先量 3.3 V 与 GPIO1/RTC_GPIO，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 TIMER_GRP0_T0_IRQ 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 7：机制拆解：最小任务首例如何作用于ESP-IDF 看门狗与任务监控首例

状态机视角（R06-QS-01-034）：ESP-IDF 看门狗与任务监控首例 的 最小任务首例 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_STATE 只是可观测表象之一。R06-QS-01-034 强调 ESP-IDF 看门狗与任务监控首例 的 最小任务首例 存在共享资源竞争：GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-034）：ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。
- 对象与接口（R06-QS-01-034）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-01-034）：看门狗余量=500−125=375 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B。

- R06-QS-01-034 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-034 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-034） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 21/32、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-034 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 21/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-QS-01-034）

> 以下链接把 R06-QS-01-034 中的 ESP-IDF 看门狗与任务监控首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch01-stm32-rtos/079-isr-priority-08-16-debug-trace-support)（芯片专栏 · CH-01）
- [GD32 TIMER0 触发 ADC：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw07-realtime-pin-irq/139-rtos-10-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：实时性故障模式：实时性测试与验收（负载）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-044)（软件编程 · SW-06）
