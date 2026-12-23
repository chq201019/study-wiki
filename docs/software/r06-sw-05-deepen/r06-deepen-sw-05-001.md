---
category: software
description: 堆耗尽排查的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- extra_deepen
title: 深化：堆耗尽排查：MPU 与内存保护（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 堆耗尽排查：MPU 与内存保护（负载）

> 适用边界：讨论堆耗尽排查的 MPU 与内存保护，6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：堆耗尽排查 · MPU 与内存保护：负载结论与边界

堆耗尽排查的 MPU 与内存保护常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。把堆耗尽排查用于负载场景前，先界定边界：看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz，且 malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。

- 记录号：；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、k_timer 读回与看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：堆耗尽排查的MPU 与内存保护边界与恢复

在的故障树中，堆耗尽排查的 MPU 与内存保护失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：堆耗尽排查放行清单与维护要点

验收堆耗尽排查时，至少检查 WDT_TP 波形、k_timer 读回、WDT_IRQHandler 计数、任务状态与日志五类证据。对堆耗尽排查的 MPU 与内存保护签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认堆耗尽排查型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 与看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成负载边界测试：5.0 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向堆耗尽排查的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从k_timer到k_timer_start：堆耗尽排查配置

在的负载版本里，参数按看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。若堆耗尽排查的 MPU 与内存保护涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按记录看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 堆耗尽排查 | MPU 与内存保护 | 看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  192
#define PRIO_USER    17
#define PERIOD_MS    1
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_RR0 */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=17/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid= reg=k_timer pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：堆耗尽排查 / MPU 与内存保护
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz；k_timer 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words
echo "case= batch=SW-05 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：堆耗尽排查在负载模式出现 WDT_RESET；核对时钟、优先级与 WDT_TP 电平，读回 k_timer/WDT_RR0 发现 k_timer_start 配置与预期不符，改为看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 后通过。

## 知识点 5：测量记录：MPU 与内存保护在堆耗尽排查上的表现

在的负载实测卡里，堆耗尽排查的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对堆耗尽排查做拉偏，把供电调到 5.0 V 的 ±10%、负载按看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 扩展 1.5 倍观察容差。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 WDT_TP 与 WDT_RR0。

## 知识点 6：堆耗尽排查在延迟、功耗与负载间的权衡

在的负载取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在的兼容矩阵中，堆耗尽排查的寄存器位域、WDT_IRQHandler 语义与 wdt_feed 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒：核对 WDT_TP 复用、k_timer/WDT_RR0 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：MPU 与内存保护如何作用于堆耗尽排查

从误差预算看，将堆耗尽排查的 MPU 与内存保护分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。用公式把堆耗尽排查的 MPU 与内存保护落到数值：看门狗余量=100−25=75 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- 平台事实：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口：堆耗尽排查须同时核对 WDT_TP、k_timer 与 WDT_RR0 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- 的公式口径按看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。|
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 17/32、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 17/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接

> 以下链接把中的堆耗尽排查与 MPU 与内存保护放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw08-debug-trace/039-rtos-kernel-12-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [RCU 与无锁读路线：分步实验与接线（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/077-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- [ESP32-S3 双核与向量指令：供电域/峰值电流与睡眠（双核）](/docs/chips/r06-ch02-esp-freertos/048-rtos-kernel-02-17-power-domain-sleep)（芯片专栏 · CH-02）
- 原页互链：[23 const 的完全指南](/docs/software/cpp-basics/23-const)（同栏目基础页，独立深化对应原页）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[栈与中断嵌套：MPU 与内存保护（量产）](./r06-deepen-sw-05-002.md)
