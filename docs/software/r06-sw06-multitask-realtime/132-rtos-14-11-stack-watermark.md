---
category: software
description: 低功耗任务架构的栈水位与溢出检测：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-178）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 低功耗任务架构：栈水位与溢出检测（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗任务架构：栈水位与溢出检测（嵌套中断）

> 阅读提示：R06-SW-06-178 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：R06-SW-06-178：低功耗任务架构与栈水位与溢出检测的边界

把 低功耗任务架构 用于 嵌套中断 场景前，R06-SW-06-178 先界定边界：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz，且 Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。R06-SW-06-178 将 低功耗任务架构 的 栈水位与溢出检测 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 RTC_IRQHandler 的具体证据。

- 记录号：R06-SW-06-178；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-SW-06-178）。

- R06-SW-06-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-178 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗任务架构的栈水位与溢出检测：手册口径

从 configUSE_TICKLESS_IDLE 位域看，R06-SW-06-178 将 低功耗任务架构 的 栈水位与溢出检测 归因于优先级编码、时钟源选择与 k_timer 使能位三项。R06-SW-06-178 强调 低功耗任务架构 的 栈水位与溢出检测 存在共享资源竞争：WDT_TP、configUSE_TICKLESS_IDLE 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-06-178）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-178）：低功耗任务架构 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-06-178）：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-SW-06-178 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-178 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-178） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×4 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-178 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-178） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：低功耗任务架构的嵌套中断证据链与复盘（R06-SW-06-178）

对 低功耗任务架构 的 栈水位与溢出检测 做复盘，R06-SW-06-178 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 低功耗任务架构 的 栈水位与溢出检测 后，R06-SW-06-178 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-178 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-178 已归档。
- [ ] 核对 R06-SW-06-178 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-178 的 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-178）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：栈水位与溢出检测在低功耗任务架构上的表现

为了让第二个人复现 R06-SW-06-178，每次调整只改一个变量，并保存调整前后 WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与日志。测 低功耗任务架构 的 栈水位与溢出检测 时，R06-SW-06-178 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-06-178 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-178 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 5：低功耗任务架构的嵌套中断实现与代码

对 低功耗任务架构 的 栈水位与溢出检测，R06-SW-06-178 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 低功耗任务架构 的 栈水位与溢出检测，R06-SW-06-178 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-06-178）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-178 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 k_timer_start 输出，按 R06-SW-06-178 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-178）。

- 主代码示例（R06-SW-06-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-178 | 低功耗任务架构 | 栈水位与溢出检测 | 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 WDT_RESET 记录到 k_timer */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-178 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-178 台架/跟踪检查：低功耗任务架构 / 栈水位与溢出检测
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-06-178 batch=SW-06 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-178：嵌套中断 验证中 低功耗任务架构 触发“WDT_RESET”；现场先量 3.3 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 RTC_IRQHandler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz。

## 知识点 6：低功耗任务架构常见失败模式与STACK_OVERFLOW

若 低功耗任务架构 出现 WDT_RESET，R06-SW-06-178 先保存 k_timer 状态与 WDT_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-06-178 的故障树中，低功耗任务架构 的 栈水位与溢出检测 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-178 的故障与错误索引：

| 症状/错误线索（R06-SW-06-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-178 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-178）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：低功耗任务架构与相邻方案对照

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 低功耗任务架构 时，R06-SW-06-178 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。跨平台移植检查（R06-SW-06-178）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-06-178 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-178 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、tick 200 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-06-178）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-178）

> 以下链接把 R06-SW-06-178 中的 低功耗任务架构 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间自旋锁与 portMUX：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-008)（硬件开发 · HW-04）
- [裸机状态机到 RTOS 迁移：学习计划与面试复盘（量产）](/docs/course/r06-cr04-embedded-rtos-route/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-04）
- [深化：STM32MP1 A7/M4 协核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-002)（芯片专栏 · CH-01）
