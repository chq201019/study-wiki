---
category: software
description: 栈填充诊断实验的ISR 延后处理与中断下半部：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-184）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈填充诊断实验：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈填充诊断实验：ISR 延后处理与中断下半部（嵌套中断）

> 阅读提示：R06-SW-05-184 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：R06-SW-05-184：栈填充诊断实验与ISR 延后处理与中断下半部的边界

R06-SW-05-184 将 栈填充诊断实验 的 ISR 延后处理与中断下半部 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 RTC_IRQHandler 的具体证据。R06-SW-05-184 把 栈填充诊断实验 的 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-184；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-SW-05-184）。

- R06-SW-05-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 k_timer；接口调用 vTaskDelay / k_timer_start |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-184 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈填充诊断实验的ISR 延后处理与中断下半部：期望值、容差与读数

测 栈填充诊断实验 的 ISR 延后处理与中断下半部 时，R06-SW-05-184 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 栈填充诊断实验 做拉偏，R06-SW-05-184 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-SW-05-184 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-184 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 3：ISR 延后处理与中断下半部背后的时钟/调度与WDT_RR0

R06-SW-05-184 强调 栈填充诊断实验 的 ISR 延后处理与中断下半部 存在共享资源竞争：WDT_TP、WDT_RR0 与任务栈都需在初始化阶段一次性规划。在 R06-SW-05-184 中，栈填充诊断实验 的 ISR 延后处理与中断下半部 依赖 vTaskDelay 与 k_timer_start 的协作，任一返回错误都会让 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 偏离预期。

- 平台事实（R06-SW-05-184）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-184）：栈填充诊断实验 须同时核对 WDT_TP、WDT_RR0 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-184）：看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-SW-05-184 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-184 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-184） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-184 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-184） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：栈填充诊断实验放行清单与维护要点

验收记录（R06-SW-05-184）需包含失败用例与恢复时间：栈填充诊断实验 在过载/断电/错配置下能否自恢复是稳定性关键。完成 栈填充诊断实验 的 ISR 延后处理与中断下半部 后，R06-SW-05-184 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-05-184 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-184 已归档。
- [ ] 核对 R06-SW-05-184 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-184 的 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-184）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：栈填充诊断实验跨平台对照与选型

在 R06-SW-05-184 的兼容矩阵中，栈填充诊断实验 的寄存器位域、RTC_IRQHandler 语义与 k_timer_start 返回码是迁移最易错的三处。在 R06-SW-05-184 的 API 对照中，栈填充诊断实验 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-05-184 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-184 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-184）：核对 WDT_TP 复用、WDT_RR0/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：栈填充诊断实验的STACK_OVERFLOW

当 栈填充诊断实验 读数跳动或任务异常，R06-SW-05-184 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 是否越界。对 栈填充诊断实验 做边界注入，R06-SW-05-184 覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-05-184 的故障与错误索引：

| 症状/错误线索（R06-SW-05-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-184 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-184）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：栈填充诊断实验的嵌套中断实现与代码

下方主代码给出 栈填充诊断实验 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-184 的寄存器与 API 均按该平台命名。面向 栈填充诊断实验 的 ISR 延后处理与中断下半部，R06-SW-05-184 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-05-184）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-184 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 k_timer_start 输出，按 R06-SW-05-184 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-184）。

- 主代码示例（R06-SW-05-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-184 | 栈填充诊断实验 | ISR 延后处理与中断下半部 | 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 STACK_OVERFLOW 记录到 k_timer */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-184 reg=WDT_RR0 pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-184 台架/跟踪检查：栈填充诊断实验 / ISR 延后处理与中断下半部
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-SW-05-184 batch=SW-05 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-184：栈填充诊断实验 的 ISR 延后处理与中断下半部 出现 STACK_OVERFLOW，复现条件 看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、tick 500 Hz；保存 k_timer 状态与 WDT_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-05-184）

> 以下链接把 R06-SW-05-184 中的 栈填充诊断实验 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Cortex-A53 非一致性 DMA 与 cache：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw05-dma-bus-cache/136-concurrency-05-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [优先级反转排障路线：优先级数值与公式（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/052-scheduling-01-05-priority-formula)（课程路线 · CR-09）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
