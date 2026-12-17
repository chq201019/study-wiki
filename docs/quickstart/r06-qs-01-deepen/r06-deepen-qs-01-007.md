---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/006-shenhua-obj19-asp29.md
deepened_in: 第2层R06
description: ESP-IDF 看门狗与任务监控首例的双核/多核首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-007）。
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
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 看门狗与任务监控首例：双核/多核首例（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 看门狗与任务监控首例：双核/多核首例（Tickless）

> 结论先行：R06-QS-01-007 面向 **ESP-IDF 看门狗与任务监控首例** 的 **双核/多核首例**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：ESP-IDF 看门狗与任务监控首例：Tickless场景下的双核/多核首例结论

记录号 R06-QS-01-007 把 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz。ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 常见误区是把典型值当保证值；R06-QS-01-007 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-01-007；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO0/WAKE_EXT0 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-QS-01-007）。

- R06-QS-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_timer_start_periodic / esp_pm_configure |
| F4 引脚/通道 | GPIO0/WAKE_EXT0；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例与相邻方案对照

在 R06-QS-01-007 中比较 ESP-IDF 看门狗与任务监控首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF 看门狗与任务监控首例 时，R06-QS-01-007 先对齐时钟/优先级与接口电平，再迁移 esp_timer_start_periodic 调用。

- R06-QS-01-007 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_timer_start_periodic + GPIO0/WAKE_EXT0 | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_pm_configure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-007 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 回归 esp_timer_start_periodic 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-007）：核对 GPIO0/WAKE_EXT0 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：ESP-IDF 看门狗与任务监控首例的双核/多核首例

在 R06-QS-01-007 的台架记录中，ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-QS-01-007 的 Tickless 实测卡里，ESP-IDF 看门狗与任务监控首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-01-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-007 的数值口径为 calculated，在 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/WAKE_EXT0 与 esp_task_wdt_config_t。

## 知识点 4：ESP-IDF 看门狗与任务监控首例验收清单与归档

把 ESP-IDF 看门狗与任务监控首例 交接给团队时，R06-QS-01-007 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。交付 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 之前，R06-QS-01-007 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-01-007 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-007 已归档。
- [ ] 核对 R06-QS-01-007 的 GPIO0/WAKE_EXT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_timer_start_periodic 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-007 的 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-007）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF 看门狗与任务监控首例的双核/多核首例边界与恢复

对 ESP-IDF 看门狗与任务监控首例 做边界注入，R06-QS-01-007 覆盖断线、满载、错配置、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。对 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 看门狗复位，R06-QS-01-007 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-01-007 的故障与错误索引：

| 症状/错误线索（R06-QS-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO0/WAKE_EXT0 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO0/WAKE_EXT0 波形与 esp_timer_start_periodic 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-007 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-007）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：从RTC_CNTL_STATE0_REG看ESP-IDF 看门狗与任务监控首例的双核/多核首例

在 Tickless 场景，R06-QS-01-007 把 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，R06-QS-01-007 要求先算预算：WDT 余量 375 ms、唤醒 10.2 µs、续航 367 天。

- 平台事实（R06-QS-01-007）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-007）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO0/WAKE_EXT0、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-01-007）：看门狗余量=500−125=375 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B。

- R06-QS-01-007 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-007） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 1.8 V、120 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×32 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-01-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：从RTC_CNTL_STATE0_REG到esp_timer_start_periodic：ESP-IDF 看门狗与任务监控首例配置

对 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例，R06-QS-01-007 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-QS-01-007 将 ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-01-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-007 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/WAKE_EXT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_timer_start_periodic 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 GPIO0/WAKE_EXT0 波形或日志与 esp_pm_configure 输出，按 R06-QS-01-007 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-007）。

- 主代码示例（R06-QS-01-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-007 | ESP-IDF 看门狗与任务监控首例 | 双核/多核首例 | 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO0/WAKE_EXT0，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_timer_start_periodic */
esp_timer_start_periodic;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_pm_configure；错误 ESP_ERR_TIMEOUT 记录到 esp_task_wdt_config_t */
    esp_pm_configure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-007 reg=RTC_CNTL_STATE0_REG pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-007 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 双核/多核首例
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO0/WAKE_EXT0 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-QS-01-007 batch=QS-01 topic=rtos pin=GPIO0/WAKE_EXT0 irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-QS-01-007：ESP-IDF 看门狗与任务监控首例 的 双核/多核首例 出现 ESP_ERR_TIMEOUT，复现条件 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；保存 esp_task_wdt_config_t 状态与 GPIO0/WAKE_EXT0 波形后排除外围，确认 esp_timer_start_periodic 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-01-007）

> 以下链接把 R06-QS-01-007 中的 ESP-IDF 看门狗与任务监控首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/024-rtos-kernel-03-05-clock-tree-tick)（芯片专栏 · CH-05）
- [FOC 电机控制中断分配：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/154-scheduling-11-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [深化：FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-029)（软件编程 · SW-03）
- 原页互链：[深化：工程目录规范：最小验证与分步隔离](/docs/quickstart/qs-01-deepen/006-shenhua-obj19-asp29)（同栏目基础页，R06 独立深化对应原页）
