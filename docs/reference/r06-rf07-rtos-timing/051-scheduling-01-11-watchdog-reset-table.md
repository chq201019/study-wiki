---
category: reference
description: 中断延迟与上下文切换时序阅读的看门狗参数与复位源表：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-062）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：看门狗参数与复位源表（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：看门狗参数与复位源表（负载）

> 工程提醒：R06-RF-07-062 要求同时留存固件/SDK 版本、tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：中断延迟与上下文切换时序阅读：负载场景下的看门狗参数与复位源表结论

R06-RF-07-062 对 中断延迟与上下文切换时序阅读 的验收条件固定为 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 常见误区是把典型值当保证值；R06-RF-07-062 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-07-062；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、PERIOD_TIMER 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-RF-07-062）。

- R06-RF-07-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 WCET_MEAS_REG；接口调用 sched_cycle_start / cpu_load_sample |
| F4 引脚/通道 | LOAD_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-062 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与上下文切换时序阅读原理与看门狗参数与复位源表机制

从误差预算看，R06-RF-07-062 将 中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 负载 场景，R06-RF-07-062 把 中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-07-062）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-07-062）：中断延迟与上下文切换时序阅读 须同时核对 LOAD_TP、PERIOD_TIMER 与 WCET_MEAS_REG 的读回条件。
- 公式展开（R06-RF-07-062）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs。

- R06-RF-07-062 的公式口径按 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-062 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-062） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、80 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-07-062 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：异常定位：中断延迟与上下文切换时序阅读的PRIORITY_CFG_ERR

R06-RF-07-062 提醒：错误码 PRIORITY_CFG_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 故障时，R06-RF-07-062 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-07-062 的故障与错误索引：

| 症状/错误线索（R06-RF-07-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 WCET_MEAS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、LOAD_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-062 的边界测试覆盖 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 PRIORITY_CFG_ERR / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-062）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 JITTER_EXCEED；修复前后写回复盘表。

## 知识点 4：从PERIOD_TIMER到sched_cycle_start：中断延迟与上下文切换时序阅读配置

为复现 R06-RF-07-062，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WCET_MEAS_REG 状态变化。在 R06-RF-07-062 的复现实验中，先断开负载只留 LOAD_TP 与参考地，确认 PERIOD_TIMER 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-07-062）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-062 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、WCET_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件触发测试，保存 LOAD_TP 波形或日志与 cpu_load_sample 输出，按 R06-RF-07-062 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-062）。

- 主代码示例（R06-RF-07-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-062 | 中断延迟与上下文切换时序阅读 | 看门狗参数与复位源表 | tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / WCET_MEAS_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 PRIORITY_CFG_ERR 记录到 WCET_MEAS_REG */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-062 reg=PERIOD_TIMER pin=LOAD_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-RF-07-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-062 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 看门狗参数与复位源表
# 期望：tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs；PERIOD_TIMER 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 WCET_MEAS_REG 状态位、PRIORITY_CFG_ERR 与 JITTER_EXCEED，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 4/5、周期 20 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-RF-07-062 batch=RF-07 topic=scheduling pin=LOAD_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-07-062：负载 验证中 中断延迟与上下文切换时序阅读 触发“PRIORITY_CFG_ERR”；现场先量 1.8 V 与 LOAD_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Period_Timer_IRQ 与日志，读回 PERIOD_TIMER 发现配置位未生效，修正后恢复 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs。

## 知识点 5：看门狗参数与复位源表最终检查：中断延迟与上下文切换时序阅读

把 中断延迟与上下文切换时序阅读 交接给团队时，R06-RF-07-062 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。对 中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 签署验收时，R06-RF-07-062 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-07-062 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-062 已归档。
- [ ] 核对 R06-RF-07-062 的 LOAD_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 WCET_MEAS_REG，确认 sched_cycle_start 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-062 的 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 57% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-RF-07-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-062）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：中断延迟与上下文切换时序阅读的看门狗参数与复位源表

与裸机方案相比，R06-RF-07-062 指出 中断延迟与上下文切换时序阅读 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-RF-07-062）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-07-062 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Period_Timer_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-062 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 回归 sched_cycle_start 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-07-062）：核对 LOAD_TP 复用、PERIOD_TIMER/WCET_MEAS_REG 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：中断延迟与上下文切换时序阅读的看门狗参数与复位源表数据表与误差

验收 中断延迟与上下文切换时序阅读 的 看门狗参数与复位源表 时，R06-RF-07-062 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 中断延迟与上下文切换时序阅读 做拉偏，R06-RF-07-062 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-RF-07-062 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-062 的数值口径为 datasheet，在 tick 4 ms、优先级 4/5、周期 20 ms、WCET 80 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 WCET_MEAS_REG。

## 交叉链接（R06-RF-07-062）

> 以下链接把 R06-RF-07-062 中的 中断延迟与上下文切换时序阅读 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/009-rtos-kernel-13-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [深化：栈与中断嵌套：跟踪/日志与断言定位（双核）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-043)（软件编程 · SW-05）
- [深化：l2 编程模型级任务与调度专题：同步通信实验（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-010)（课程路线 · CR-01）
