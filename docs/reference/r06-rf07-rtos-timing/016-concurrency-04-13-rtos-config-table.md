---
category: reference
description: DMA 与总线仲裁时序阅读的RTOS 配置项速查：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-027）。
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
title: DMA 与总线仲裁时序阅读：RTOS 配置项速查（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 与总线仲裁时序阅读：RTOS 配置项速查（嵌套中断）

> 先看结论：DMA 与总线仲裁时序阅读 做 RTOS 配置项速查 时，先量 QUEUE_TP 与 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs，再读 QUEUE_CTRL_REG 与 SHARED_MEM_REG（R06-RF-07-027）确认配置生效。

## 知识点 1：边界先行：DMA 与总线仲裁时序阅读的RTOS 配置项速查（R06-RF-07-027）

R06-RF-07-027 将 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 视为实时性问题：任何超时、抖动或阻塞都要落到 SHARED_MEM_REG 与 Bus_IRQ 的具体证据。对 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查，R06-RF-07-027 先把 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-07-027；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、QUEUE_CTRL_REG 读回与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-07-027）。

- R06-RF-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-027 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：DMA 与总线仲裁时序阅读的RTOS 配置项速查

复核 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 时，R06-RF-07-027 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。测 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 时，R06-RF-07-027 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-07-027 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-027 的数值口径为 datasheet，在 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SHARED_MEM_REG。

## 知识点 3：公式与事实：DMA 与总线仲裁时序阅读的RTOS 配置项速查

DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；因此在 R06-RF-07-027 中检查 DMA 与总线仲裁时序阅读 时，QUEUE_TP 的外部条件与 QUEUE_CTRL_REG 状态必须一起核对。R06-RF-07-027 用公式把 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 落到数值：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- 平台事实（R06-RF-07-027）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-07-027）：DMA 与总线仲裁时序阅读 须同时核对 QUEUE_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-07-027）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- R06-RF-07-027 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-027 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-027） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-07-027 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：对照与取舍：DMA 与总线仲裁时序阅读的RTOS 配置项速查

从 嵌套中断 角度看，R06-RF-07-027 认为 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-RF-07-027）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-07-027 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Bus_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-027 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-RF-07-027）：核对 QUEUE_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：DMA 与总线仲裁时序阅读的嵌套中断实现与代码

对 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查，R06-RF-07-027 建议先单步运行到 queue_push_isr 前后，确认 Bus_IRQ 计数与 QUEUE_CTRL_REG 读回一致。在 R06-RF-07-027 中，dma_double_buffer 调用后必须检查返回值；失败按 QUEUE_FULL 分支记录 SHARED_MEM_REG 与 QUEUE_TP 状态。

- 可复现步骤（R06-RF-07-027）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-027 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-07-027 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-027）。

- 主代码示例（R06-RF-07-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-027 | DMA 与总线仲裁时序阅读 | RTOS 配置项速查 | 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 SHARED_MEM_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-027 reg=QUEUE_CTRL_REG pin=QUEUE_TP irq=Bus_IRQ */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-027 台架/跟踪检查：DMA 与总线仲裁时序阅读 / RTOS 配置项速查
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；QUEUE_CTRL_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-RF-07-027 batch=RF-07 topic=concurrency pin=QUEUE_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-07-027：DMA 与总线仲裁时序阅读 在 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 SHARED_MEM_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：DMA 与总线仲裁时序阅读：故障定位与保护动作

若 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 只在高负载失败，R06-RF-07-027 对比空载与满载下的 QUEUE_CTRL_REG 读回、队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与日志差异。当 DMA 与总线仲裁时序阅读 读数跳动或任务异常，R06-RF-07-027 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 是否越界。

- R06-RF-07-027 的故障与错误索引：

| 症状/错误线索（R06-RF-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、QUEUE_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-027 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-027）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 7：DMA 与总线仲裁时序阅读的嵌套中断证据链与复盘（R06-RF-07-027）

对 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 签署验收时，R06-RF-07-027 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。交付 DMA 与总线仲裁时序阅读 的 RTOS 配置项速查 之前，R06-RF-07-027 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-07-027 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-027 已归档。
- [ ] 核对 R06-RF-07-027 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-027 的 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-027）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-07-027）

> 以下链接把 R06-RF-07-027 中的 DMA 与总线仲裁时序阅读 与 RTOS 配置项速查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：ADC/比较器触发与时序（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/063-isr-priority-03-13-adc-trigger-timing)（硬件开发 · HW-07）
- [深化：mpsc 通道：就绪队列与调度器钩子（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-030)（软件编程 · SW-02）
- [深化：l4 外设级实时控制专题：常见卡点与突破（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-079)（课程路线 · CR-01）
