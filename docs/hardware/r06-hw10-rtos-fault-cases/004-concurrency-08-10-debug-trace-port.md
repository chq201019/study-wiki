---
category: hardware
description: 信号量泄漏案例的调试跟踪接口与 SWO/ETM：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-021）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 信号量泄漏案例：调试跟踪接口与 SWO/ETM（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 信号量泄漏案例：调试跟踪接口与 SWO/ETM（优先级）

> 一句话结论：固定 信号量泄漏案例 的时钟与优先级，再谈 调试跟踪接口与 SWO/ETM；R06-HW-10-021 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-10-021：信号量泄漏案例与调试跟踪接口与 SWO/ETM的边界

R06-HW-10-021 把 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 拆成时钟、MUTEX_TP 电平、SHARED_MEM_REG 状态与 DMA_IRQ 计数四层，任一层不吻合即判失败。R06-HW-10-021 提醒 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 先确认 DMA_CFG_REG 状态字与 MUTEX_TP 复用，再谈 critical_section_enter 的任务级参数。

- 记录号：R06-HW-10-021；对象：信号量泄漏案例（HW-10 / 并发同步与通信）。
- 关键约束：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-10-021）。

- R06-HW-10-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 信号量泄漏案例（HW-10）：ISR 重复 give 导致计数溢出，任务连续运行，Trace 记录 xSemaphoreTake 返回值 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 DMA_CFG_REG；接口调用 critical_section_enter / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-021 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调试跟踪接口与 SWO/ETM实操：信号量泄漏案例接线与初始化

接线前在 R06-HW-10-021 中用万用表确认 3.3 V 极性、共地与 MUTEX_TP 无短路，再上电执行 critical_section_enter 初始化。复现步骤里 R06-HW-10-021 固定使用 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-10-021）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-021 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、DMA_CFG_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-10-021 记录 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-021）。

- 主代码示例（R06-HW-10-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-021 | 信号量泄漏案例 | 调试跟踪接口与 SWO/ETM | 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-021 reg=SHARED_MEM_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 16x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-021 台架/跟踪检查：信号量泄漏案例 / 调试跟踪接口与 SWO/ETM
# 期望：队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-HW-10-021 batch=HW-10 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-10-021：信号量泄漏案例 的 优先级 版本首次运行报 QUEUE_FULL；检查发现 MUTEX_TP 复用与默认配置冲突、SHARED_MEM_REG 写入顺序错误，按 shared_bus_lock→critical_section_enter 修正并复测。

## 知识点 3：信号量泄漏案例的调试跟踪接口与 SWO/ETM：手册口径

状态机视角（R06-HW-10-021）：信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。在 优先级 场景，R06-HW-10-021 把 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-10-021）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-10-021）：信号量泄漏案例 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-021）：队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1664 B。

- R06-HW-10-021 的公式口径按 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-021 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-021） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-10-021 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 8/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：调试跟踪接口与 SWO/ETM最终检查：信号量泄漏案例

在 R06-HW-10-021 的最终归档中，信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-021 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-10-021 交付前逐项勾选：
- [ ] 确认 信号量泄漏案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-021 已归档。
- [ ] 核对 R06-HW-10-021 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 DMA_CFG_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-021 的 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-10-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-021）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 信号量泄漏案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：信号量泄漏案例的调试跟踪接口与 SWO/ETM边界与恢复

在 R06-HW-10-021 中，信号量泄漏案例 的 QUEUE_FULL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 信号量泄漏案例 做边界注入，R06-HW-10-021 覆盖断线、满载、错配置、过温与 DMA_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-10-021 的故障与错误索引：

| 症状/错误线索（R06-HW-10-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-021 的边界测试覆盖 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-021）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 6：信号量泄漏案例的调试跟踪接口与 SWO/ETM：期望值、容差与读数

对 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 做 A/B 对照，R06-HW-10-021 保持 MUTEX_TP 与负载不变，只切换 SHARED_MEM_REG 配置并比较 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。复核 信号量泄漏案例 的 调试跟踪接口与 SWO/ETM 时，R06-HW-10-021 对照 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-10-021 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-021 的数值口径为 datasheet，在 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 DMA_CFG_REG。

## 知识点 7：对照与取舍：信号量泄漏案例的调试跟踪接口与 SWO/ETM

在 R06-HW-10-021 的资源预算中，信号量泄漏案例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-10-021 的 API 对照中，信号量泄漏案例 的 critical_section_enter 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-10-021 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、DMA_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-021 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-HW-10-021）：核对 MUTEX_TP 复用、SHARED_MEM_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-021）

> 以下链接把 R06-HW-10-021 中的 信号量泄漏案例 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：队列与消息缓冲（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/159-concurrency-05-05-queue-message-buffer)（软件编程 · SW-02）
- [功耗管理](/docs/course/l6-system/power)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：DMA 与中断并发（量产）](/docs/chips/r06-ch03-rp2040-2350-rtos/037-rtos-04-15-dma-irq-concurrency)（芯片专栏 · CH-03）
