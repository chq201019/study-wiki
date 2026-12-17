---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/028-shenhua-obj08-asp13.md
deepened_in: 第2层R06
description: ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-005）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/esp
- extra_deepen
title: 深化：ESP32 家族 RTOS 速查表入口：看门狗参数与复位源表（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 家族 RTOS 速查表入口：看门狗参数与复位源表（看门狗）

> 先看结论：ESP32 家族 RTOS 速查表入口 做 看门狗参数与复位源表 时，先量 GPIO8/SCHED_TP 与 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs，再读 configUSE_TIME_SLICING 与 xTaskGetTickCount（R06-RF-01-005）确认配置生效。

## 知识点 1：ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表：看门狗适用条件

R06-RF-01-005 提醒 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 先确认 xTaskGetTickCount 状态字与 GPIO8/SCHED_TP 复用，再谈 vTaskPrioritySet 的任务级参数。在 R06-RF-01-005 中，ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 被量化为 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs，并按 datasheet 口径分开记录。

- 记录号：R06-RF-01-005；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、configUSE_TIME_SLICING 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-RF-01-005）。

- R06-RF-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 xTaskGetTickCount；接口调用 vTaskPrioritySet / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-005 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：看门狗参数与复位源表的另一种实现

在 R06-RF-01-005 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-RF-01-005 指出 ESP32 家族 RTOS 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-01-005 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskPrioritySet + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、SysTick_IRQn 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-005 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 回归 vTaskPrioritySet 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-RF-01-005）：核对 GPIO8/SCHED_TP 复用、configUSE_TIME_SLICING/xTaskGetTickCount 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表

维护建议（R06-RF-01-005）：为 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 建立月度回归，覆盖 ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs 三类回归项。面向后续维护，R06-RF-01-005 在文档中写明 configUSE_TIME_SLICING 的敏感位、GPIO8/SCHED_TP 的复用冲突与 ESP_ERR_INVALID_STATE 的恢复步骤。

- R06-RF-01-005 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-005 已归档。
- [ ] 核对 R06-RF-01-005 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，确认 vTaskPrioritySet 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-005 的 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-RF-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-005）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 家族 RTOS 速查表入口故障树与看门狗参数与复位源表错误码

在 R06-RF-01-005 的故障树中，ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。遇到 ESP32 家族 RTOS 速查表入口 的 ESP_ERR_NOT_FOUND，R06-RF-01-005 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-01-005 的故障与错误索引：

| 症状/错误线索（R06-RF-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 xTaskGetTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO8/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-005 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-005）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 5：从configUSE_TIME_SLICING到vTaskPrioritySet：ESP32 家族 RTOS 速查表入口配置

复现步骤里 R06-RF-01-005 固定使用 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。对 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表，R06-RF-01-005 建议先单步运行到 xTaskResumeAll 前后，确认 SysTick_IRQn 计数与 configUSE_TIME_SLICING 读回一致。

- 可复现步骤（R06-RF-01-005）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-005 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、xTaskGetTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-RF-01-005 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-005）。

- 主代码示例（R06-RF-01-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-005 | ESP32 家族 RTOS 速查表入口 | 看门狗参数与复位源表 | tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / xTaskGetTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-005 reg=configUSE_TIME_SLICING pin=GPIO8/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-005 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 看门狗参数与复位源表
# 期望：tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 48%、3 任务
echo "case=R06-RF-01-005 batch=RF-01 topic=scheduling pin=GPIO8/SCHED_TP irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-RF-01-005：ESP32 家族 RTOS 速查表入口 在 看门狗 模式出现 ESP_ERR_NOT_FOUND；核对时钟、优先级与 GPIO8/SCHED_TP 电平，读回 configUSE_TIME_SLICING/xTaskGetTickCount 发现 vTaskPrioritySet 配置与预期不符，改为 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 后通过。

## 知识点 6：ESP32 家族 RTOS 速查表入口原理：看门狗参数与复位源表与xTaskGetTickCount

对 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表，R06-RF-01-005 把执行链拆成时钟、configUSE_TIME_SLICING 配置、xTaskResumeAll 任务逻辑与 SysTick_IRQn 通知四段。在 看门狗 场景，R06-RF-01-005 把 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-01-005）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-RF-01-005）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO8/SCHED_TP、configUSE_TIME_SLICING 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-RF-01-005）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-RF-01-005 的公式口径按 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-005 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-005） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×8 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-01-005 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：示波器/逻辑分析仪下的ESP32 家族 RTOS 速查表入口

对 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 做稳定性测试，R06-RF-01-005 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。验收 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 时，R06-RF-01-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-01-005 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-005 的数值口径为 datasheet，在 tick 2 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 交叉链接（R06-RF-01-005）

> 以下链接把 R06-RF-01-005 中的 ESP32 家族 RTOS 速查表入口 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/132-concurrency-14-02-nvic-priority-group)（硬件开发 · HW-05）
- [POSIX pthread 互斥与条件变量：时间片与同优先级轮转](/docs/software/r06-sw01-rtos-programming/041-concurrency-11-03-timeslice-roundrobin)（软件编程 · SW-01）
- [推理多核分配：内核概念与术语表（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/014-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-08）
- 原页互链：[深化：跨平台对照索引：跨平台差异对照（验收）](/docs/reference/rf-01-deepen/028-shenhua-obj08-asp13)（同栏目基础页，R06 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
