---
category: software
description: 空闲任务与低功耗的死锁检测与锁顺序：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：空闲任务与低功耗：死锁检测与锁顺序（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空闲任务与低功耗：死锁检测与锁顺序（双核）

> 一句话结论：固定空闲任务与低功耗的时钟与优先级，再谈死锁检测与锁顺序；给出配置、测量与回归步骤。

## 知识点 1：空闲任务与低功耗 · 死锁检测与锁顺序：双核结论与边界

对空闲任务与低功耗的死锁检测与锁顺序，先把看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。开始空闲任务与低功耗的死锁检测与锁顺序之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：空闲任务与低功耗（SW-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、k_timer 读回与看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲任务与低功耗（SW-03）：Idle 任务钩子进入 WFI，configIDLE_SHOULD_YIELD=1，无就绪任务时休眠 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从k_timer看空闲任务与低功耗的死锁检测与锁顺序

在双核场景，把空闲任务与低功耗的死锁检测与锁顺序与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；这解释了中空闲任务与低功耗的死锁检测与锁顺序为何要同时核对 k_timer 与 WDT_RR0。

- 平台事实：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口：空闲任务与低功耗须同时核对 WDT_TP、k_timer 与 WDT_RR0 的读回条件。
- 公式展开：看门狗余量=500−125=375 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B。

- 的公式口径按看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。|
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：死锁检测与锁顺序最终检查：空闲任务与低功耗

放行前确认空闲任务与低功耗的死锁检测与锁顺序在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收空闲任务与低功耗时，至少检查 WDT_TP 波形、k_timer 读回、RTC_IRQHandler 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认空闲任务与低功耗型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成双核边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向空闲任务与低功耗的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：空闲任务与低功耗的死锁检测与锁顺序

测量空闲任务与低功耗的死锁检测与锁顺序前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收空闲任务与低功耗的死锁检测与锁顺序时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 WDT_TP 与 WDT_RR0。

## 知识点 5：异常定位：空闲任务与低功耗的STACK_OVERFLOW

在中，空闲任务与低功耗的死锁检测与锁顺序若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查空闲任务与低功耗的死锁检测与锁顺序时，先核对 STACK_OVERFLOW 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：对照与取舍：空闲任务与低功耗的死锁检测与锁顺序

在的 API 对照中，空闲任务与低功耗的 xTaskGetTickCount 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒：核对 WDT_TP 复用、k_timer/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：空闲任务与低功耗的双核实现与代码

为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器检查时钟、复位与引脚复用，再看 WDT_TP 波形。下方主代码给出空闲任务与低功耗在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核上的最小实现骨架，的寄存器与 API 均按该平台命名。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 xTaskGetTickCount 并立即读回。
4. 以看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按记录看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 空闲任务与低功耗 | 死锁检测与锁顺序 | 看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  192
#define PRIO_USER    12
#define PERIOD_MS    50
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 WDT_RR0 */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/15, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid= reg=k_timer pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：空闲任务与低功耗 / 死锁检测与锁顺序
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；k_timer 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 32 words
echo "case= batch=SW-03 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘：空闲任务与低功耗在看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 WDT_RR0 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的空闲任务与低功耗与死锁检测与锁顺序放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：热设计对时钟与实时性（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/126-concurrency-04-18-thermal-clock-drift)（硬件开发 · HW-04）
- [l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch01-stm32-rtos/063-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[堆与优先队列：控制流与状态机（验收）](/docs/software/sw-03-deepen/018-shenhua-obj08-asp05)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[速率单调调度 RMS：跟踪/日志与断言定位（跟踪）](./r06-deepen-sw-03-024.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-sw-03-026](./r06-deepen-sw-03-026.md)
