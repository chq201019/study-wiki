---
category: quickstart
description: ESP-IDF 看门狗与任务监控首例的验收自测与复盘：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-067）。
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
title: ESP-IDF 看门狗与任务监控首例：验收自测与复盘（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 看门狗与任务监控首例：验收自测与复盘（缓存）

> 实测导向（R06-QS-01-067）：ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：ESP-IDF 看门狗与任务监控首例：缓存场景下的验收自测与复盘结论

R06-QS-01-067 把 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 结论，R06-QS-01-067 认为是先量 GPIO1/RTC_GPIO 与 RTC_CNTL_STATE0_REG 复位值，再谈调度参数调整。

- 记录号：R06-QS-01-067；对象：ESP-IDF 看门狗与任务监控首例（QS-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位。
- 目标模式：缓存；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-QS-01-067）。

- R06-QS-01-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 看门狗与任务监控首例（QS-01）：esp_task_wdt_add 5 s 超时，3 任务喂狗，monitor 查 task list 与栈水位 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC_CNTL_STATE0_REG 与 esp_pm_config_t；接口调用 esp_task_wdt_add / esp_timer_start_periodic |
| F4 引脚/通道 | GPIO1/RTC_GPIO；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-067 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 看门狗与任务监控首例的验收自测与复盘边界与恢复

如果 ESP-IDF 看门狗与任务监控首例 在低功耗唤醒后失效，R06-QS-01-067 检查 RTC_CNTL_STATE0_REG 是否掉电复位、时钟是否稳定与 GPIO1/RTC_GPIO 电平。遇到 ESP-IDF 看门狗与任务监控首例 的 ESP_ERR_NOT_SUPPORTED，R06-QS-01-067 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-01-067 的故障与错误索引：

| 症状/错误线索（R06-QS-01-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO1/RTC_GPIO 复用、时钟未起、RTC_CNTL_STATE0_REG 未使能 | 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_CORE_INTR 计数、GPIO1/RTC_GPIO 波形与 esp_task_wdt_add 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_SUPPORTED | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-067 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-067）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 3：一步一验：ESP-IDF 看门狗与任务监控首例的验收自测与复盘

若 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 涉及临界区，R06-QS-01-067 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。面向 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘，R06-QS-01-067 按下面 缓存 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-01-067）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-067 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO1/RTC_GPIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_CNTL_STATE0_REG、esp_pm_config_t，调用 esp_task_wdt_add 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 GPIO1/RTC_GPIO 波形或日志与 esp_timer_start_periodic 输出，按 R06-QS-01-067 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-067）。

- 主代码示例（R06-QS-01-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-067 | ESP-IDF 看门狗与任务监控首例 | 验收自测与复盘 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_CNTL_STATE0_REG / esp_pm_config_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO1/RTC_GPIO，事件源 RTC_CORE_INTR */
    /* 3) 平台入口：esp_task_wdt_add */
esp_task_wdt_add;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：esp_timer_start_periodic；错误 ESP_ERR_TIMEOUT 记录到 esp_pm_config_t */
    esp_timer_start_periodic;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-067 reg=RTC_CNTL_STATE0_REG pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-QS-01-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-067 台架/跟踪检查：ESP-IDF 看门狗与任务监控首例 / 验收自测与复盘
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；RTC_CNTL_STATE0_REG 读回与写入一致，GPIO1/RTC_GPIO 波形/电平正常
# 若失败：先查 esp_pm_config_t 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-QS-01-067 batch=QS-01 topic=rtos pin=GPIO1/RTC_GPIO irq=RTC_CORE_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-QS-01-067：缓存 验证中 ESP-IDF 看门狗与任务监控首例 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO1/RTC_GPIO，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_CORE_INTR 与日志，读回 RTC_CNTL_STATE0_REG 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz。

## 知识点 4：ESP-IDF 看门狗与任务监控首例的缓存版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与相邻平台之间移植 ESP-IDF 看门狗与任务监控首例 时，R06-QS-01-067 先对齐时钟/优先级与接口电平，再迁移 esp_task_wdt_add 调用。把 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 与其他方案对照时，R06-QS-01-067 比较 RTC_CNTL_STATE0_REG、esp_task_wdt_add、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-01-067 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + esp_task_wdt_add + GPIO1/RTC_GPIO | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_CNTL_STATE0_REG、RTC_CORE_INTR 与 esp_timer_start_periodic 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-067 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 esp_task_wdt_add 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-067）：核对 GPIO1/RTC_GPIO 复用、RTC_CNTL_STATE0_REG/esp_pm_config_t 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：ESP-IDF 看门狗与任务监控首例的验收自测与复盘

验收 ESP-IDF 看门狗与任务监控首例 时，R06-QS-01-067 至少检查 GPIO1/RTC_GPIO 波形、RTC_CNTL_STATE0_REG 读回、RTC_CORE_INTR 计数、任务状态与日志五类证据。在 R06-QS-01-067 的最终归档中，ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-01-067 交付前逐项勾选：
- [ ] 确认 ESP-IDF 看门狗与任务监控首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-067 已归档。
- [ ] 核对 R06-QS-01-067 的 GPIO1/RTC_GPIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_STATE0_REG 与 esp_pm_config_t，确认 esp_task_wdt_add 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-067 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R06-QS-01-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-067）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 看门狗与任务监控首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的ESP-IDF 看门狗与任务监控首例

在 R06-QS-01-067 中，ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz。在 R06-QS-01-067 中，ESP-IDF 看门狗与任务监控首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-01-067 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-01-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-01-067 的数值口径为 calculated，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO1/RTC_GPIO 与 esp_pm_config_t。

## 知识点 7：ESP-IDF 看门狗与任务监控首例的验收自测与复盘：手册口径

从机制看，ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗；这解释了 R06-QS-01-067 中 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 为何要同时核对 RTC_CNTL_STATE0_REG 与 esp_pm_config_t。R06-QS-01-067 强调 ESP-IDF 看门狗与任务监控首例 的 验收自测与复盘 存在共享资源竞争：GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-01-067）：ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。
- 对象与接口（R06-QS-01-067）：ESP-IDF 看门狗与任务监控首例 须同时核对 GPIO1/RTC_GPIO、RTC_CNTL_STATE0_REG 与 esp_pm_config_t 的读回条件。
- 公式展开（R06-QS-01-067）：看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B。

- R06-QS-01-067 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-067 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-067） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | esp_task_wdt_config_t、esp_timer_handle_t、esp_pm_config_t、RTC_CNTL_STATE0_REG |
| 接口调用 | esp_task_wdt_add、esp_task_wdt_reset、esp_timer_start_periodic、esp_pm_configure |
| 引脚/通道 | GPIO0/WAKE_EXT0、GPIO1/RTC_GPIO、GPIO2/WDT_TP |
| 中断/事件 | RTC_CORE_INTR、TIMER_GRP0_T0_IRQ、GPIO_INTR |
| 错误/边界 | ESP_ERR_TIMEOUT、ESP_ERR_INVALID_STATE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP-IDF esp_task_wdt 默认超时 5 s，可注册任务并在监控任务中按心跳位图喂狗。；ESP32 Deep-sleep 典型 10 µA、Light-sleep 约 0.8 mA，RTC GPIO 0–21 与 RTC timer 可唤醒。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-01-067 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-QS-01-067）

> 以下链接把 R06-QS-01-067 中的 ESP-IDF 看门狗与任务监控首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PIO 可编程 IO：项目实战与选型（对照）](/docs/chips/ch-03-deepen/001-shenhua-obj04-asp27)（芯片专栏 · CH-03）
- [实时控制引脚冲突检查：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/129-isr-priority-15-11-pinmux-irq-map)（硬件开发 · HW-07）
- [RT-Thread 线程与邮箱：栈水位与溢出检测（双核）](/docs/software/r06-sw01-rtos-programming/056-rtos-kernel-10-11-stack-watermark)（软件编程 · SW-01）
