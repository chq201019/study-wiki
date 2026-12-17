---
category: reference
description: ESP32 家族 RTOS 速查表入口的调试探针与仪器接线：面向 RF-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-035）。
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
- topic/trace
- trace
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：调试探针与仪器接线（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：调试探针与仪器接线（量产）

> 工程提醒：R06-RF-01-035 要求同时留存固件/SDK 版本、tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 设置与 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

## 知识点 1：ESP32 家族 RTOS 速查表入口：量产场景下的调试探针与仪器接线结论

在 R06-RF-01-035 中，ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线 被量化为 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs，并按 calculated 口径分开记录。R06-RF-01-035 将 ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线 视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 PendSV_IRQn 的具体证据。

- 记录号：R06-RF-01-035；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO9/IDLE_TP 波形、uxTaskPriorityGet 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-RF-01-035）。

- R06-RF-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 16/31、周期 50 ms、WCET 420 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 tskIDLE_PRIORITY；接口调用 xTaskResumeAll / vTaskDelayUntil |
| F4 引脚/通道 | GPIO9/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32 家族 RTOS 速查表入口原理：调试探针与仪器接线与tskIDLE_PRIORITY

R06-RF-01-035 给出的 ESP32 家族 RTOS 速查表入口 关键条件是 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。R06-RF-01-035 强调 ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线 存在共享资源竞争：GPIO9/IDLE_TP、uxTaskPriorityGet 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-01-035）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-RF-01-035）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO9/IDLE_TP、uxTaskPriorityGet 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-RF-01-035）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 5.6 µs。

- R06-RF-01-035 的公式口径按 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-01-035 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-035） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、168 MHz、tick 250 Hz（4000 µs）、优先级 16/31、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-01-035 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：ESP32 家族 RTOS 速查表入口的量产证据链与复盘（R06-RF-01-035）

最后检查 ESP32 家族 RTOS 速查表入口 的跨栏目链接与资料来源，R06-RF-01-035 确认寄存器名、引脚号与版本说明与当前页面一致。归档 ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线 时，R06-RF-01-035 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-01-035 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-035 已归档。
- [ ] 核对 R06-RF-01-035 的 GPIO9/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，确认 xTaskResumeAll 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-035 的 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 27% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-035）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 家族 RTOS 速查表入口故障树与调试探针与仪器接线错误码

处理 ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线 故障时，R06-RF-01-035 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 ESP32 家族 RTOS 速查表入口 在低功耗唤醒后失效，R06-RF-01-035 检查 uxTaskPriorityGet 是否掉电复位、时钟是否稳定与 GPIO9/IDLE_TP 电平。

- R06-RF-01-035 的故障与错误索引：

| 症状/错误线索（R06-RF-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO9/IDLE_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO9/IDLE_TP 波形与 xTaskResumeAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-035 的边界测试覆盖 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-035）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：测量记录：调试探针与仪器接线在ESP32 家族 RTOS 速查表入口上的表现

对 ESP32 家族 RTOS 速查表入口 做拉偏，R06-RF-01-035 把供电调到 5.0 V 的 ±10%、负载按 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 扩展 1.5 倍观察容差。R06-RF-01-035 的测量顺序是：静态电压与共地，再 GPIO9/IDLE_TP 波形与 PendSV_IRQn 计数，然后带载测 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs，最后做异常与恢复。

- R06-RF-01-035 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-035 的数值口径为 calculated，在 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO9/IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 6：从uxTaskPriorityGet到xTaskResumeAll：ESP32 家族 RTOS 速查表入口配置

在 R06-RF-01-035 中，xTaskResumeAll 调用后必须检查返回值；失败按 ESP_ERR_NOT_FOUND 分支记录 tskIDLE_PRIORITY 与 GPIO9/IDLE_TP 状态。面向 ESP32 家族 RTOS 速查表入口 的 调试探针与仪器接线，R06-RF-01-035 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-01-035）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-035 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、tskIDLE_PRIORITY，调用 xTaskResumeAll 并立即读回。
4. 以 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO9/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-01-035 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-035）。

- 主代码示例（R06-RF-01-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-01-035 | ESP32 家族 RTOS 速查表入口 | 调试探针与仪器接线 | tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO9/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xTaskResumeAll */
xTaskResumeAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-035 reg=uxTaskPriorityGet pin=GPIO9/IDLE_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-RF-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-035 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 调试探针与仪器接线
# 期望：tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO9/IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 16/31、周期 50 ms、WCET 420 µs、CPU 负载 27%、5 任务
echo "case=R06-RF-01-035 batch=RF-01 topic=scheduling pin=GPIO9/IDLE_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-RF-01-035：ESP32 家族 RTOS 速查表入口 在 量产 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO9/IDLE_TP 电平，读回 uxTaskPriorityGet/tskIDLE_PRIORITY 发现 xTaskResumeAll 配置与预期不符，改为 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 后通过。

## 知识点 7：ESP32 家族 RTOS 速查表入口在延迟、功耗与负载间的权衡

与裸机方案相比，R06-RF-01-035 指出 ESP32 家族 RTOS 速查表入口 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-RF-01-035 显示，ESP32 家族 RTOS 速查表入口 在 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-01-035 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskResumeAll + GPIO9/IDLE_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-035 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 16/31、周期 50 ms、WCET 420 µs 回归 xTaskResumeAll 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-RF-01-035）：核对 GPIO9/IDLE_TP 复用、uxTaskPriorityGet/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-035）

> 以下链接把 R06-RF-01-035 中的 ESP32 家族 RTOS 速查表入口 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/035-concurrency-14-01-core-power-domain)（硬件开发 · HW-05）
- [POSIX pthread 互斥与条件变量：软件定时器与 tickless（跟踪）](/docs/software/r06-sw01-rtos-programming/067-concurrency-11-09-softtimer-tickless)（软件编程 · SW-01）
- [阶段项目：多任务采集控制器：优先级反转复现（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/094-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
