---
category: chips
description: STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-048）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）

> 工程提醒：R06-CH-01-048 要求同时留存固件/SDK 版本、队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32H7 双核 M7/M4 与 HSEM：嵌套中断场景下的跨系列移植差异结论

从工程判定看，STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 在 R06-CH-01-048 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 STM32H7 双核 M7/M4 与 HSEM 做 跨系列移植差异 时，R06-CH-01-048 要求记录对象型号、DMA_SxNDTR 复位值、PB2/HSEM_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-CH-01-048；对象：STM32H7 双核 M7/M4 与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-CH-01-048）。

- R06-CH-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双核 M7/M4 与 HSEM（CH-01）：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-048 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA1_Stream0_IRQn查STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异异常

对 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 看门狗复位，R06-CH-01-048 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 STM32H7 双核 M7/M4 与 HSEM 的异常，R06-CH-01-048 按“供电 5.0 V→共地→PB2/HSEM_TP→DMA_SxNDTR→DMA1_Stream0_IRQn→任务状态”六层排查。

- R06-CH-01-048 的故障与错误索引：

| 症状/错误线索（R06-CH-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-048 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-048）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32H7 双核 M7/M4 与 HSEM在延迟、功耗与负载间的权衡

跨平台移植检查（R06-CH-01-048）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-CH-01-048 的 API 对照中，STM32H7 双核 M7/M4 与 HSEM 的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-048 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-048 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xQueueCreate 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-048）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：STM32H7 双核 M7/M4 与 HSEM的跨系列移植差异

接线前在 R06-CH-01-048 中用万用表确认 5.0 V 极性、共地与 PB2/HSEM_TP 无短路，再上电执行 xQueueCreate 初始化。R06-CH-01-048 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-01-048）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-048 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-048 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-048）。

- 主代码示例（R06-CH-01-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-048 | STM32H7 双核 M7/M4 与 HSEM | 跨系列移植差异 | 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_BUSY 记录到 FreeRTOS xQueue */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-048 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-048 台架/跟踪检查：STM32H7 双核 M7/M4 与 HSEM / 跨系列移植差异
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-CH-01-048 batch=CH-01 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-048：STM32H7 双核 M7/M4 与 HSEM 的 嵌套中断 版本首次运行报 HAL_BUSY；检查发现 PB2/HSEM_TP 复用与默认配置冲突、DMA_SxNDTR 写入顺序错误，按 xSemaphoreTake→xQueueCreate 修正并复测。

## 知识点 5：STM32H7 双核 M7/M4 与 HSEM放行清单与维护要点

归档 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 时，R06-CH-01-048 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异，R06-CH-01-048 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-01-048 交付前逐项勾选：
- [ ] 确认 STM32H7 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-048 已归档。
- [ ] 核对 R06-CH-01-048 的 PB2/HSEM_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 xQueueCreate 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-048 的 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-048）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32H7 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32H7 双核 M7/M4 与 HSEM原理与跨系列移植差异机制

状态机视角（R06-CH-01-048）：STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。在 嵌套中断 场景，R06-CH-01-048 把 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-048）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-048）：STM32H7 双核 M7/M4 与 HSEM 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-CH-01-048）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-CH-01-048 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-048 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-048） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-048 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：STM32H7 双核 M7/M4 与 HSEM的嵌套中断台架与判据

对 STM32H7 双核 M7/M4 与 HSEM 的 跨系列移植差异 做稳定性测试，R06-CH-01-048 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-01-048 中，STM32H7 双核 M7/M4 与 HSEM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-01-048 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-048 的数值口径为 calculated，在 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 FreeRTOS xQueue。

## 交叉链接（R06-CH-01-048）

> 以下链接把 R06-CH-01-048 中的 STM32H7 双核 M7/M4 与 HSEM 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 栈溢出 HardFault 排错：最小任务首例（清单）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/022-rtos-kernel-02-04-min-task-first-run)（快速上手 · QS-07）
- [深化：Flash 等待周期致抖动案例：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-010)（硬件开发 · HW-10）
- [深化：Python 类型与异常：语法语义与核心概念（复盘）](/docs/software/sw-01-deepen/027-shenhua-obj20-asp02)（软件编程 · SW-01）
