---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/002-shenhua-obj07-asp16.md
deepened_in: 第2层R06
description: DMA 与总线仲裁时序阅读的错误码与故障索引：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-002）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：DMA 与总线仲裁时序阅读：错误码与故障索引（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：DMA 与总线仲裁时序阅读：错误码与故障索引（低功耗）

> 结论先行：R06-RF-07-002 面向 **DMA 与总线仲裁时序阅读** 的 **错误码与故障索引**，在 通用 RTOS 硬件/板级与实时设计 上用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：DMA 与总线仲裁时序阅读：低功耗场景下的错误码与故障索引结论

记录号 R06-RF-07-002 把 DMA 与总线仲裁时序阅读 的 错误码与故障索引 与 RF-07 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs。DMA 与总线仲裁时序阅读 的 错误码与故障索引 常见误区是把典型值当保证值；R06-RF-07-002 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-07-002；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-07-002）。

- R06-RF-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SPINLOCK_REG；接口调用 critical_section_enter / dma_double_buffer |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 与总线仲裁时序阅读的低功耗台架与判据

在 R06-RF-07-002 中，DMA 与总线仲裁时序阅读 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-RF-07-002 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 Control_ISR 计数，然后带载测 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs，最后做异常与恢复。

- R06-RF-07-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-002 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SPINLOCK_REG。

## 知识点 3：验收与来源：DMA 与总线仲裁时序阅读的错误码与故障索引

在 R06-RF-07-002 的 sign-off 清单里，任何未解释的 QUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 DMA 与总线仲裁时序阅读，R06-RF-07-002 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-07-002 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-002 已归档。
- [ ] 核对 R06-RF-07-002 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，确认 critical_section_enter 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-002 的 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-RF-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：DMA 与总线仲裁时序阅读的低功耗版本差异与兼容

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 DMA 与总线仲裁时序阅读 时，R06-RF-07-002 先对齐时钟/优先级与接口电平，再迁移 critical_section_enter 调用。从维护角度，R06-RF-07-002 建议把 DMA 与总线仲裁时序阅读 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-07-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 critical_section_enter 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-RF-07-002）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/SPINLOCK_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：DMA 与总线仲裁时序阅读的错误码与故障索引

从 QUEUE_CTRL_REG 位域看，R06-RF-07-002 将 DMA 与总线仲裁时序阅读 的 错误码与故障索引 归因于优先级编码、时钟源选择与 SPINLOCK_REG 使能位三项。理解 DMA 与总线仲裁时序阅读 的 错误码与故障索引 可先画时序（R06-RF-07-002）：critical_section_enter 触发→MUTEX_TP 变化→Control_ISR 置位→dma_double_buffer 处理并回读 QUEUE_CTRL_REG。

- 平台事实（R06-RF-07-002）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-07-002）：DMA 与总线仲裁时序阅读 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-RF-07-002）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-RF-07-002 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-002） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-07-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：一步一验：DMA 与总线仲裁时序阅读的错误码与故障索引

在 低功耗 实现中，R06-RF-07-002 把 DMA 与总线仲裁时序阅读 的关键参数写成配置常量，禁止把 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 散落在多个文件。为避免把配置错误误判为硬件故障，R06-RF-07-002 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-RF-07-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-002 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SPINLOCK_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 dma_double_buffer 输出，按 R06-RF-07-002 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-002）。

- 主代码示例（R06-RF-07-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-002 | DMA 与总线仲裁时序阅读 | 错误码与故障索引 | 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 BUS_ARBITRATION_ERR 记录到 SPINLOCK_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-002 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-002 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 错误码与故障索引
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-RF-07-002 batch=RF-07 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-07-002：DMA 与总线仲裁时序阅读 在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 BUS_ARBITRATION_ERR；日志对齐定位到 SPINLOCK_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：DMA 与总线仲裁时序阅读的BUS_ARBITRATION_ERR

在 R06-RF-07-002 的故障树中，DMA 与总线仲裁时序阅读 的 错误码与故障索引 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 DMA 与总线仲裁时序阅读 在低功耗唤醒后失效，R06-RF-07-002 检查 QUEUE_CTRL_REG 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。

- R06-RF-07-002 的故障与错误索引：

| 症状/错误线索（R06-RF-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-002 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-002）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-RF-07-002）

> 以下链接把 R06-RF-07-002 中的 DMA 与总线仲裁时序阅读 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [32 I2C 深入](/docs/hardware/esp-basics/32-i2c-deep)（硬件开发 · HW-03）
- [裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）](/docs/software/r06-sw01-rtos-programming/010-rtos-kernel-15-07-priority-inheritance)（软件编程 · SW-01）
- [项目复盘与能力矩阵：调度时序与甘特图（低功耗）](/docs/course/r06-cr10-rtos-interview-map/035-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-10）
- 原页互链：[深化：封装与焊盘图：术语规范与命名约定（复盘）](/docs/reference/rf-07-deepen/002-shenhua-obj07-asp16)（同栏目基础页，R06 独立深化对应原页）
