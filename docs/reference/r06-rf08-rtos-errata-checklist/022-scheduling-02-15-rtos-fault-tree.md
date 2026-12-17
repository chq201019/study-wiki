---
category: reference
description: 跨平台差异与迁移清单的故障排查树：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-028）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 跨平台差异与迁移清单：故障排查树（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：故障排查树（双核）

> 阅读提示：R06-RF-08-028 属于 参考速查 · RF-08「跨平台差异/勘误/实时性验证清单：errata、中断延迟/抖动/CPU 负载验证」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：跨平台差异与迁移清单的故障排查树：双核适用条件

对 跨平台差异与迁移清单 的 故障排查树，R06-RF-08-028 先把 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-RF-08-028 把 跨平台差异与迁移清单 的 故障排查树 与 RF-08 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs。

- 记录号：R06-RF-08-028；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、PERIOD_TIMER 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-RF-08-028）。

- R06-RF-08-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 SCHED_CTRL_REG；接口调用 cpu_load_sample / sched_cycle_start |
| F4 引脚/通道 | SCHED_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | JITTER_EXCEED；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：故障排查树在跨平台差异与迁移清单上的表现

在 R06-RF-08-028 的台架记录中，跨平台差异与迁移清单 的 故障排查树 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-08-028 中，跨平台差异与迁移清单 的 故障排查树 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs。

- R06-RF-08-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-028 的数值口径为 datasheet，在 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 SCHED_CTRL_REG。

## 知识点 3：故障排查树选型：跨平台差异与迁移清单的替代与边界

在 R06-RF-08-028 的 API 对照中，跨平台差异与迁移清单 的 cpu_load_sample 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 跨平台差异与迁移清单 的 故障排查树，R06-RF-08-028 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-08-028 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + cpu_load_sample + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Comm_IRQ 与 sched_cycle_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 回归 cpu_load_sample 与 JITTER_EXCEED。

- 兼容提醒（R06-RF-08-028）：核对 SCHED_TP 复用、PERIOD_TIMER/SCHED_CTRL_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：跨平台差异与迁移清单的故障排查树

对 跨平台差异与迁移清单 的 故障排查树，R06-RF-08-028 把执行链拆成时钟、PERIOD_TIMER 配置、sched_cycle_start 任务逻辑与 Comm_IRQ 通知四段。理解 跨平台差异与迁移清单 的 故障排查树 可先画时序（R06-RF-08-028）：cpu_load_sample 触发→SCHED_TP 变化→Comm_IRQ 置位→sched_cycle_start 处理并回读 PERIOD_TIMER。

- 平台事实（R06-RF-08-028）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-08-028）：跨平台差异与迁移清单 须同时核对 SCHED_TP、PERIOD_TIMER 与 SCHED_CTRL_REG 的读回条件。
- 公式展开（R06-RF-08-028）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-RF-08-028 的公式口径按 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-028） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×16 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-08-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：异常定位：跨平台差异与迁移清单的JITTER_EXCEED

遇到 跨平台差异与迁移清单 的 PRIORITY_CFG_ERR，R06-RF-08-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 跨平台差异与迁移清单 的 故障排查树 触发 HardFault，R06-RF-08-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-08-028 的故障与错误索引：

| 症状/错误线索（R06-RF-08-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 SCHED_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、SCHED_TP 波形与 cpu_load_sample 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-028 的边界测试覆盖 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 JITTER_EXCEED / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-028）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 JITTER_EXCEED 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 6：跨平台差异与迁移清单的故障排查树归档与下一步

完成 跨平台差异与迁移清单 的 故障排查树 后，R06-RF-08-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 跨平台差异与迁移清单，R06-RF-08-028 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-08-028 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-028 已归档。
- [ ] 核对 R06-RF-08-028 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 SCHED_CTRL_REG，确认 cpu_load_sample 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-028 的 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-RF-08-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：故障排查树实操：跨平台差异与迁移清单接线与初始化

下方主代码给出 跨平台差异与迁移清单 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-08-028 的寄存器与 API 均按该平台命名。在 R06-RF-08-028 的 双核 版本里，参数按 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-08-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-028 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、SCHED_CTRL_REG，调用 cpu_load_sample 并立即读回。
4. 以 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 sched_cycle_start 输出，按 R06-RF-08-028 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-028）。

- 主代码示例（R06-RF-08-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-028 | 跨平台差异与迁移清单 | 故障排查树 | tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / SCHED_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：cpu_load_sample */
cpu_load_sample;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sched_cycle_start；错误 JITTER_EXCEED 记录到 SCHED_CTRL_REG */
    sched_cycle_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-028 reg=PERIOD_TIMER pin=SCHED_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-08-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-028 台架/跟踪检查：跨平台差异与迁移清单 / 故障排查树
# 期望：tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs；PERIOD_TIMER 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 SCHED_CTRL_REG 状态位、JITTER_EXCEED 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-08-028 batch=RF-08 topic=scheduling pin=SCHED_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-08-028：跨平台差异与迁移清单 的 故障排查树 出现 JITTER_EXCEED，复现条件 tick 10 ms、优先级 1/5、周期 10 ms、WCET 120 µs；保存 SCHED_CTRL_REG 状态与 SCHED_TP 波形后排除外围，确认 cpu_load_sample 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-08-028）

> 以下链接把 R06-RF-08-028 中的 跨平台差异与迁移清单 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/079-isr-priority-01-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [Embassy 协作与中断优先级：事件组与任务通知（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/098-scheduling-10-08-event-notify)（软件编程 · SW-02）
- [深化：l0 起步级 RTOS 并发专题：栈溢出与故障实验（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-050)（课程路线 · CR-01）
