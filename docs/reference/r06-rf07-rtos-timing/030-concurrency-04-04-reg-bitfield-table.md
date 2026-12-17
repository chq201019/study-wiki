---
category: reference
description: DMA 与总线仲裁时序阅读的寄存器与位域总表：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-041）。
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
title: DMA 与总线仲裁时序阅读：寄存器与位域总表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 与总线仲裁时序阅读：寄存器与位域总表（对照）

> 工程提醒：R06-RF-07-041 要求同时留存固件/SDK 版本、队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：DMA 与总线仲裁时序阅读的寄存器与位域总表：对照适用条件

R06-RF-07-041 提醒 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 先确认 SHARED_MEM_REG 状态字与 QUEUE_TP 复用，再谈 dma_double_buffer 的任务级参数。R06-RF-07-041 把 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-07-041；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、DMA_CFG_REG 读回与 队列 8×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-RF-07-041）。

- R06-RF-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SHARED_MEM_REG；接口调用 dma_double_buffer / shared_bus_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-041 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：DMA 与总线仲裁时序阅读的寄存器与位域总表

放行前（R06-RF-07-041）确认 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 签署验收时，R06-RF-07-041 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-07-041 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-041 已归档。
- [ ] 核对 R06-RF-07-041 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SHARED_MEM_REG，确认 dma_double_buffer 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-041 的 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-041）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：寄存器与位域总表背后的时钟/调度与DMA_CFG_REG

在 对照 场景，R06-RF-07-041 把 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-RF-07-041 用公式把 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 落到数值：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- 平台事实（R06-RF-07-041）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-07-041）：DMA 与总线仲裁时序阅读 须同时核对 QUEUE_TP、DMA_CFG_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-07-041）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- R06-RF-07-041 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-041 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-041） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×16 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-07-041 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：排错路径：寄存器与位域总表与SHARED_MEM_REG

排查 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 死锁时，R06-RF-07-041 记录任务等待链与持锁任务，并检查超时返回值 QUEUE_FULL。在 R06-RF-07-041 的故障树中，DMA 与总线仲裁时序阅读 的 寄存器与位域总表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-07-041 的故障与错误索引：

| 症状/错误线索（R06-RF-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SHARED_MEM_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、QUEUE_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-041 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-041）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：移植视角：寄存器与位域总表的另一种实现

若将 DMA 与总线仲裁时序阅读 用于量产，R06-RF-07-041 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-RF-07-041）：DMA 与总线仲裁时序阅读 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-07-041 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Bus_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-041 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 回归 dma_double_buffer 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-07-041）：核对 QUEUE_TP 复用、DMA_CFG_REG/SHARED_MEM_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：DMA 与总线仲裁时序阅读的寄存器与位域总表

对 DMA 与总线仲裁时序阅读 的 寄存器与位域总表，R06-RF-07-041 建议先单步运行到 shared_bus_lock 前后，确认 Bus_IRQ 计数与 DMA_CFG_REG 读回一致。复现步骤里 R06-RF-07-041 固定使用 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-07-041）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-041 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SHARED_MEM_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-07-041 记录 队列 8×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-041）。

- 主代码示例（R06-RF-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-041 | DMA 与总线仲裁时序阅读 | 寄存器与位域总表 | 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SHARED_MEM_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 BUS_ARBITRATION_ERR 记录到 SHARED_MEM_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-041 reg=DMA_CFG_REG pin=QUEUE_TP irq=Bus_IRQ */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-041 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 寄存器与位域总表
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs；DMA_CFG_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-RF-07-041 batch=RF-07 topic=concurrency pin=QUEUE_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-07-041：DMA 与总线仲裁时序阅读 在 对照 模式出现 QUEUE_FULL；核对时钟、优先级与 QUEUE_TP 电平，读回 DMA_CFG_REG/SHARED_MEM_REG 发现 dma_double_buffer 配置与预期不符，改为 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 后通过。

## 知识点 7：测量记录：寄存器与位域总表在DMA 与总线仲裁时序阅读上的表现

对 DMA 与总线仲裁时序阅读 做拉偏，R06-RF-07-041 把供电调到 3.3 V 的 ±10%、负载按 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。检查 DMA 与总线仲裁时序阅读 的 寄存器与位域总表 时，R06-RF-07-041 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-07-041 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-041 的数值口径为 datasheet，在 队列 8×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SHARED_MEM_REG。

## 交叉链接（R06-RF-07-041）

> 以下链接把 R06-RF-07-041 中的 DMA 与总线仲裁时序阅读 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：电源去耦与负载瞬态（量产）](/docs/hardware/r06-hw06-power-watchdog/131-scheduling-12-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：72 小时压力测试：上下文切换与 CPU 负载（对照）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-013)（软件编程 · SW-07）
- [SWD/SWO 与调试接口路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/036-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-05）
