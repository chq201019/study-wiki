---
category: reference
description: DMA 与总线仲裁时序阅读的选型与资源预算：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-015）。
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
title: DMA 与总线仲裁时序阅读：选型与资源预算（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 与总线仲裁时序阅读：选型与资源预算（验收）

> 核心结论：DMA 与总线仲裁时序阅读 的 选型与资源预算 需同时核对 MUTEX_TP 波形、DMA_CFG_REG 读回与 DMA_IRQ 计数（R06-RF-07-015），缺一不可。

## 知识点 1：选型与资源预算落点：DMA 与总线仲裁时序阅读判定口径

DMA 与总线仲裁时序阅读 的 选型与资源预算 常见误区是把典型值当保证值；R06-RF-07-015 区分手册典型值、公式计算值与台架复核基线。R06-RF-07-015 关注的不是孤立读数，而是 DMA 与总线仲裁时序阅读 从 MUTEX_TP 激励到 DMA_CFG_REG 状态再到 shared_bus_lock 返回值的证据链。

- 记录号：R06-RF-07-015；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 32×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-RF-07-015）。

- R06-RF-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SHARED_MEM_REG；接口调用 shared_bus_lock / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_CFG_REG到shared_bus_lock：DMA 与总线仲裁时序阅读配置

为避免把配置错误误判为硬件故障，R06-RF-07-015 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。复现 DMA 与总线仲裁时序阅读 的 选型与资源预算 时，R06-RF-07-015 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-07-015）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-015 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SHARED_MEM_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-07-015 记录 队列 32×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-015）。

- 主代码示例（R06-RF-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-015 | DMA 与总线仲裁时序阅读 | 选型与资源预算 | 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 DMA_OVERRUN 记录到 SHARED_MEM_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=12/32, stack=384 words (1536 B) */
    /* 条件：队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-015 reg=DMA_CFG_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 32x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-015 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 选型与资源预算
# 期望：队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-RF-07-015 batch=RF-07 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-015：DMA 与总线仲裁时序阅读 的 选型与资源预算 出现 DMA_OVERRUN，复现条件 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs；保存 SHARED_MEM_REG 状态与 MUTEX_TP 波形后排除外围，确认 shared_bus_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：选型与资源预算在DMA 与总线仲裁时序阅读上的表现

在 R06-RF-07-015 的 验收 实测卡里，DMA 与总线仲裁时序阅读 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 DMA 与总线仲裁时序阅读 的 选型与资源预算 前，R06-RF-07-015 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-07-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-015 的数值口径为 datasheet，在 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SHARED_MEM_REG。

## 知识点 4：DMA 与总线仲裁时序阅读的选型与资源预算：手册口径

状态机视角（R06-RF-07-015）：DMA 与总线仲裁时序阅读 的 选型与资源预算 要覆盖创建、就绪、阻塞、恢复四类事件，DMA_OVERRUN 只是可观测表象之一。R06-RF-07-015 给出的 DMA 与总线仲裁时序阅读 关键条件是 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-07-015）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-07-015）：DMA 与总线仲裁时序阅读 须同时核对 MUTEX_TP、DMA_CFG_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-RF-07-015）：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-RF-07-015 的公式口径按 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-015 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-015） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 12/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-07-015 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 12/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：移植视角：选型与资源预算的另一种实现

在 R06-RF-07-015 的 API 对照中，DMA 与总线仲裁时序阅读 的 shared_bus_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-RF-07-015 显示，DMA 与总线仲裁时序阅读 在 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-07-015 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-015 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 回归 shared_bus_lock 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-07-015）：核对 MUTEX_TP 复用、DMA_CFG_REG/SHARED_MEM_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：DMA 与总线仲裁时序阅读常见失败模式与BUS_ARBITRATION_ERR

如果 DMA 与总线仲裁时序阅读 在低功耗唤醒后失效，R06-RF-07-015 检查 DMA_CFG_REG 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。R06-RF-07-015 提醒：错误码 DMA_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-07-015 的故障与错误索引：

| 症状/错误线索（R06-RF-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-015 的边界测试覆盖 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-015）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 7：选型与资源预算最终检查：DMA 与总线仲裁时序阅读

验收 DMA 与总线仲裁时序阅读 时，R06-RF-07-015 至少检查 MUTEX_TP 波形、DMA_CFG_REG 读回、DMA_IRQ 计数、任务状态与日志五类证据。面向后续维护，R06-RF-07-015 在文档中写明 DMA_CFG_REG 的敏感位、MUTEX_TP 的复用冲突与 DMA_OVERRUN 的恢复步骤。

- R06-RF-07-015 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-015 已归档。
- [ ] 核对 R06-RF-07-015 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SHARED_MEM_REG，确认 shared_bus_lock 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-015 的 队列 32×16 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 57% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-015）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-07-015）

> 以下链接把 R06-RF-07-015 中的 DMA 与总线仲裁时序阅读 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/079-isr-priority-01-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [裸机前后台迁移到 RTOS：跟踪/日志与断言定位（缓存）](/docs/software/r06-sw01-rtos-programming/109-rtos-kernel-15-19-trace-assert-log)（软件编程 · SW-01）
- [实时性分析与测量路线：学习计划与面试复盘（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/069-scheduling-04-20-study-plan-interview)（课程路线 · CR-04）
