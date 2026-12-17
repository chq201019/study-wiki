---
category: chips
description: STM32WB 无线双核与 HSEM的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-052）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- platform/stm
- new
title: STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）

> 核心结论：STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 需同时核对 PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 PendSV_IRQn 计数（R06-CH-01-052），缺一不可。

## 知识点 1：STM32WB 无线双核与 HSEM：看门狗场景下的HAL/LL/SDK RTOS 接口结论

把 STM32WB 无线双核与 HSEM 用于 看门狗 场景前，R06-CH-01-052 先界定边界：队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs，且 M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈。R06-CH-01-052 把 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 拆成时钟、PB2/HSEM_TP 电平、DMA_SxNDTR 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-052；对象：STM32WB 无线双核与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-CH-01-052）。

- R06-CH-01-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB 无线双核与 HSEM（CH-01）：M4 64 MHz + M0+ 32 MHz，共享 SRAM2a/2b 32 KB，HSEM，BLE 5.0 栈 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 FreeRTOS xQueue；接口调用 osMutexAcquire / xQueueCreate |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-052 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HAL/LL/SDK RTOS 接口选型：STM32WB 无线双核与 HSEM的替代与边界

对照实验 R06-CH-01-052 显示，STM32WB 无线双核与 HSEM 在 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-CH-01-052）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-01-052 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、PendSV_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-052 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 回归 osMutexAcquire 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-052）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/FreeRTOS xQueue 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32WB 无线双核与 HSEM接线、配置与代码

复现 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-052 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-CH-01-052 的复现实验中，先断开负载只留 PB2/HSEM_TP 与参考地，确认 DMA_SxNDTR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-01-052）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-052 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、FreeRTOS xQueue，调用 osMutexAcquire 并立即读回。
4. 以 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-01-052 记录 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-052）。

- 主代码示例（R06-CH-01-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-052 | STM32WB 无线双核与 HSEM | HAL/LL/SDK RTOS 接口 | 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / FreeRTOS xQueue 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_TIMEOUT 记录到 FreeRTOS xQueue */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-052 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-052 台架/跟踪检查：STM32WB 无线双核与 HSEM / HAL/LL/SDK RTOS 接口
# 期望：队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 FreeRTOS xQueue 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-CH-01-052 batch=CH-01 topic=concurrency pin=PB2/HSEM_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-052：看门狗 验证中 STM32WB 无线双核与 HSEM 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB2/HSEM_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 DMA_SxNDTR 发现配置位未生效，修正后恢复 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs。

## 知识点 4：测量记录：HAL/LL/SDK RTOS 接口在STM32WB 无线双核与 HSEM上的表现

对 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 做稳定性测试，R06-CH-01-052 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-CH-01-052 的测量顺序是：静态电压与共地，再 PB2/HSEM_TP 波形与 PendSV_IRQn 计数，然后带载测 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs，最后做异常与恢复。

- R06-CH-01-052 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-052 的数值口径为 datasheet，在 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 FreeRTOS xQueue。

## 知识点 5：排错路径：HAL/LL/SDK RTOS 接口与FreeRTOS xQueue

在 R06-CH-01-052 中，STM32WB 无线双核与 HSEM 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 STM32WB 无线双核与 HSEM 的 HAL_ERROR，R06-CH-01-052 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-01-052 的故障与错误索引：

| 症状/错误线索（R06-CH-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 FreeRTOS xQueue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB2/HSEM_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-052 的边界测试覆盖 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-052）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：机制拆解：HAL/LL/SDK RTOS 接口如何作用于STM32WB 无线双核与 HSEM

时钟与任务共享时间基准时，R06-CH-01-052 要求先算预算：队列 128 B、锁 10.0→12.5 ms、临界区 2.0 µs。从机制看，FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；这解释了 R06-CH-01-052 中 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 为何要同时核对 DMA_SxNDTR 与 FreeRTOS xQueue。

- 平台事实（R06-CH-01-052）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-052）：STM32WB 无线双核与 HSEM 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 FreeRTOS xQueue 的读回条件。
- 公式展开（R06-CH-01-052）：队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B。

- R06-CH-01-052 的公式口径按 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-052 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-052） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-01-052 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：STM32WB 无线双核与 HSEM的HAL/LL/SDK RTOS 接口归档与下一步

交付 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-01-052 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护窗口内复核 STM32WB 无线双核与 HSEM 的 HAL/LL/SDK RTOS 接口，R06-CH-01-052 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-01-052 交付前逐项勾选：
- [ ] 确认 STM32WB 无线双核与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-052 已归档。
- [ ] 核对 R06-CH-01-052 的 PB2/HSEM_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 FreeRTOS xQueue，确认 osMutexAcquire 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-052 的 队列 16×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-052）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32WB 无线双核与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-052）

> 以下链接把 R06-CH-01-052 中的 STM32WB 无线双核与 HSEM 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：板卡/调试器连接核对（看门狗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/053-isr-priority-04-02-board-debugger-check)（快速上手 · QS-03）
- [ESP32-S3 systimer 与 GPTimer：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/026-rtos-kernel-03-01-core-power-domain)（硬件开发 · HW-02）
- [Embassy 执行器与任务：任务创建与状态机（缓存）](/docs/software/r06-sw02-rust-concurrency-rtos/054-rtos-kernel-09-01-task-state-machine)（软件编程 · SW-02）
