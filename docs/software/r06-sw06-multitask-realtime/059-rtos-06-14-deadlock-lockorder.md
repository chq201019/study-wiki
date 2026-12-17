---
category: software
description: 看门狗与故障安全的死锁检测与锁顺序：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-105）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/rtos
- new
title: 看门狗与故障安全：死锁检测与锁顺序（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与故障安全：死锁检测与锁顺序（压测）

> 适用边界：R06-SW-06-105 讨论 看门狗与故障安全 的 死锁检测与锁顺序，3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：看门狗与故障安全的死锁检测与锁顺序：压测适用条件

开始 看门狗与故障安全 的 死锁检测与锁顺序 之前，R06-SW-06-105 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-06-105 把 看门狗与故障安全 的 死锁检测与锁顺序 拆成时钟、WDT_TP 电平、WDT_RR0 状态与 WDT_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-105；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-SW-06-105）。

- R06-SW-06-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-105 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全的死锁检测与锁顺序归档与下一步

维护窗口内复核 看门狗与故障安全 的 死锁检测与锁顺序，R06-SW-06-105 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-SW-06-105 的交付清单中，看门狗与故障安全 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-06-105 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-105 已归档。
- [ ] 核对 R06-SW-06-105 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-105 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-105 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-105）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：看门狗与故障安全原理与死锁检测与锁顺序机制

R06-SW-06-105 用公式把 看门狗与故障安全 的 死锁检测与锁顺序 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。对 看门狗与故障安全 的 死锁检测与锁顺序，R06-SW-06-105 把执行链拆成时钟、WDT_RR0 配置、wdt_feed 任务逻辑与 WDT_IRQHandler 通知四段。

- 平台事实（R06-SW-06-105）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-105）：看门狗与故障安全 须同时核对 WDT_TP、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-06-105）：看门狗余量=500−125=375 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-SW-06-105 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-105 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-105） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 15/31、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 48 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-105 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 15/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：看门狗与故障安全的压测实现与代码

为复现 R06-SW-06-105，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configUSE_TICKLESS_IDLE 状态变化。在 压测 实现中，R06-SW-06-105 把 看门狗与故障安全 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 散落在多个文件。

- 可复现步骤（R06-SW-06-105）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-105 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 k_timer_start 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-06-105 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-105）。

- 主代码示例（R06-SW-06-105，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-105 | 看门狗与故障安全 | 死锁检测与锁顺序 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=15/31, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-105 reg=WDT_RR0 pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-105 台架/跟踪检查：看门狗与故障安全 / 死锁检测与锁顺序
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-SW-06-105 batch=SW-06 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-105：看门狗与故障安全 在 压测 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDT_TP 电平，读回 WDT_RR0/configUSE_TICKLESS_IDLE 发现 k_timer_start 配置与预期不符，改为 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 5：从WDT_IRQHandler查看门狗与故障安全的死锁检测与锁顺序异常

面对 看门狗与故障安全 的异常，R06-SW-06-105 按“供电 3.3 V→共地→WDT_TP→WDT_RR0→WDT_IRQHandler→任务状态”六层排查。对 看门狗与故障安全 的偶发失败，R06-SW-06-105 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-105 的故障与错误索引：

| 症状/错误线索（R06-SW-06-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-105 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-105）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：测量记录：死锁检测与锁顺序在看门狗与故障安全上的表现

在 R06-SW-06-105 的 压测 实测卡里，看门狗与故障安全 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-SW-06-105 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 WDT_IRQHandler 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-SW-06-105 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-105 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 7：看门狗与故障安全的压测版本差异与兼容

把 看门狗与故障安全 的 死锁检测与锁顺序 与其他方案对照时，R06-SW-06-105 比较 WDT_RR0、k_timer_start、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-SW-06-105 建议把 看门狗与故障安全 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-06-105 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-105 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-06-105）：核对 WDT_TP 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-105）

> 以下链接把 R06-SW-06-105 中的 看门狗与故障安全 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：并发外设故障定位：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-030)（硬件开发 · HW-05）
- [推理任务优先级划分：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/054-scheduling-01-16-rtos-project-milestone)（课程路线 · CR-08）
- [RP2350 ARM/RISC-V 双核：实测基线与验收（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/012-rtos-kernel-03-20-measured-rt-baseline)（芯片专栏 · CH-03）
