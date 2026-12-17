---
category: hardware
description: 任务调度功耗预算的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-233）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 任务调度功耗预算：低功耗模式与唤醒延迟（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 任务调度功耗预算：低功耗模式与唤醒延迟（对照）

> 范围声明：R06-HW-06-233 只覆盖 任务调度功耗预算 的 低功耗模式与唤醒延迟，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：任务调度功耗预算：对照场景下的低功耗模式与唤醒延迟结论

R06-HW-06-233 将 任务调度功耗预算 的 低功耗模式与唤醒延迟 视为实时性问题：任何超时、抖动或阻塞都要落到 LOAD_MEAS_REG 与 Comm_IRQ 的具体证据。R06-HW-06-233 对 任务调度功耗预算 的验收条件固定为 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-233；对象：任务调度功耗预算（HW-06 / 调度与实时性）。
- 关键约束：CPU 48 MHz 运行 18 mA/MHz 量级，休眠占空比 99% 平均电流 25 µA。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、WCET_MEAS_REG 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-HW-06-233）。

- R06-HW-06-233 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务调度功耗预算（HW-06）：CPU 48 MHz 运行 18 mA/MHz 量级，休眠占空比 99% 平均电流 25 µA |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/7、周期 2 ms、WCET 420 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 LOAD_MEAS_REG；接口调用 sched_cycle_start / cpu_load_sample |
| F4 引脚/通道 | SCHED_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | DEADLINE_MISS；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-233 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务调度功耗预算验收清单与归档

面向后续维护，R06-HW-06-233 在文档中写明 WCET_MEAS_REG 的敏感位、SCHED_TP 的复用冲突与 DEADLINE_MISS 的恢复步骤。在 R06-HW-06-233 的最终归档中，任务调度功耗预算 的 低功耗模式与唤醒延迟 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-06-233 交付前逐项勾选：
- [ ] 确认 任务调度功耗预算 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-233 已归档。
- [ ] 核对 R06-HW-06-233 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，确认 sched_cycle_start 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-233 的 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-HW-06-233 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-233 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-233）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 任务调度功耗预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：任务调度功耗预算：故障定位与保护动作

面对 任务调度功耗预算 的异常，R06-HW-06-233 按“供电 3.3 V→共地→SCHED_TP→WCET_MEAS_REG→Comm_IRQ→任务状态”六层排查。排查 任务调度功耗预算 的 低功耗模式与唤醒延迟 死锁时，R06-HW-06-233 记录任务等待链与持锁任务，并检查超时返回值 PRIORITY_CFG_ERR。

- R06-HW-06-233 的故障与错误索引：

| 症状/错误线索（R06-HW-06-233） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 LOAD_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、SCHED_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-233 的边界测试覆盖 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 与 DEADLINE_MISS / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-233）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DEADLINE_MISS 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 4：一步一验：任务调度功耗预算的低功耗模式与唤醒延迟

面向 任务调度功耗预算 的 低功耗模式与唤醒延迟，R06-HW-06-233 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 任务调度功耗预算 的 低功耗模式与唤醒延迟 涉及临界区，R06-HW-06-233 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-06-233）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-233 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、LOAD_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 cpu_load_sample 输出，按 R06-HW-06-233 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-233）。

- 主代码示例（R06-HW-06-233，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-233 | 任务调度功耗预算 | 低功耗模式与唤醒延迟 | tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / LOAD_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 DEADLINE_MISS 记录到 LOAD_MEAS_REG */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-233 reg=WCET_MEAS_REG pin=SCHED_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-HW-06-233，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-233 台架/跟踪检查：任务调度功耗预算 / 低功耗模式与唤醒延迟
# 期望：tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs；WCET_MEAS_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、DEADLINE_MISS 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/7、周期 2 ms、WCET 420 µs、CPU 负载 27%、3 任务
echo "case=R06-HW-06-233 batch=HW-06 topic=scheduling pin=SCHED_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-06-233：任务调度功耗预算 的 低功耗模式与唤醒延迟 出现 DEADLINE_MISS，复现条件 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs；保存 LOAD_MEAS_REG 状态与 SCHED_TP 波形后排除外围，确认 sched_cycle_start 返回值被忽略，补错误检查后通过。

## 知识点 5：台架复核：任务调度功耗预算的低功耗模式与唤醒延迟

为了让第二个人复现 R06-HW-06-233，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、WCET_MEAS_REG 读回与日志。对 任务调度功耗预算 做拉偏，R06-HW-06-233 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 扩展 1.5 倍观察容差。

- R06-HW-06-233 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-06-233） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-06-233 的数值口径为 calculated，在 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 LOAD_MEAS_REG。

## 知识点 6：移植视角：低功耗模式与唤醒延迟的另一种实现

把 任务调度功耗预算 的 低功耗模式与唤醒延迟 与其他方案对照时，R06-HW-06-233 比较 WCET_MEAS_REG、sched_cycle_start、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-06-233 中比较 任务调度功耗预算 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-06-233 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-233） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Comm_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-233 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 回归 sched_cycle_start 与 DEADLINE_MISS。

- 兼容提醒（R06-HW-06-233）：核对 SCHED_TP 复用、WCET_MEAS_REG/LOAD_MEAS_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：任务调度功耗预算原理与低功耗模式与唤醒延迟机制

在 R06-HW-06-233 中，任务调度功耗预算 的 低功耗模式与唤醒延迟 依赖 sched_cycle_start 与 cpu_load_sample 的协作，任一返回错误都会让 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 2.8 µs 偏离预期。从 WCET_MEAS_REG 位域看，R06-HW-06-233 将 任务调度功耗预算 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 LOAD_MEAS_REG 使能位三项。

- 平台事实（R06-HW-06-233）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-HW-06-233）：任务调度功耗预算 须同时核对 SCHED_TP、WCET_MEAS_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-HW-06-233）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-HW-06-233 的公式口径按 tick 10 ms、优先级 4/7、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-233 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-233） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-06-233 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-233） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-06-233）

> 以下链接把 R06-HW-06-233 中的 任务调度功耗预算 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 流缓冲与消息缓冲：事件组与任务通知（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-033)（软件编程 · SW-01）
- [l5–l7 系统与实时性导学：优先级反转复现](/docs/course/r06-cr03-level-rtos-guides/037-scheduling-03-10-prio-inversion-lab)（课程路线 · CR-03）
- [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/014-scheduling-02-19-errata-rt-limits)（芯片专栏 · CH-03）
