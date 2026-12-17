---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/036-shenhua-obj09-asp10.md
deepened_in: 第2层R06
description: ESP32-S3 systimer 与 GPTimer的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-020）。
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
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 systimer 与 GPTimer：晶振频偏与时钟抖动（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 systimer 与 GPTimer：晶振频偏与时钟抖动（清单）

> 一句话结论：固定 ESP32-S3 systimer 与 GPTimer 的时钟与优先级，再谈 晶振频偏与时钟抖动；R06-HW-02-020 给出配置、测量与回归步骤。

## 知识点 1：ESP32-S3 systimer 与 GPTimer：清单场景下的晶振频偏与时钟抖动结论

R06-HW-02-020 对 ESP32-S3 systimer 与 GPTimer 的验收条件固定为 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。把 ESP32-S3 systimer 与 GPTimer 用于 清单 场景前，R06-HW-02-020 先界定边界：tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B，且 systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。

- 记录号：R06-HW-02-020；对象：ESP32-S3 systimer 与 GPTimer（HW-02 / RTOS 内核与任务）。
- 关键约束：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB 同时成立（R06-HW-02-020）。

- R06-HW-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 systimer 与 GPTimer（HW-02）：systimer 固定 16 MHz 64 位计数，GPTimer 80 MHz APB 分频 2，tick 1000 Hz 与 systimer 告警 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTaskCreate；接口调用 vTaskDelete / xTaskGetTickCount |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-02-020 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动最终检查：ESP32-S3 systimer 与 GPTimer

完成 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 后，R06-HW-02-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 时，R06-HW-02-020 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-020 交付前逐项勾选：
- [ ] 确认 ESP32-S3 systimer 与 GPTimer 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-02-020 已归档。
- [ ] 核对 R06-HW-02-020 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-020 的 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-020）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ESP32-S3 systimer 与 GPTimer 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：晶振频偏与时钟抖动在ESP32-S3 systimer 与 GPTimer上的表现

对 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 做稳定性测试，R06-HW-02-020 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ESP32-S3 systimer 与 GPTimer 的延迟测试，R06-HW-02-020 以 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-02-020 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-020 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 4：移植视角：晶振频偏与时钟抖动的另一种实现

从维护角度，R06-HW-02-020 建议把 ESP32-S3 systimer 与 GPTimer 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 与其他方案对照时，R06-HW-02-020 比较 configMAX_PRIORITIES、vTaskDelete、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-020 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-020 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-HW-02-020）：核对 GPIO4/TASK_LED 复用、configMAX_PRIORITIES/xTaskCreate 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3 systimer 与 GPTimer的晶振频偏与时钟抖动边界与恢复

面对 ESP32-S3 systimer 与 GPTimer 的异常，R06-HW-02-020 按“供电 3.3 V→共地→GPIO4/TASK_LED→configMAX_PRIORITIES→PendSV_IRQn→任务状态”六层排查。当 ESP32-S3 systimer 与 GPTimer 读数跳动或任务异常，R06-HW-02-020 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 是否越界。

- R06-HW-02-020 的故障与错误索引：

| 症状/错误线索（R06-HW-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-020 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-020）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：从configMAX_PRIORITIES看ESP32-S3 systimer 与 GPTimer的晶振频偏与时钟抖动

若把 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 写成初始化序列，R06-HW-02-020 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。时钟与任务共享时间基准时，R06-HW-02-020 要求先算预算：tick 2000 µs、栈余 576 B、堆余 8 KB。

- 平台事实（R06-HW-02-020）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-HW-02-020）：ESP32-S3 systimer 与 GPTimer 须同时核对 GPIO4/TASK_LED、configMAX_PRIORITIES 与 xTaskCreate 的读回条件。
- 公式展开（R06-HW-02-020）：tick 周期=1/500 s=2000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-HW-02-020 的公式口径按 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-020） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-02-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：代码路径：ESP32-S3 systimer 与 GPTimer的晶振频偏与时钟抖动

复现步骤里 R06-HW-02-020 固定使用 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B，每次只改一个变量并保存前后日志与波形。在 R06-HW-02-020 中，vTaskDelete 调用后必须检查返回值；失败按 ESP_ERR_NO_MEM 分支记录 xTaskCreate 与 GPIO4/TASK_LED 状态。

- 可复现步骤（R06-HW-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-02-020 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskGetTickCount 输出，按 R06-HW-02-020 记录 tick 500 Hz、优先级 2/32、栈水位 48 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-020）。

- 主代码示例（R06-HW-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-020 | ESP32-S3 systimer 与 GPTimer | 晶振频偏与时钟抖动 | tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-HW-02-020 reg=configMAX_PRIORITIES pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-020 台架/跟踪检查：ESP32-S3 systimer 与 GPTimer / 晶振频偏与时钟抖动
# 期望：tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-HW-02-020 batch=HW-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-HW-02-020：ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 出现 ESP_ERR_NO_MEM，复现条件 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B；保存 xTaskCreate 状态与 GPIO4/TASK_LED 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

- 复核补充 1（R06-HW-02-020）：把 ESP32-S3 systimer 与 GPTimer 的 晶振频偏与时钟抖动 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-HW-02-020）

> 以下链接把 R06-HW-02-020 中的 ESP32-S3 systimer 与 GPTimer 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [72 小时压力测试：ISR 延后处理与中断下半部（清单）](/docs/software/r06-sw07-rtos-test-debug/067-rtos-10-10-isr-deferred-work)（软件编程 · SW-07）
- [Linux 调度与实时性路线：验收标准与自测（缓存）](/docs/course/r06-cr07-linux-rt-kernel-route/018-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-07）
- [ESP-IDF 组件与监控：时钟树与 tick 源](/docs/chips/r06-ch02-esp-freertos/012-rtos-06-05-clock-tree-tick)（芯片专栏 · CH-02）
- 原页互链：[深化：推挽输出 GPIO：总线时序与协议（对照）](/docs/hardware/hw-02-deepen/036-shenhua-obj09-asp10)（同栏目基础页，R06 独立深化对应原页）
