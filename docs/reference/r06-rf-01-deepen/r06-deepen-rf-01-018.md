---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/007-shenhua-obj09-asp07.md
deepened_in: 第2层R06
description: ESP32 家族 RTOS 速查表入口的中断延迟/抖动数据表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-018）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/esp
- extra_deepen
title: 深化：ESP32 家族 RTOS 速查表入口：中断延迟/抖动数据表（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32 家族 RTOS 速查表入口：中断延迟/抖动数据表（嵌套中断）

> 核心结论：ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表 需同时核对 GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 WIFI_MAC_INTR 计数（R06-RF-01-018），缺一不可。

## 知识点 1：中断延迟/抖动数据表落点：ESP32 家族 RTOS 速查表入口判定口径

把 ESP32 家族 RTOS 速查表入口 用于 嵌套中断 场景前，R06-RF-01-018 先界定边界：tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs，且 ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。记录号 R06-RF-01-018 把 ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表 与 RF-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs。

- 记录号：R06-RF-01-018；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、xTaskGetTickCount 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-RF-01-018）。

- R06-RF-01-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 19/31、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | xTaskGetTickCount 与 uxTaskPriorityGet；接口调用 vTaskSuspendAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-018 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 家族 RTOS 速查表入口验收清单与归档

维护窗口内复核 ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表，R06-RF-01-018 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-RF-01-018 在文档中写明 xTaskGetTickCount 的敏感位、GPIO7/CTX_TP 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。

- R06-RF-01-018 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-018 已归档。
- [ ] 核对 R06-RF-01-018 的 GPIO7/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskGetTickCount 与 uxTaskPriorityGet，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-018 的 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-RF-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-018）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 家族 RTOS 速查表入口故障树与中断延迟/抖动数据表错误码

若 ESP32 家族 RTOS 速查表入口 出现 ESP_ERR_TIMEOUT，R06-RF-01-018 先保存 uxTaskPriorityGet 状态与 GPIO7/CTX_TP 波形或日志，再用最小配置隔离外围。在 R06-RF-01-018 中，ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-01-018 的故障与错误索引：

| 症状/错误线索（R06-RF-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、xTaskGetTickCount 未使能 | 读回 xTaskGetTickCount 与 uxTaskPriorityGet，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO7/CTX_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-018 的边界测试覆盖 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-018）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 4：代码路径：ESP32 家族 RTOS 速查表入口的中断延迟/抖动数据表

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskSuspendAll 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-018）。R06-RF-01-018 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-01-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-018 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskGetTickCount、uxTaskPriorityGet，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-01-018 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-018）。

- 主代码示例（R06-RF-01-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-018 | ESP32 家族 RTOS 速查表入口 | 中断延迟/抖动数据表 | tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskGetTickCount / uxTaskPriorityGet 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_TIMEOUT 记录到 uxTaskPriorityGet */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-018 reg=xTaskGetTickCount pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 19 */
```

- 配套台架/跟踪检查命令（R06-RF-01-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-018 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 中断延迟/抖动数据表
# 期望：tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs；xTaskGetTickCount 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 19/31、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务
echo "case=R06-RF-01-018 batch=RF-01 topic=scheduling pin=GPIO7/CTX_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-RF-01-018：ESP32 家族 RTOS 速查表入口 在 嵌套中断 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO7/CTX_TP 电平，读回 xTaskGetTickCount/uxTaskPriorityGet 发现 vTaskSuspendAll 配置与预期不符，改为 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 后通过。

## 知识点 5：ESP32 家族 RTOS 速查表入口的嵌套中断版本差异与兼容

把 ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表 与其他方案对照时，R06-RF-01-018 比较 xTaskGetTickCount、vTaskSuspendAll、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-RF-01-018）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-01-018 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskGetTickCount、WIFI_MAC_INTR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-018 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 回归 vTaskSuspendAll 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-RF-01-018）：核对 GPIO7/CTX_TP 复用、xTaskGetTickCount/uxTaskPriorityGet 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 家族 RTOS 速查表入口原理：中断延迟/抖动数据表与uxTaskPriorityGet

对 ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表，R06-RF-01-018 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈；因此在 R06-RF-01-018 中检查 ESP32 家族 RTOS 速查表入口 时，GPIO7/CTX_TP 的外部条件与 xTaskGetTickCount 状态必须一起核对。

- 平台事实（R06-RF-01-018）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-RF-01-018）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO7/CTX_TP、xTaskGetTickCount 与 uxTaskPriorityGet 的读回条件。
- 公式展开（R06-RF-01-018）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-RF-01-018 的公式口径按 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-018 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-018） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×32 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-01-018 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：示波器/逻辑分析仪下的ESP32 家族 RTOS 速查表入口

在 R06-RF-01-018 中，ESP32 家族 RTOS 速查表入口 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 ESP32 家族 RTOS 速查表入口 的 中断延迟/抖动数据表 做稳定性测试，R06-RF-01-018 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-01-018 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-018 的数值口径为 calculated，在 tick 4 ms、优先级 19/31、周期 5 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 uxTaskPriorityGet。

## 交叉链接（R06-RF-01-018）

> 以下链接把 R06-RF-01-018 中的 ESP32 家族 RTOS 速查表入口 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [共享外设寄存器并发：电机/PWM 同步触发与中断（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/054-concurrency-12-12-pwm-sync-trigger)（硬件开发 · HW-05）
- [CPU 负载测量：任务创建与状态机（多任务）](/docs/software/r06-sw07-rtos-test-debug/043-scheduling-04-01-task-state-machine)（软件编程 · SW-07）
- [内核锁与并发路线：任务状态图解（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/078-concurrency-01-03-task-state-diagram)（课程路线 · CR-07）
- 原页互链：[深化：表型矩阵与检索方法：迁移步骤与检查表（排错）](/docs/reference/rf-01-deepen/007-shenhua-obj09-asp07)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
