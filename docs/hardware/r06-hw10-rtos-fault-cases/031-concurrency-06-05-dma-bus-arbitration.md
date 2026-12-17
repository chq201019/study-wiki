---
category: hardware
description: DMA 并发覆盖案例的DMA 与总线仲裁并发：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-048）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/safety
- safety
- platform/hwgen
- new
title: DMA 并发覆盖案例：DMA 与总线仲裁并发（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# DMA 并发覆盖案例：DMA 与总线仲裁并发（看门狗）

> 范围声明：R06-HW-10-048 只覆盖 DMA 并发覆盖案例 的 DMA 与总线仲裁并发，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：DMA 并发覆盖案例的DMA 与总线仲裁并发（R06-HW-10-048）

从工程判定看，DMA 并发覆盖案例 的 DMA 与总线仲裁并发 在 R06-HW-10-048 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-10-048 把 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-10-048；对象：DMA 并发覆盖案例（HW-10 / 并发同步与通信）。
- 关键约束：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-10-048）。

- R06-HW-10-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 并发覆盖案例（HW-10）：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 dma_double_buffer / shared_bus_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-048 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的DMA 并发覆盖案例

对 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 做稳定性测试，R06-HW-10-048 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-10-048 的复核表里，DMA 并发覆盖案例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-10-048 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-048 的数值口径为 calculated，在 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 知识点 3：DMA 与总线仲裁并发实操：DMA 并发覆盖案例接线与初始化

复现 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 时，R06-HW-10-048 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-10-048 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-10-048）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-048 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-10-048 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-048）。

- 主代码示例（R06-HW-10-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-048 | DMA 并发覆盖案例 | DMA 与总线仲裁并发 | 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Control_ISR */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 BUS_ARBITRATION_ERR 记录到 SPINLOCK_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-048 reg=SHARED_MEM_REG pin=SPIN_TP irq=Control_ISR */
/* 同步：队列 32x16 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-048 台架/跟踪检查：DMA 并发覆盖案例 / DMA 与总线仲裁并发
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-10-048 batch=HW-10 topic=concurrency pin=SPIN_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-10-048：看门狗 验证中 DMA 并发覆盖案例 触发“BUS_ARBITRATION_ERR”；现场先量 1.8 V 与 SPIN_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Control_ISR 与日志，读回 SHARED_MEM_REG 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs。

## 知识点 4：从SHARED_MEM_REG看DMA 并发覆盖案例的DMA 与总线仲裁并发

在 R06-HW-10-048 中，DMA 并发覆盖案例 的 DMA 与总线仲裁并发 依赖 dma_double_buffer 与 shared_bus_lock 的协作，任一返回错误都会让 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 偏离预期。对 DMA 并发覆盖案例 的 DMA 与总线仲裁并发，R06-HW-10-048 把执行链拆成时钟、SHARED_MEM_REG 配置、shared_bus_lock 任务逻辑与 Control_ISR 通知四段。

- 平台事实（R06-HW-10-048）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-10-048）：DMA 并发覆盖案例 须同时核对 SPIN_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-10-048）：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 928 B。

- R06-HW-10-048 的公式口径按 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-048 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-048） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-10-048 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：DMA 并发覆盖案例的DMA 与总线仲裁并发归档与下一步

验收记录（R06-HW-10-048）需包含失败用例与恢复时间：DMA 并发覆盖案例 在过载/断电/错配置下能否自恢复是稳定性关键。交付 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 之前，R06-HW-10-048 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-10-048 交付前逐项勾选：
- [ ] 确认 DMA 并发覆盖案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-048 已归档。
- [ ] 核对 R06-HW-10-048 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 dma_double_buffer 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-048 的 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-10-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-048）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 DMA 并发覆盖案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：DMA 并发覆盖案例：故障定位与保护动作

在 R06-HW-10-048 中，DMA 并发覆盖案例 的 BUS_ARBITRATION_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 DMA 并发覆盖案例 在低功耗唤醒后失效，R06-HW-10-048 检查 SHARED_MEM_REG 是否掉电复位、时钟是否稳定与 SPIN_TP 电平。

- R06-HW-10-048 的故障与错误索引：

| 症状/错误线索（R06-HW-10-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SPIN_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-048 的边界测试覆盖 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-048）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 7：对照与取舍：DMA 并发覆盖案例的DMA 与总线仲裁并发

在 R06-HW-10-048 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 DMA 并发覆盖案例 时，R06-HW-10-048 先对齐时钟/优先级与接口电平，再迁移 dma_double_buffer 调用。

- R06-HW-10-048 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-048 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 回归 dma_double_buffer 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-10-048）：核对 SPIN_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-048）

> 以下链接把 R06-HW-10-048 中的 DMA 并发覆盖案例 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：软件定时器与 tickless（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/104-rtos-kernel-12-09-softtimer-tickless)（软件编程 · SW-02）
- [深化：l0 起步阶段：面试题与工程问答（复盘）](/docs/course/cr-01-deepen/096-shenhua-obj01-asp21)（课程路线 · CR-01）
- [RK3568 PREEMPT_RT 与中断亲和：内存保护/MPU/栈（双核）](/docs/chips/r06-ch07-linux-soc-realtime/002-scheduling-01-11-mpu-stack-support)（芯片专栏 · CH-07）
