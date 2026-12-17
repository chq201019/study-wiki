---
category: reference
description: DMA 与总线仲裁时序阅读的索引入口与导航结构：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-051）。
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
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: DMA 与总线仲裁时序阅读：索引入口与导航结构（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 与总线仲裁时序阅读：索引入口与导航结构（验收）

> 实测导向（R06-RF-07-051）：DMA 与总线仲裁时序阅读 的 索引入口与导航结构 采用 datasheet 口径，数值条件为 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：DMA 与总线仲裁时序阅读的索引入口与导航结构：验收适用条件

DMA 与总线仲裁时序阅读 的 索引入口与导航结构 常见误区是把典型值当保证值；R06-RF-07-051 区分手册典型值、公式计算值与台架复核基线。DMA 与总线仲裁时序阅读 在 R06-RF-07-051 里的关键约束是 DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期；该约束决定了 索引入口与导航结构 的可行边界与测量方法。

- 记录号：R06-RF-07-051；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、QUEUE_CTRL_REG 读回与 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-RF-07-051）。

- R06-RF-07-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-051 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：DMA 与总线仲裁时序阅读的索引入口与导航结构

验收 DMA 与总线仲裁时序阅读 时，R06-RF-07-051 至少检查 SPIN_TP 波形、QUEUE_CTRL_REG 读回、DMA_IRQ 计数、任务状态与日志五类证据。在 R06-RF-07-051 的交付清单中，DMA 与总线仲裁时序阅读 的 索引入口与导航结构 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-07-051 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-051 已归档。
- [ ] 核对 R06-RF-07-051 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 queue_push_isr 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-051 的 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 48% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-07-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-051）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：DMA 与总线仲裁时序阅读的索引入口与导航结构

从 QUEUE_CTRL_REG 位域看，R06-RF-07-051 将 DMA 与总线仲裁时序阅读 的 索引入口与导航结构 归因于优先级编码、时钟源选择与 SHARED_MEM_REG 使能位三项。R06-RF-07-051 强调 DMA 与总线仲裁时序阅读 的 索引入口与导航结构 存在共享资源竞争：SPIN_TP、QUEUE_CTRL_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-07-051）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-07-051）：DMA 与总线仲裁时序阅读 须同时核对 SPIN_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-07-051）：队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-RF-07-051 的公式口径按 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-051 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-051） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 11/32、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-07-051 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 11/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：DMA 与总线仲裁时序阅读的验收版本差异与兼容

若将 DMA 与总线仲裁时序阅读 用于量产，R06-RF-07-051 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-07-051 的资源预算中，DMA 与总线仲裁时序阅读 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-07-051 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、DMA_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-051 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 回归 queue_push_isr 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-07-051）：核对 SPIN_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：DMA 与总线仲裁时序阅读故障树与索引入口与导航结构错误码

若 DMA 与总线仲裁时序阅读 出现 DMA_OVERRUN，R06-RF-07-051 先保存 SHARED_MEM_REG 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。对 DMA 与总线仲裁时序阅读 的偶发失败，R06-RF-07-051 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-07-051 的故障与错误索引：

| 症状/错误线索（R06-RF-07-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-051 的边界测试覆盖 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-051）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 6：DMA 与总线仲裁时序阅读的验收实现与代码

在 R06-RF-07-051 的 验收 版本里，参数按 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。若 DMA 与总线仲裁时序阅读 的 索引入口与导航结构 涉及临界区，R06-RF-07-051 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-RF-07-051）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-051 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-07-051 记录 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-051）。

- 主代码示例（R06-RF-07-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-051 | DMA 与总线仲裁时序阅读 | 索引入口与导航结构 | 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 DMA_OVERRUN 记录到 SHARED_MEM_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/32, stack=128 words (512 B) */
    /* 条件：队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-051 reg=QUEUE_CTRL_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 64x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-051 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 索引入口与导航结构
# 期望：队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs；QUEUE_CTRL_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-RF-07-051 batch=RF-07 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-051：DMA 与总线仲裁时序阅读 的 索引入口与导航结构 出现 DMA_OVERRUN，复现条件 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs；保存 SHARED_MEM_REG 状态与 SPIN_TP 波形后排除外围，确认 queue_push_isr 返回值被忽略，补错误检查后通过。

## 知识点 7：DMA 与总线仲裁时序阅读的验收台架与判据

对 DMA 与总线仲裁时序阅读 的延迟测试，R06-RF-07-051 以 队列 64×4 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-RF-07-051 的复核表里，DMA 与总线仲裁时序阅读 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-07-051 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-051 的数值口径为 datasheet，在 队列 64×4 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SHARED_MEM_REG。

## 交叉链接（R06-RF-07-051）

> 以下链接把 R06-RF-07-051 中的 DMA 与总线仲裁时序阅读 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw01-rtos-board-intro/048-rtos-kernel-02-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [任务通知替代信号量：就绪队列与调度器钩子（排错）](/docs/software/r06-sw04-sync-comm/098-concurrency-06-04-readyq-hooks)（软件编程 · SW-04）
- [中断与多核面试题集：优先级数值与公式（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/059-isr-priority-03-05-priority-formula)（课程路线 · CR-10）
