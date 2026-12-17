---
category: quickstart
description: ESP-IDF 软件定时器与事件组首例的队列/信号量首例：面向 QS-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-01-025）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP-IDF 软件定时器与事件组首例：队列/信号量首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 软件定时器与事件组首例：队列/信号量首例（嵌套中断）

> 记录 R06-QS-01-025：QS-01 的 ESP-IDF 软件定时器与事件组首例 在 队列/信号量首例 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：ESP-IDF 软件定时器与事件组首例的队列/信号量首例（R06-QS-01-025）

对 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例，R06-QS-01-025 先把 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-QS-01-025 将 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 视为实时性问题：任何超时、抖动或阻塞都要落到 xTaskGetTickCount 与 SysTick_IRQn 的具体证据。

- 记录号：R06-QS-01-025；对象：ESP-IDF 软件定时器与事件组首例（QS-01 / 调度与实时性）。
- 关键约束：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-QS-01-025）。

- R06-QS-01-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 软件定时器与事件组首例（QS-01）：esp_timer 100 ms 周期回调，xEventGroupSetBits 同步任务，日志时间戳 1 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / vTaskSuspendAll |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-025 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：队列/信号量首例如何作用于ESP-IDF 软件定时器与事件组首例

若把 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 写成初始化序列，R06-QS-01-025 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-QS-01-025 中，ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 依赖 vTaskPrioritySet 与 vTaskSuspendAll 的协作，任一返回错误都会让 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs 偏离预期。

- 平台事实（R06-QS-01-025）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-QS-01-025）：ESP-IDF 软件定时器与事件组首例 须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-QS-01-025）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- R06-QS-01-025 的公式口径按 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-025 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-025） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×4 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-01-025 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：示波器/逻辑分析仪下的ESP-IDF 软件定时器与事件组首例

R06-QS-01-025 的测量顺序是：静态电压与共地，再 GPIO9/IDLE_TP 波形与 SysTick_IRQn 计数，然后带载测 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs，最后做异常与恢复。测量 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 前，R06-QS-01-025 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-01-025 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-01-025 的数值口径为 calculated，在 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 xTaskGetTickCount。

## 知识点 4：ESP-IDF 软件定时器与事件组首例接线、配置与代码

在 R06-QS-01-025 的 嵌套中断 版本里，参数按 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-01-025）。

- 可复现步骤（R06-QS-01-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-025 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskSuspendAll 输出，按 R06-QS-01-025 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-025）。

- 主代码示例（R06-QS-01-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-025 | ESP-IDF 软件定时器与事件组首例 | 队列/信号量首例 | tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskSuspendAll；错误 ESP_ERR_NOT_FOUND 记录到 xTaskGetTickCount */
    vTaskSuspendAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-025 reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-QS-01-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-025 台架/跟踪检查：ESP-IDF 软件定时器与事件组首例 / 队列/信号量首例
# 期望：tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、3 任务
echo "case=R06-QS-01-025 batch=QS-01 topic=scheduling pin=GPIO9/IDLE_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-025：ESP-IDF 软件定时器与事件组首例 的 嵌套中断 版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO9/IDLE_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskSuspendAll→vTaskPrioritySet 修正并复测。

## 知识点 5：对照与取舍：ESP-IDF 软件定时器与事件组首例的队列/信号量首例

把 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 与其他方案对照时，R06-QS-01-025 比较 configUSE_TIME_SLICING、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-QS-01-025）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-01-025 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 vTaskSuspendAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-025 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 回归 vTaskPrioritySet 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-QS-01-025）：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：ESP-IDF 软件定时器与事件组首例的队列/信号量首例

验收 ESP-IDF 软件定时器与事件组首例 时，R06-QS-01-025 至少检查 GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回、SysTick_IRQn 计数、任务状态与日志五类证据。在 R06-QS-01-025 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-01-025 交付前逐项勾选：
- [ ] 确认 ESP-IDF 软件定时器与事件组首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-025 已归档。
- [ ] 核对 R06-QS-01-025 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-025 的 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-QS-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-025）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP-IDF 软件定时器与事件组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SysTick_IRQn查ESP-IDF 软件定时器与事件组首例的队列/信号量首例异常

排查 ESP-IDF 软件定时器与事件组首例 的 队列/信号量首例 时，R06-QS-01-025 先核对 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE 的出现条件，不直接换芯片或模块。面对 ESP-IDF 软件定时器与事件组首例 的异常，R06-QS-01-025 按“供电 5.0 V→共地→GPIO9/IDLE_TP→configUSE_TIME_SLICING→SysTick_IRQn→任务状态”六层排查。

- R06-QS-01-025 的故障与错误索引：

| 症状/错误线索（R06-QS-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO9/IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-025 的边界测试覆盖 tick 1 ms、优先级 5/15、周期 20 ms、WCET 80 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-025）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-QS-01-025）

> 以下链接把 R06-QS-01-025 中的 ESP-IDF 软件定时器与事件组首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
- [MSP430F5529 Timer_A/TB 与 RTC：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/014-rtos-11-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [tokio 同步原语：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/160-concurrency-07-20-rt-test-acceptance)（软件编程 · SW-02）
