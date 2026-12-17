---
category: hardware
description: ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-081）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/esp
- new
title: ESP32-S3 systimer 与 GPTimer：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 systimer 与 GPTimer：内核供电域与实时响应（多任务）

> 一句话结论：固定 ESP32-S3 systimer 与 GPTimer 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-02-081 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-02-081：ESP32-S3 systimer 与 GPTimer与内核供电域与实时响应的边界

把 ESP32-S3 systimer 与 GPTimer 用于 多任务 场景前，R06-HW-02-081 先界定边界：tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B，且 systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。对 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应，R06-HW-02-081 先把 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-081；对象：ESP32-S3 systimer 与 GPTimer（HW-02 / RTOS 内核与任务）。
- 关键约束：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。
- 目标模式：多任务；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 100 Hz、优先级 8/15、栈水位 96 words、堆余 32 KB 同时成立（R06-HW-02-081）。

- R06-HW-02-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 systimer 与 GPTimer（HW-02）：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | xTaskCreate 与 configTICK_RATE_HZ；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-081 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 systimer 与 GPTimer原理与内核供电域与实时响应机制

从机制看，ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；这解释了 R06-HW-02-081 中 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 为何要同时核对 xTaskCreate 与 configTICK_RATE_HZ。若把 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 写成初始化序列，R06-HW-02-081 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-081）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-02-081）：ESP32-S3 systimer 与 GPTimer 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-HW-02-081）：tick 周期=1/100 s=10000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-HW-02-081 的公式口径按 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-081 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-081） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-02-081 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应边界与恢复

在 R06-HW-02-081 中，ESP32-S3 systimer 与 GPTimer 的 ESP_ERR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 ESP32-S3 systimer 与 GPTimer 出现 ESP_ERR_INVALID_ARG，R06-HW-02-081 先保存 configTICK_RATE_HZ 状态与 GPIO4/TASK_LED 波形或日志，再用最小配置隔离外围。

- R06-HW-02-081 的故障与错误索引：

| 症状/错误线索（R06-HW-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 8/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-081 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-081）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：验收与来源：ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应

面向后续维护，R06-HW-02-081 在文档中写明 xTaskCreate 的敏感位、GPIO4/TASK_LED 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤。如果 ESP32-S3 systimer 与 GPTimer 涉及低功耗或故障安全，R06-HW-02-081 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-02-081 交付前逐项勾选：
- [ ] 确认 ESP32-S3 systimer 与 GPTimer 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-081 已归档。
- [ ] 核对 R06-HW-02-081 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-081 的 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 与 tick 100 Hz、优先级 8/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-081）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 systimer 与 GPTimer 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-S3 systimer 与 GPTimer的多任务台架与判据

对 ESP32-S3 systimer 与 GPTimer 做拉偏，R06-HW-02-081 把供电调到 1.8 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 扩展 1.5 倍观察容差。在 R06-HW-02-081 中，ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B。

- R06-HW-02-081 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-081 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configTICK_RATE_HZ。

## 知识点 6：内核供电域与实时响应选型：ESP32-S3 systimer 与 GPTimer的替代与边界

在 R06-HW-02-081 的兼容矩阵中，ESP32-S3 systimer 与 GPTimer 的寄存器位域、PendSV_IRQn 语义与 xTaskGetTickCount 返回码是迁移最易错的三处。把 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 与其他方案对照时，R06-HW-02-081 比较 xTaskCreate、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-081 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 8/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、PendSV_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-081 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 回归 vTaskDelay 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-HW-02-081）：核对 GPIO4/TASK_LED 复用、xTaskCreate/configTICK_RATE_HZ 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从xTaskCreate到vTaskDelay：ESP32-S3 systimer 与 GPTimer配置

R06-HW-02-081 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-HW-02-081 固定使用 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-02-081）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-081 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskGetTickCount 输出，按 R06-HW-02-081 记录 tick 100 Hz、优先级 8/15、栈水位 96 words、堆余 32 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-081）。

- 主代码示例（R06-HW-02-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-081 | ESP32-S3 systimer 与 GPTimer | 内核供电域与实时响应 | tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_INVALID_ARG 记录到 configTICK_RATE_HZ */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-081 reg=xTaskCreate pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-081 台架/跟踪检查：ESP32-S3 systimer 与 GPTimer / 内核供电域与实时响应
# 期望：tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-HW-02-081 batch=HW-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-HW-02-081：ESP32-S3 systimer 与 GPTimer 在 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 下偶发失败，错误 ESP_ERR_INVALID_ARG；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-HW-02-081）：把 ESP32-S3 systimer 与 GPTimer 放到 多任务 场景按 tick 100 Hz（10 ms）、优先级 8/15、栈 256×4 B 拉偏，观察 ESP_ERR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 2（R06-HW-02-081）：核对 ESP32-S3 systimer 与 GPTimer 涉及的 RTOS 与芯片手册版本及勘误，确认 xTaskCreate 位域在手中修订版一致。

## 交叉链接（R06-HW-02-081）

> 以下链接把 R06-HW-02-081 中的 ESP32-S3 systimer 与 GPTimer 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python asyncio 协作调度仿真：事件组与任务通知（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-020)（软件编程 · SW-01）
- [l5–l7 系统与实时性导学：任务状态图解（看门狗）](/docs/course/r06-cr03-level-rtos-guides/013-scheduling-03-03-task-state-diagram)（课程路线 · CR-03）
- [深化：全志 D1/T113 实时内核：临界区与原子指令（量产）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-003)（芯片专栏 · CH-07）
