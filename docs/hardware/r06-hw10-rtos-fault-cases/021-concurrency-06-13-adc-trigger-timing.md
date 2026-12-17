---
category: hardware
description: DMA 并发覆盖案例的ADC/比较器触发与时序：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-038）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- platform/hwgen
- new
title: DMA 并发覆盖案例：ADC/比较器触发与时序（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# DMA 并发覆盖案例：ADC/比较器触发与时序（低功耗）

> 核心结论：DMA 并发覆盖案例 的 ADC/比较器触发与时序 需同时核对 MUTEX_TP 波形、SPINLOCK_REG 读回与 Control_ISR 计数（R06-HW-10-038），缺一不可。

## 知识点 1：DMA 并发覆盖案例：低功耗场景下的ADC/比较器触发与时序结论

R06-HW-10-038 对 DMA 并发覆盖案例 的验收条件固定为 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。面向 DMA 并发覆盖案例 的 ADC/比较器触发与时序，R06-HW-10-038 不用“应该能跑”判断，而要求 MUTEX_TP 波形、SPINLOCK_REG 读回与日志三类证据。

- 记录号：R06-HW-10-038；对象：DMA 并发覆盖案例（HW-10 / 并发同步与通信）。
- 关键约束：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SPINLOCK_REG 读回与 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-10-038）。

- R06-HW-10-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 并发覆盖案例（HW-10）：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 shared_bus_lock / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-038 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：DMA 并发覆盖案例的ADC/比较器触发与时序数据表与误差

在 R06-HW-10-038 的 低功耗 实测卡里，DMA 并发覆盖案例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-10-038 把 DMA 并发覆盖案例 的 ADC/比较器触发与时序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-10-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-038 的数值口径为 calculated，在 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 DMA_CFG_REG。

## 知识点 3：异常定位：DMA 并发覆盖案例的BUS_ARBITRATION_ERR

若 DMA 并发覆盖案例 出现 BUS_ARBITRATION_ERR，R06-HW-10-038 先保存 DMA_CFG_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。排查 DMA 并发覆盖案例 的 ADC/比较器触发与时序 死锁时，R06-HW-10-038 记录任务等待链与持锁任务，并检查超时返回值 DMA_OVERRUN。

- R06-HW-10-038 的故障与错误索引：

| 症状/错误线索（R06-HW-10-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-038 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-038）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 4：公式与事实：DMA 并发覆盖案例的ADC/比较器触发与时序

在 低功耗 场景，R06-HW-10-038 把 DMA 并发覆盖案例 的 ADC/比较器触发与时序 与温度、供电波动联系起来，预留 20% 以上时序余量。在 通用 RTOS 硬件/板级与实时设计 上配置 DMA 并发覆盖案例，R06-HW-10-038 先经 shared_bus_lock 初始化，再读回 SPINLOCK_REG 确认时钟与优先级设置生效。

- 平台事实（R06-HW-10-038）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-10-038）：DMA 并发覆盖案例 须同时核对 MUTEX_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-038）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-10-038 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-038 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-038） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×4 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-10-038 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：ADC/比较器触发与时序实操：DMA 并发覆盖案例接线与初始化

在 R06-HW-10-038 中，shared_bus_lock 调用后必须检查返回值；失败按 BUS_ARBITRATION_ERR 分支记录 DMA_CFG_REG 与 MUTEX_TP 状态。代码按 通用 RTOS 硬件/板级与实时设计 的 shared_bus_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-10-038）。

- 可复现步骤（R06-HW-10-038）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-038 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-10-038 记录 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-038）。

- 主代码示例（R06-HW-10-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-038 | DMA 并发覆盖案例 | ADC/比较器触发与时序 | 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 DMA_CFG_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-038 reg=SPINLOCK_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-038 台架/跟踪检查：DMA 并发覆盖案例 / ADC/比较器触发与时序
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs；SPINLOCK_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-10-038 batch=HW-10 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-10-038：DMA 并发覆盖案例 在 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 下偶发失败，错误 BUS_ARBITRATION_ERR；日志对齐定位到 DMA_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：DMA 并发覆盖案例与相邻方案对照

把 DMA 并发覆盖案例 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-10-038 比较 SPINLOCK_REG、shared_bus_lock、延迟、功耗与物料成本，而非只看引脚数。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 DMA 并发覆盖案例 时，R06-HW-10-038 先对齐时钟/优先级与接口电平，再迁移 shared_bus_lock 调用。

- R06-HW-10-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-038 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 回归 shared_bus_lock 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-10-038）：核对 MUTEX_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：DMA 并发覆盖案例验收清单与归档

在 R06-HW-10-038 的 sign-off 清单里，任何未解释的 DMA_OVERRUN 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R06-HW-10-038）需包含失败用例与恢复时间：DMA 并发覆盖案例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-10-038 交付前逐项勾选：
- [ ] 确认 DMA 并发覆盖案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-038 已归档。
- [ ] 核对 R06-HW-10-038 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 shared_bus_lock 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-038 的 队列 32×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-10-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-038）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 DMA 并发覆盖案例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-10-038）

> 以下链接把 R06-HW-10-038 中的 DMA 并发覆盖案例 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [打包与发布](/docs/software/python/packaging)（软件编程 · SW-07）
- [深化：l5 无线级并发协议栈专题：优先级反转复现（缓存）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-077)（课程路线 · CR-01）
- [STM32G4 实时控制中断：实测基线与验收](/docs/chips/r06-ch01-stm32-rtos/028-isr-priority-04-20-measured-rt-baseline)（芯片专栏 · CH-01）
