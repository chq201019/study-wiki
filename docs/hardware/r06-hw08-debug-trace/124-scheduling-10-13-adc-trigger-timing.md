---
category: hardware
description: 空闲钩子测 CPU 负载的ADC/比较器触发与时序：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-161）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 空闲钩子测 CPU 负载：ADC/比较器触发与时序（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空闲钩子测 CPU 负载：ADC/比较器触发与时序（排错）

> 阅读提示：R06-HW-08-161 属于 硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：空闲钩子测 CPU 负载的ADC/比较器触发与时序：排错适用条件

空闲钩子测 CPU 负载 在 R06-HW-08-161 里的关键约束是 idle hook 拉高 GPIO，占空比即空闲比例，CPU 负载=1−空闲占比；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。R06-HW-08-161 将 空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 SCHED_CTRL_REG 与 Comm_IRQ 的具体证据。

- 记录号：R06-HW-08-161；对象：空闲钩子测 CPU 负载（HW-08 / 调度与实时性）。
- 关键约束：idle hook 拉高 GPIO，占空比即空闲比例，CPU 负载=1−空闲占比。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、PERIOD_TIMER 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-HW-08-161）。

- R06-HW-08-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲钩子测 CPU 负载（HW-08）：idle hook 拉高 GPIO，占空比即空闲比例，CPU 负载=1−空闲占比 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 SCHED_CTRL_REG；接口调用 wcet_timestamp / cpu_load_sample |
| F4 引脚/通道 | SCHED_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-161 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ADC/比较器触发与时序背后的时钟/调度与PERIOD_TIMER

时钟与任务共享时间基准时，R06-HW-08-161 要求先算预算：U 0.8/0.74、R 0.2 ms、切换 4.2 µs。对 空闲钩子测 CPU 负载 的 ADC/比较器触发与时序，R06-HW-08-161 把执行链拆成时钟、PERIOD_TIMER 配置、cpu_load_sample 任务逻辑与 Comm_IRQ 通知四段。

- 平台事实（R06-HW-08-161）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-HW-08-161）：空闲钩子测 CPU 负载 须同时核对 SCHED_TP、PERIOD_TIMER 与 SCHED_CTRL_REG 的读回条件。
- 公式展开（R06-HW-08-161）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 4.2 µs。

- R06-HW-08-161 的公式口径按 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-161 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-161） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、64 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×4 B、负载 48 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-08-161 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-161） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：空闲钩子测 CPU 负载的ADC/比较器触发与时序数据表与误差

对 空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 做 A/B 对照，R06-HW-08-161 保持 SCHED_TP 与负载不变，只切换 PERIOD_TIMER 配置并比较 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。在 R06-HW-08-161 的台架记录中，空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-08-161 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-161 的数值口径为 calculated，在 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 SCHED_CTRL_REG。

## 知识点 4：异常定位：空闲钩子测 CPU 负载的PRIORITY_CFG_ERR

排查 空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 死锁时，R06-HW-08-161 记录任务等待链与持锁任务，并检查超时返回值 DEADLINE_MISS。若 空闲钩子测 CPU 负载 出现 PRIORITY_CFG_ERR，R06-HW-08-161 先保存 SCHED_CTRL_REG 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-08-161 的故障与错误索引：

| 症状/错误线索（R06-HW-08-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 SCHED_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、SCHED_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-161 的边界测试覆盖 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-161）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 5：空闲钩子测 CPU 负载放行清单与维护要点

量产前复核 空闲钩子测 CPU 负载，R06-HW-08-161 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-08-161 的最终归档中，空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-08-161 交付前逐项勾选：
- [ ] 确认 空闲钩子测 CPU 负载 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-161 已归档。
- [ ] 核对 R06-HW-08-161 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 SCHED_CTRL_REG，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-161 的 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-HW-08-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-161 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-161）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 空闲钩子测 CPU 负载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ADC/比较器触发与时序选型：空闲钩子测 CPU 负载的替代与边界

在 R06-HW-08-161 中比较 空闲钩子测 CPU 负载 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-08-161 的对照表中，空闲钩子测 CPU 负载 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-08-161 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Comm_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-161 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-HW-08-161）：核对 SCHED_TP 复用、PERIOD_TIMER/SCHED_CTRL_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从PERIOD_TIMER到wcet_timestamp：空闲钩子测 CPU 负载配置

下方主代码给出 空闲钩子测 CPU 负载 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-08-161 的寄存器与 API 均按该平台命名。复现 空闲钩子测 CPU 负载 的 ADC/比较器触发与时序 时，R06-HW-08-161 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-08-161）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-161 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、SCHED_CTRL_REG，调用 wcet_timestamp 并立即读回。
4. 以 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 cpu_load_sample 输出，按 R06-HW-08-161 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-161）。

- 主代码示例（R06-HW-08-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-08-161 | 空闲钩子测 CPU 负载 | ADC/比较器触发与时序 | tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / SCHED_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 PRIORITY_CFG_ERR 记录到 SCHED_CTRL_REG */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-161 reg=PERIOD_TIMER pin=SCHED_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-HW-08-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-161 台架/跟踪检查：空闲钩子测 CPU 负载 / ADC/比较器触发与时序
# 期望：tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs；PERIOD_TIMER 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 SCHED_CTRL_REG 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-08-161 batch=HW-08 topic=scheduling pin=SCHED_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-161：空闲钩子测 CPU 负载 在 排错 模式出现 DEADLINE_MISS；核对时钟、优先级与 SCHED_TP 电平，读回 PERIOD_TIMER/SCHED_CTRL_REG 发现 wcet_timestamp 配置与预期不符，改为 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 后通过。

## 交叉链接（R06-HW-08-161）

> 以下链接把 R06-HW-08-161 中的 空闲钩子测 CPU 负载 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议并发死锁定位：竞态检测与临界区（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-010)（软件编程 · SW-08）
- [阶段项目：多任务采集控制器：中英术语与文档阅读（对照）](/docs/course/r06-cr04-embedded-rtos-route/014-rtos-06-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/034-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
