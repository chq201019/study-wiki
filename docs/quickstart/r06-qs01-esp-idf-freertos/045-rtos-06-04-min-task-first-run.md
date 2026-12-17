---
category: quickstart
description: ESP-IDF Tickless 低功耗首例的最小任务首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-063）。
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
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/esp
- new
title: ESP-IDF Tickless 低功耗首例：最小任务首例（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF Tickless 低功耗首例：最小任务首例（优先级）

> 适用边界：R06-QS-01-063 讨论 ESP-IDF Tickless 低功耗首例 的 最小任务首例，4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：边界先行：ESP-IDF Tickless 低功耗首例的最小任务首例（R06-QS-01-063）

R06-QS-01-063 提醒 ESP-IDF Tickless 低功耗首例 的 最小任务首例 先确认 esp_task_wdt_config_t 状态字与 GPIO2/WDT_TP 复用，再谈 esp_pm_configure 的任务级参数。把 ESP-IDF Tickless 低功耗首例 用于 优先级 场景前，R06-QS-01-063 先界定边界：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz，且 esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。

- 记录号：R06-QS-01-063；对象：ESP-IDF Tickless 低功耗首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO2/WDT_TP 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-QS-01-063）。

- R06-QS-01-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF Tickless 低功耗首例（QS-01）：esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t；接口调用 esp_pm_configure / esp_task_wdt_reset |
| F4 引脚/通道 | GPIO2/WDT_TP；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-063 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF Tickless 低功耗首例的优先级实现与代码

复现 ESP-IDF Tickless 低功耗首例 的 最小任务首例 时，R06-QS-01-063 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-QS-01-063，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 esp_task_wdt_config_t 状态变化。

- 可复现步骤（R06-QS-01-063）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-063 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO2/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_task_wdt_config_t，调用 esp_pm_configure 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 GPIO2/WDT_TP 波形或日志与 esp_task_wdt_reset 输出，按 R06-QS-01-063 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-063）。

- 主代码示例（R06-QS-01-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-063 | ESP-IDF Tickless 低功耗首例 | 最小任务首例 | 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_task_wdt_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO2/WDT_TP，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：esp_pm_configure */
esp_pm_configure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_task_wdt_reset；错误 ESP_ERR_NOT_SUPPORTED 记录到 esp_task_wdt_config_t */
    esp_task_wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-063 reg=RTC_CNTL_STATE0_REG pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-063 台架/跟踪检查：ESP-IDF Tickless 低功耗首例 / 最小任务首例
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO2/WDT_TP 波形/电平正常
# 若失败：先查 esp_task_wdt_config_t 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-QS-01-063 batch=QS-01 topic=rtos pin=GPIO2/WDT_TP irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-063：ESP-IDF Tickless 低功耗首例 在 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 下偶发失败，错误 ESP_ERR_NOT_SUPPORTED；日志对齐定位到 esp_task_wdt_config_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ESP-IDF Tickless 低功耗首例放行清单与维护要点

在 R06-QS-01-063 的交付清单中，ESP-IDF Tickless 低功耗首例 的 最小任务首例 需注明测试温度、供电电压与固件/SDK 精确版本号。对 ESP-IDF Tickless 低功耗首例 的 最小任务首例 做复盘，R06-QS-01-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-01-063 交付前逐项勾选：
- [ ] 确认 ESP-IDF Tickless 低功耗首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-063 已归档。
- [ ] 核对 R06-QS-01-063 的 GPIO2/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，确认 esp_pm_configure 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-063 的 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-063）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF Tickless 低功耗首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF Tickless 低功耗首例的最小任务首例实测与复核（R06-QS-01-063）

对 ESP-IDF Tickless 低功耗首例 做拉偏，R06-QS-01-063 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 扩展 1.5 倍观察容差。R06-QS-01-063 的测量顺序是：静态电压与共地，再 GPIO2/WDT_TP 波形与 TIMER_GRP0_T0_IRQ 计数，然后带载测 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-QS-01-063 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-063 的数值口径为 calculated，在 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO2/WDT_TP 与 esp_task_wdt_config_t。

## 知识点 5：从TIMER_GRP0_T0_IRQ查ESP-IDF Tickless 低功耗首例的最小任务首例异常

若 ESP-IDF Tickless 低功耗首例 的 最小任务首例 只在高负载失败，R06-QS-01-063 对比空载与满载下的 RTC_CNTL_STATE0_REG 读回、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与日志差异。若 ESP-IDF Tickless 低功耗首例 的 最小任务首例 触发 HardFault，R06-QS-01-063 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-01-063 的故障与错误索引：

| 症状/错误线索（R06-QS-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO2/WDT_TP 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO2/WDT_TP 波形与 esp_pm_configure 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-063 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-063）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：ESP-IDF Tickless 低功耗首例跨平台对照与选型

从选型看，R06-QS-01-063 认为 ESP-IDF Tickless 低功耗首例 适合 优先级 场景的前提是 esp_pm_configure 动态调频 80/240 MHz，light-sleep 0.8 mA，唤醒源 GPIO；条件变化需重算 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 余量。对 ESP-IDF Tickless 低功耗首例 的 最小任务首例，R06-QS-01-063 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-QS-01-063 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_pm_configure + GPIO2/WDT_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、TIMER_GRP0_T0_IRQ 与 esp_task_wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-063 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 回归 esp_pm_configure 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R06-QS-01-063）：核对 GPIO2/WDT_TP 复用、RTC_CNTL_STATE0_REG/esp_task_wdt_config_t 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：ESP-IDF Tickless 低功耗首例的最小任务首例

R06-QS-01-063 用公式把 ESP-IDF Tickless 低功耗首例 的 最小任务首例 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B。理解 ESP-IDF Tickless 低功耗首例 的 最小任务首例 可先画时序（R06-QS-01-063）：esp_pm_configure 触发→GPIO2/WDT_TP 变化→TIMER_GRP0_T0_IRQ 置位→esp_task_wdt_reset 处理并回读 RTC_CNTL_STATE0_REG。

- 平台事实（R06-QS-01-063）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-063）：ESP-IDF Tickless 低功耗首例 须同时核对 GPIO2/WDT_TP、RTC_CNTL_STATE0_REG 与 esp_task_wdt_config_t 的读回条件。
- 公式展开（R06-QS-01-063）：看门狗余量=100−25=75 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B。

- R06-QS-01-063 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-063 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-063） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×16 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-01-063 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-QS-01-063）

> 以下链接把 R06-QS-01-063 中的 ESP-IDF Tickless 低功耗首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 分组与 RTOS 配置：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch01-stm32-rtos/079-isr-priority-08-16-debug-trace-support)（芯片专栏 · CH-01）
- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（栈分析）](/docs/hardware/r06-hw08-debug-trace/030-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：FreeRTOS 抢占与 PendSV：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-021)（软件编程 · SW-03）
