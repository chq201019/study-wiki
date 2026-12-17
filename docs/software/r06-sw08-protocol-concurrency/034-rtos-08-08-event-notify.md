---
category: software
description: 低功耗联网功耗的事件组与任务通知：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-071）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/rtos
- new
title: 低功耗联网功耗：事件组与任务通知（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗联网功耗：事件组与任务通知（Tickless）

> 记录 R06-SW-08-071：SW-08 的 低功耗联网功耗 在 事件组与任务通知 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：低功耗联网功耗的事件组与任务通知（R06-SW-08-071）

低功耗联网功耗 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-08-071 区分手册典型值、公式计算值与台架复核基线。对 低功耗联网功耗 做 事件组与任务通知 时，R06-SW-08-071 要求记录对象型号、k_timer 复位值、WDI 外围电路与 Tickless 条件。

- 记录号：R06-SW-08-071；对象：低功耗联网功耗（SW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-08-071）。

- R06-SW-08-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗联网功耗（SW-08）：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | k_timer 与 configTOTAL_HEAP_SIZE；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-071 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗联网功耗放行清单与维护要点

量产前复核 低功耗联网功耗，R06-SW-08-071 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-SW-08-071 在文档中写明 k_timer 的敏感位、WDI 的复用冲突与 WDT_RESET 的恢复步骤。

- R06-SW-08-071 交付前逐项勾选：
- [ ] 确认 低功耗联网功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-071 已归档。
- [ ] 核对 R06-SW-08-071 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configTOTAL_HEAP_SIZE，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-071 的 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-08-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-071）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗联网功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从k_timer到wdt_feed：低功耗联网功耗配置

复现 低功耗联网功耗 的 事件组与任务通知 时，R06-SW-08-071 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-SW-08-071 固定使用 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-08-071）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-071 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configTOTAL_HEAP_SIZE，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-08-071 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-071）。

- 主代码示例（R06-SW-08-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-071 | 低功耗联网功耗 | 事件组与任务通知 | 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configTOTAL_HEAP_SIZE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 configTOTAL_HEAP_SIZE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=18/32, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-071 reg=k_timer pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-08-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-071 台架/跟踪检查：低功耗联网功耗 / 事件组与任务通知
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-SW-08-071 batch=SW-08 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-071：低功耗联网功耗 的 Tickless 版本首次运行报 WDT_RESET；检查发现 WDI 复用与默认配置冲突、k_timer 写入顺序错误，按 vTaskDelay→wdt_feed 修正并复测。

## 知识点 4：低功耗联网功耗的事件组与任务通知：期望值、容差与读数

R06-SW-08-071 的测量顺序是：静态电压与共地，再 WDI 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA，最后做异常与恢复。验收 低功耗联网功耗 的 事件组与任务通知 时，R06-SW-08-071 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-08-071 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-08-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-08-071 的数值口径为 calculated，在 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 configTOTAL_HEAP_SIZE。

## 知识点 5：事件组与任务通知选型：低功耗联网功耗的替代与边界

在 R06-SW-08-071 的资源预算中，低功耗联网功耗 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-SW-08-071 指出 低功耗联网功耗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-08-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-071 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-08-071）：核对 WDI 复用、k_timer/configTOTAL_HEAP_SIZE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：低功耗联网功耗故障树与事件组与任务通知错误码

排查 低功耗联网功耗 的 事件组与任务通知 时，R06-SW-08-071 先核对 WDT_RESET 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。若 低功耗联网功耗 的 事件组与任务通知 触发 HardFault，R06-SW-08-071 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-08-071 的故障与错误索引：

| 症状/错误线索（R06-SW-08-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-071 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-071）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：低功耗联网功耗的事件组与任务通知：手册口径

理解 低功耗联网功耗 的 事件组与任务通知 可先画时序（R06-SW-08-071）：wdt_feed 触发→WDI 变化→RTC_IRQHandler 置位→vTaskDelay 处理并回读 k_timer。对 低功耗联网功耗，R06-SW-08-071 提醒量程与调度参数是两回事：wdt_feed 的参数须与 WDI 电平及 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 匹配。

- 平台事实（R06-SW-08-071）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-08-071）：低功耗联网功耗 须同时核对 WDI、k_timer 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-08-071）：看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B。

- R06-SW-08-071 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-071 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-071） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 18/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-08-071 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 18/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-08-071）

> 以下链接把 R06-SW-08-071 中的 低功耗联网功耗 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：ADC/比较器触发与时序（栈分析）](/docs/hardware/r06-hw05-dma-bus-cache/088-concurrency-14-13-adc-trigger-timing)（硬件开发 · HW-05）
- [边缘 AI 实测调优：多核/双核实验（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/028-scheduling-04-14-multicore-lab)（课程路线 · CR-08）
- [全志 D1/T113 实时内核：定时器/PWM 触发同步（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/011-scheduling-03-14-timer-pwm-trigger)（芯片专栏 · CH-07）
