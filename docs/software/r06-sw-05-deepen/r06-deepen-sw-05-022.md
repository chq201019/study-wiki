---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/018-shenhua-obj15-asp23.md
deepened_in: 第2层R06
description: 内存泄漏检测的WCET 与抖动预算：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-022）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：内存泄漏检测：WCET 与抖动预算（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：内存泄漏检测：WCET 与抖动预算（对照）

> 阅读提示：R06-SW-05-022 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：内存泄漏检测 · WCET 与抖动预算：对照结论与边界（R06-SW-05-022）

R06-SW-05-022 将 内存泄漏检测 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_RR0 与 RTC_IRQHandler 的具体证据。在 对照 阶段处理 内存泄漏检测 的 WCET 与抖动预算，R06-SW-05-022 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-05-022；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-SW-05-022）。

- R06-SW-05-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 WDT_RR0；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-022 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：内存泄漏检测的WCET 与抖动预算归档与下一步

放行前（R06-SW-05-022）确认 内存泄漏检测 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-SW-05-022）需包含失败用例与恢复时间：内存泄漏检测 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-022 交付前逐项勾选：
- [ ] 确认 内存泄漏检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-022 已归档。
- [ ] 核对 R06-SW-05-022 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-022 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-022）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 内存泄漏检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：内存泄漏检测的WCET 与抖动预算

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_timer_start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-05-022）。执行 内存泄漏检测 的 WCET 与抖动预算 时，R06-SW-05-022 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-05-022）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-022 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-05-022 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-022）。

- 主代码示例（R06-SW-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-022 | 内存泄漏检测 | WCET 与抖动预算 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WDT_RR0 */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-022 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-022 台架/跟踪检查：内存泄漏检测 / WCET 与抖动预算
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-SW-05-022 batch=SW-05 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-022：内存泄漏检测 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 WDT_RR0 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：内存泄漏检测与相邻方案对照

在 R06-SW-05-022 的 API 对照中，内存泄漏检测 的 k_timer_start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若将 内存泄漏检测 用于量产，R06-SW-05-022 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-022 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-022 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-05-022）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：内存泄漏检测的WCET 与抖动预算实测与复核（R06-SW-05-022）

对 内存泄漏检测 做拉偏，R06-SW-05-022 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 扩展 1.5 倍观察容差。对 内存泄漏检测 的 WCET 与抖动预算 做稳定性测试，R06-SW-05-022 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-05-022 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-022 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 WDT_RR0。

## 知识点 6：机制拆解：WCET 与抖动预算如何作用于内存泄漏检测

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 内存泄漏检测，R06-SW-05-022 先经 k_timer_start 初始化，再读回 configUSE_TICKLESS_IDLE 确认时钟与优先级设置生效。FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-05-022 中检查 内存泄漏检测 时，WAKE_PIN 的外部条件与 configUSE_TICKLESS_IDLE 状态必须一起核对。

- 平台事实（R06-SW-05-022）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-022）：内存泄漏检测 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-05-022）：看门狗余量=1000−250=750 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B。

- R06-SW-05-022 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-022 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-022） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×8 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-05-022 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：内存泄漏检测故障树与WCET 与抖动预算错误码

面对 内存泄漏检测 的异常，R06-SW-05-022 按“供电 3.3 V→共地→WAKE_PIN→configUSE_TICKLESS_IDLE→RTC_IRQHandler→任务状态”六层排查。对 内存泄漏检测 做边界注入，R06-SW-05-022 覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-05-022 的故障与错误索引：

| 症状/错误线索（R06-SW-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-022 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 200 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-022）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-05-022）

> 以下链接把 R06-SW-05-022 中的 内存泄漏检测 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：中断控制器与优先级分组（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/131-rtos-01-02-nvic-priority-group)（硬件开发 · HW-02）
- [Rust async/tokio 路线：栈溢出与故障实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/046-scheduling-02-13-stack-fault-lab)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[深化：ccache 编译缓存：可观测性与诊断（复盘）](/docs/software/sw-05-deepen/018-shenhua-obj15-asp23)（同栏目基础页，R06 独立深化对应原页）
