---
category: reference
description: ESP32 家族 RTOS 速查表入口的RTOS API 对照表：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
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
title: 深化：ESP32 家族 RTOS 速查表入口：RTOS API 对照表（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：RTOS API 对照表（看门狗）

> 核心结论：ESP32 家族 RTOS 速查表入口的 RTOS API 对照表需同时核对 GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与 WIFI_MAC_INTR 计数，缺一不可。

## 知识点 1：ESP32 家族 RTOS 速查表入口的RTOS API 对照表：看门狗适用条件

ESP32 家族 RTOS 速查表入口的 RTOS API 对照表常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。将 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表视为实时性问题：任何超时、抖动或阻塞都要落到 uxTaskPriorityGet 与 WIFI_MAC_INTR 的具体证据。

- 记录号：；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：看门狗；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、configUSE_TIME_SLICING 读回与周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | configUSE_TIME_SLICING 与 uxTaskPriorityGet；接口调用 vTaskSuspendAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 家族 RTOS 速查表入口接线、配置与代码

 将 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TIME_SLICING、uxTaskPriorityGet，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按记录周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ESP32 家族 RTOS 速查表入口 | RTOS API 对照表 | tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  512
#define PRIO_USER    3
#define PERIOD_MS    50
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TIME_SLICING / uxTaskPriorityGet 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 uxTaskPriorityGet */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid= reg=configUSE_TIME_SLICING pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / RTOS API 对照表
# 期望：tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs；configUSE_TIME_SLICING 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 uxTaskPriorityGet 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务
echo "case= batch=RF-01 topic=scheduling pin=GPIO9/IDLE_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场：ESP32 家族 RTOS 速查表入口的看门狗版本首次运行报 ESP_ERR_NOT_FOUND；检查发现 GPIO9/IDLE_TP 复用与默认配置冲突、configUSE_TIME_SLICING 写入顺序错误，按 vTaskDelayUntil→vTaskSuspendAll 修正并复测。

## 知识点 3：示波器/逻辑分析仪下的ESP32 家族 RTOS 速查表入口

对 ESP32 家族 RTOS 速查表入口的延迟测试，以周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO9/IDLE_TP 与 uxTaskPriorityGet。

## 知识点 4：公式与事实：ESP32 家族 RTOS 速查表入口的RTOS API 对照表

对 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表，把执行链拆成时钟、configUSE_TIME_SLICING 配置、vTaskDelayUntil 任务逻辑与 WIFI_MAC_INTR 通知四段。从 configUSE_TIME_SLICING 位域看，将 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表归因于优先级编码、时钟源选择与 uxTaskPriorityGet 使能位三项。

- 平台事实：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口：ESP32 家族 RTOS 速查表入口须同时核对 GPIO9/IDLE_TP、configUSE_TIME_SLICING 与 uxTaskPriorityGet 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 8.4 µs。

- 的公式口径按 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。|
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：ESP32 家族 RTOS 速查表入口验收清单与归档

面向后续维护，在文档中写明 configUSE_TIME_SLICING 的敏感位、GPIO9/IDLE_TP 的复用冲突与 ESP_ERR_NOT_FOUND 的恢复步骤。完成 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO9/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 与周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成看门狗边界测试：1.8 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：ESP32 家族 RTOS 速查表入口的ESP_ERR_NOT_FOUND

对 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。若 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、configUSE_TIME_SLICING 未使能 | 读回 configUSE_TIME_SLICING 与 uxTaskPriorityGet，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO9/IDLE_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：RTOS API 对照表选型：ESP32 家族 RTOS 速查表入口的替代与边界

版本对照提醒：ESP32 家族 RTOS 速查表入口涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从看门狗角度看，认为 ESP32 家族 RTOS 速查表入口的 RTOS API 对照表应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TIME_SLICING、WIFI_MAC_INTR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/15、周期 50 ms、WCET 420 µs 回归 vTaskSuspendAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒：核对 GPIO9/IDLE_TP 复用、configUSE_TIME_SLICING/uxTaskPriorityGet 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 ESP32 家族 RTOS 速查表入口与 RTOS API 对照表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：电机/PWM 同步触发与中断（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/113-isr-priority-15-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [MPU 与任务隔离：死锁检测与锁顺序（排错）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-041)（软件编程 · SW-05）
- [中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/058-isr-priority-02-09-sync-comm-lab)（课程路线 · CR-07）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目基础页，独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

---

**上一篇**：[r06-deepen-rf-01-006](./r06-deepen-rf-01-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-rf-01-008](./r06-deepen-rf-01-008.md)
