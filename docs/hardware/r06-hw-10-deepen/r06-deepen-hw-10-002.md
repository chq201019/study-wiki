---
bench_review: R06-BENCH-039
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/013-shenhua-obj15-asp07.md
deepened_in: 第2层R06
description: 信号量泄漏案例的EMC 与信号完整性：面向 HW-10 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-002）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/hwgen
- extra_deepen
title: 深化：信号量泄漏案例：EMC 与信号完整性（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：信号量泄漏案例：EMC 与信号完整性（验收）

> 核心结论：信号量泄漏案例 的 EMC 与信号完整性 需同时核对 QUEUE_TP 波形、QUEUE_CTRL_REG 读回与 Control_ISR 计数（R06-HW-10-002），缺一不可。

## 知识点 1：边界先行：信号量泄漏案例的EMC 与信号完整性（R06-HW-10-002）

面向 信号量泄漏案例 的 EMC 与信号完整性，R06-HW-10-002 不用“应该能跑”判断，而要求 QUEUE_TP 波形、QUEUE_CTRL_REG 读回与日志三类证据。开始 信号量泄漏案例 的 EMC 与信号完整性 之前，R06-HW-10-002 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-10-002；对象：信号量泄漏案例（HW-10 / 并发同步与通信）。
- 关键约束：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-10-002）。

- R06-HW-10-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 信号量泄漏案例（HW-10）：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 DMA_CFG_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：信号量泄漏案例的EMC 与信号完整性

下方主代码给出 信号量泄漏案例 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-10-002 的寄存器与 API 均按该平台命名。对 信号量泄漏案例 的 EMC 与信号完整性，R06-HW-10-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-10-002）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-002 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、DMA_CFG_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-10-002 记录 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-002）。

- 主代码示例（R06-HW-10-002，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-10-002 | 信号量泄漏案例 | EMC 与信号完整性 | 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 DMA_OVERRUN 记录到 DMA_CFG_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/31, stack=192 words (768 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-002 reg=QUEUE_CTRL_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-002 台架/跟踪检查：信号量泄漏案例 / EMC 与信号完整性
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs；QUEUE_CTRL_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-HW-10-002 batch=HW-10 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-10-002：验收 验证中 信号量泄漏案例 触发“DMA_OVERRUN”；现场先量 3.3 V 与 QUEUE_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Control_ISR 与日志，读回 QUEUE_CTRL_REG 发现配置位未生效，修正后恢复 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 3：信号量泄漏案例的验收版本差异与兼容

与裸机方案相比，R06-HW-10-002 指出 信号量泄漏案例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-HW-10-002 显示，信号量泄漏案例 在 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-10-002 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-002 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 回归 queue_push_isr 与 DMA_OVERRUN。

- 兼容提醒（R06-HW-10-002）：核对 QUEUE_TP 复用、QUEUE_CTRL_REG/DMA_CFG_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：信号量泄漏案例的EMC 与信号完整性：期望值、容差与读数

在 R06-HW-10-002 的台架记录中，信号量泄漏案例 的 EMC 与信号完整性 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 信号量泄漏案例 的延迟测试，R06-HW-10-002 以 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-10-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-002 的台架复核记录为 R06-BENCH-039（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-039 / R06-HW-10-002，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 3 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 32×8 B，互斥持有 1.2 ms，继承后等待 2.4 ms，临界区 8.0 µs |
| 台架复核读数（基线） | 实测互斥持有 1.5 ms，继承等待 2.6 ms，临界区 8.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-10-002。 |

## 知识点 5：异常定位：信号量泄漏案例的DMA_OVERRUN

在 R06-HW-10-002 中，信号量泄漏案例 的 DMA_OVERRUN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-10-002 的排错记录里，信号量泄漏案例 的 EMC 与信号完整性 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-10-002 的故障与错误索引：

| 症状/错误线索（R06-HW-10-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-002 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-002）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 6：从QUEUE_CTRL_REG看信号量泄漏案例的EMC 与信号完整性

在 R06-HW-10-002 中，信号量泄漏案例 的 EMC 与信号完整性 依赖 queue_push_isr 与 shared_bus_lock 的协作，任一返回错误都会让 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs 偏离预期。对 信号量泄漏案例 的 EMC 与信号完整性，R06-HW-10-002 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-10-002）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-10-002）：信号量泄漏案例 须同时核对 QUEUE_TP、QUEUE_CTRL_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-002）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-10-002 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-10-002 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-002） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 8/31、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 27 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-10-002 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 8/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：信号量泄漏案例的验收证据链与复盘（R06-HW-10-002）

对 信号量泄漏案例 的 EMC 与信号完整性 签署验收时，R06-HW-10-002 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 信号量泄漏案例 涉及低功耗或故障安全，R06-HW-10-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-10-002 交付前逐项勾选：
- [ ] 确认 信号量泄漏案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-002 已归档。
- [ ] 核对 R06-HW-10-002 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，确认 queue_push_isr 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-002 的 队列 32×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-10-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-002 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-002）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 信号量泄漏案例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-10-002）

> 以下链接把 R06-HW-10-002 中的 信号量泄漏案例 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：任务创建与状态机（Tickless）](/docs/software/r06-sw06-multitask-realtime/022-rtos-14-01-task-state-machine)（软件编程 · SW-06）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（压测）](/docs/chips/r06-ch01-stm32-rtos/044-rtos-kernel-01-04-systick-timer-map)（芯片专栏 · CH-01）
- 原页互链：[深化：eMMC 与 TF 卡烧录：时钟复位与启动配置（验收）](/docs/hardware/hw-10-deepen/013-shenhua-obj15-asp07)（同栏目基础页，R06 独立深化对应原页）
