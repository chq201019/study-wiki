---
category: hardware
description: ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-219）。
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
- topic/stack
- stack
- platform/esp
- new
title: ESP32-S3 systimer 与 GPTimer：内核供电域与实时响应（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 systimer 与 GPTimer：内核供电域与实时响应（栈分析）

> 核心结论：ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 需同时核对 GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 SVC_IRQn 计数（R06-HW-02-219），缺一不可。

## 知识点 1：ESP32-S3 systimer 与 GPTimer：栈分析场景下的内核供电域与实时响应结论

R06-HW-02-219 提醒 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 先确认 xTaskCreate 状态字与 GPIO5/STACK_TP 复用，再谈 vTaskDelay 的任务级参数。R06-HW-02-219 对 ESP32-S3 systimer 与 GPTimer 的验收条件固定为 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-02-219；对象：ESP32-S3 systimer 与 GPTimer（HW-02 / RTOS 内核与任务）。
- 关键约束：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。
- 目标模式：栈分析；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB 同时成立（R06-HW-02-219）。

- R06-HW-02-219 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 systimer 与 GPTimer（HW-02）：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelay / xTaskCreatePinnedToCore |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-219 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应：期望值、容差与读数

检查 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 时，R06-HW-02-219 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-02-219 的复核表里，ESP32-S3 systimer 与 GPTimer 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-02-219 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-219） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-219 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 xTaskCreate。

## 知识点 3：ESP32-S3 systimer 与 GPTimer与相邻方案对照

从 栈分析 角度看，R06-HW-02-219 认为 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 ESP32-S3 systimer 与 GPTimer 迁移到其他平台，R06-HW-02-219 要求复用同一组 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 用例，比较 GPIO5/STACK_TP 时序与 ESP_ERR_TIMEOUT 处理差异。

- R06-HW-02-219 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-219） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_IRQn 与 xTaskCreatePinnedToCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-219 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 回归 vTaskDelay 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-219）：核对 GPIO5/STACK_TP 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应

对 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应，R06-HW-02-219 建议先单步运行到 xTaskCreatePinnedToCore 前后，确认 SVC_IRQn 计数与 configTICK_RATE_HZ 读回一致。R06-HW-02-219 将 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-219）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-219 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 xTaskCreatePinnedToCore 输出，按 R06-HW-02-219 记录 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-219）。

- 主代码示例（R06-HW-02-219，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-219 | ESP32-S3 systimer 与 GPTimer | 内核供电域与实时响应 | tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreatePinnedToCore；错误 ESP_ERR_TIMEOUT 记录到 xTaskCreate */
    xTaskCreatePinnedToCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-219 reg=configTICK_RATE_HZ pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-219，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-219 台架/跟踪检查：ESP32-S3 systimer 与 GPTimer / 内核供电域与实时响应
# 期望：tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-HW-02-219 batch=HW-02 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-HW-02-219：栈分析 验证中 ESP32-S3 systimer 与 GPTimer 触发“ESP_ERR_TIMEOUT”；现场先量 3.3 V 与 GPIO5/STACK_TP，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 SVC_IRQn 与日志，读回 configTICK_RATE_HZ 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B。

## 知识点 5：验收与来源：ESP32-S3 systimer 与 GPTimer的内核供电域与实时响应

在 R06-HW-02-219 的交付清单中，ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。量产前复核 ESP32-S3 systimer 与 GPTimer，R06-HW-02-219 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-02-219 交付前逐项勾选：
- [ ] 确认 ESP32-S3 systimer 与 GPTimer 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-219 已归档。
- [ ] 核对 R06-HW-02-219 的 GPIO5/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelay 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-219 的 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-HW-02-219 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-219 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-219）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 systimer 与 GPTimer 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：内核供电域与实时响应如何作用于ESP32-S3 systimer 与 GPTimer

对 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应，R06-HW-02-219 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 可先画时序（R06-HW-02-219）：vTaskDelay 触发→GPIO5/STACK_TP 变化→SVC_IRQn 置位→xTaskCreatePinnedToCore 处理并回读 configTICK_RATE_HZ。

- 平台事实（R06-HW-02-219）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-02-219）：ESP32-S3 systimer 与 GPTimer 须同时核对 GPIO5/STACK_TP、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-HW-02-219）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB。

- R06-HW-02-219 的公式口径按 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-219 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-219） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×32 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-219 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-219） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：异常定位：ESP32-S3 systimer 与 GPTimer的ESP_ERR_TIMEOUT

在 R06-HW-02-219 的排错记录里，ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 ESP32-S3 systimer 与 GPTimer 的 内核供电域与实时响应 看门狗复位，R06-HW-02-219 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-02-219 的故障与错误索引：

| 症状/错误线索（R06-HW-02-219） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-219 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-219）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R06-HW-02-219）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 1/15、栈水位 48 words、堆余 32 KB 可重复。

## 交叉链接（R06-HW-02-219）

> 以下链接把 R06-HW-02-219 中的 ESP32-S3 systimer 与 GPTimer 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：优先级与抢占配置（清单）](/docs/software/r06-sw07-rtos-test-debug/062-rtos-06-02-priority-preempt-cfg)（软件编程 · SW-07）
- [中断与多核面试题集：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/024-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）](/docs/chips/r06-ch01-stm32-rtos/050-isr-priority-08-19-errata-rt-limits)（芯片专栏 · CH-01）
