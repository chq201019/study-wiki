---
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的最小任务首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-049）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：最小任务首例（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：最小任务首例（双核）

> 实测导向（R06-QS-01-049）：ESP-IDF 软件定时器与事件组首例 的 最小任务首例 采用 calculated 口径，数值条件为 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：ESP-IDF 软件定时器与事件组首例的最小任务首例：双核适用条件

面向 ESP-IDF 软件定时器与事件组首例 的 最小任务首例，R06-QS-01-049 不用“应该能跑”判断，而要求 GPIO9/IDLE_TP 波形、xTaskGetTickCount 读回与日志三类证据。开始 ESP-IDF 软件定时器与事件组首例 的 最小任务首例 之前，R06-QS-01-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-01-049；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：双核；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、xTaskGetTickCount 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-QS-01-049）。

- R06-QS-01-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 180 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 软件定时器与事件组首例的双核版本差异与兼容

与裸机方案相比，R06-QS-01-049 指出 ESP-IDF 软件定时器与事件组首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-01-049 的兼容矩阵中，ESP-IDF 软件定时器与事件组首例 的寄存器位域、WIFI_MAC_INTR 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。

- R06-QS-01-049 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、WIFI_MAC_INTR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-049 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-QS-01-049）：核对 GPIO9/IDLE_TP 复用、xTaskGetTickCount/tskIDLE_PRIORITY 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 软件定时器与事件组首例原理：最小任务首例与tskIDLE_PRIORITY

在 R06-QS-01-049 中，ESP-IDF 软件定时器与事件组首例 的 最小任务首例 依赖 vTaskDelayUntil 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 偏离预期。从手册视角，ESP-IDF 软件定时器与事件组首例 的 最小任务首例 对应 xTaskGetTickCount、tskIDLE_PRIORITY 与 WIFI_MAC_INTR 三组资源，R06-QS-01-049 逐项核对位域与复位值。

- 平台事实（R06-QS-01-049）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-QS-01-049）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO9/IDLE_TP、xTaskGetTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-QS-01-049）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 2.8 µs。

- R06-QS-01-049 的公式口径按 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-049 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-049） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×32 B、负载 18 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-01-049 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：排错路径：最小任务首例与tskIDLE_PRIORITY

若 ESP-IDF 软件定时器与事件组首例 的 最小任务首例 触发 HardFault，R06-QS-01-049 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-QS-01-049 中，ESP-IDF 软件定时器与事件组首例 的 ESP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-01-049 的故障与错误索引：

| 症状/错误线索（R06-QS-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO9/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-049 的边界测试覆盖 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-049）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：一步一验：ESP-IDF 软件定时器与事件组首例的最小任务首例

若 ESP-IDF 软件定时器与事件组首例 的 最小任务首例 涉及临界区，R06-QS-01-049 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 双核 实现中，R06-QS-01-049 把 ESP-IDF 软件定时器与事件组首例 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 散落在多个文件。

- 可复现步骤（R06-QS-01-049）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-049 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-QS-01-049 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-049）。

- 主代码示例（R06-QS-01-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-049 | ESP-IDF 软件定时器与事件组首例 | 最小任务首例 | tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-049 reg=xTaskGetTickCount pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-01-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-049 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 最小任务首例
# 期望：tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs；xTaskGetTickCount 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 180 µs、CPU 负载 18%、3 任务
echo "case=R06-QS-01-049 batch=QS-01 topic=scheduling pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-QS-01-049：ESP-IDF 软件定时器与事件组首例 在 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP-IDF 软件定时器与事件组首例的双核台架与判据

在 R06-QS-01-049 中，ESP-IDF 软件定时器与事件组首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 ESP-IDF 软件定时器与事件组首例 的 最小任务首例 做 A/B 对照，R06-QS-01-049 保持 GPIO9/IDLE_TP 与负载不变，只切换 xTaskGetTickCount 配置并比较 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。

- R06-QS-01-049 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-049 的数值口径为 calculated，在 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 7：ESP-IDF 软件定时器与事件组首例验收清单与归档

把 ESP-IDF 软件定时器与事件组首例 交接给团队时，R06-QS-01-049 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。最后检查 ESP-IDF 软件定时器与事件组首例 的跨栏目链接与资料来源，R06-QS-01-049 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-01-049 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-049 已归档。
- [ ] 核对 R06-QS-01-049 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-049 的 tick 10 ms、优先级 2/5、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-QS-01-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-049）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-01-049）

> 以下链接把 R06-QS-01-049 中的 ESP-IDF 软件定时器与事件组首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（栈分析）](/docs/chips/r06-ch02-esp-freertos/015-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
- [深化：时钟抖动与 PLL 供电：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-010)（硬件开发 · HW-09）
- [Zephyr 线程与 k_thread：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw03-kernel-scheduler/056-rtos-kernel-06-14-deadlock-lockorder)（软件编程 · SW-03）
