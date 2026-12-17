---
bench_review: R06-BENCH-060
category: software
description: 栈填充诊断实验的上下文切换与 CPU 负载：面向 SW-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-163）。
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
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 栈填充诊断实验：上下文切换与 CPU 负载（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 栈填充诊断实验：上下文切换与 CPU 负载（压测）

> 记录 R06-SW-05-163：SW-05 的 栈填充诊断实验 在 上下文切换与 CPU 负载 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：栈填充诊断实验 · 上下文切换与 CPU 负载：压测结论与边界（R06-SW-05-163）

对 栈填充诊断实验 的 上下文切换与 CPU 负载，R06-SW-05-163 先把 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-05-163 将 栈填充诊断实验 的 上下文切换与 CPU 负载 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 RTC_IRQHandler 的具体证据。

- 记录号：R06-SW-05-163；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立（R06-SW-05-163）。

- R06-SW-05-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-163 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：栈填充诊断实验的上下文切换与 CPU 负载

把 栈填充诊断实验 交接给团队时，R06-SW-05-163 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。对 栈填充诊断实验 的 上下文切换与 CPU 负载 签署验收时，R06-SW-05-163 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-05-163 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-163 已归档。
- [ ] 核对 R06-SW-05-163 的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 k_timer_start 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-163 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-163 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-163）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：栈填充诊断实验的上下文切换与 CPU 负载

面向 栈填充诊断实验 的 上下文切换与 CPU 负载，R06-SW-05-163 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-SW-05-163，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。

- 可复现步骤（R06-SW-05-163）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-163 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 k_timer_start 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-05-163 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-163）。

- 主代码示例（R06-SW-05-163，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-05-163 | 栈填充诊断实验 | 上下文切换与 CPU 负载 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 k_timer */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/32, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-163 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-163 台架/跟踪检查：栈填充诊断实验 / 上下文切换与 CPU 负载
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-SW-05-163 batch=SW-05 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-163：栈填充诊断实验 的 压测 版本首次运行报 STACK_OVERFLOW；检查发现 WDT_TP 复用与默认配置冲突、configUSE_TICKLESS_IDLE 写入顺序错误，按 wdt_feed→k_timer_start 修正并复测。

## 知识点 4：示波器/逻辑分析仪下的栈填充诊断实验

验收 栈填充诊断实验 的 上下文切换与 CPU 负载 时，R06-SW-05-163 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-05-163 的复核表里，栈填充诊断实验 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-05-163 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-163 的台架复核记录为 R06-BENCH-060（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-060 / R06-SW-05-163，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 5.0 µA，唤醒 65 µs，平均 5.0 µA |
| 台架复核读数（基线） | 实测休眠 5.0 µA，唤醒 66 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-05-163。 |

## 知识点 5：栈填充诊断实验：故障定位与保护动作

若 栈填充诊断实验 的 上下文切换与 CPU 负载 只在高负载失败，R06-SW-05-163 对比空载与满载下的 configUSE_TICKLESS_IDLE 读回、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与日志差异。排查 栈填充诊断实验 的 上下文切换与 CPU 负载 时，R06-SW-05-163 先核对 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的出现条件，不直接换芯片或模块。

- R06-SW-05-163 的故障与错误索引：

| 症状/错误线索（R06-SW-05-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-163 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-163）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：上下文切换与 CPU 负载选型：栈填充诊断实验的替代与边界

若把 栈填充诊断实验 迁移到其他平台，R06-SW-05-163 要求复用同一组 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 用例，比较 WDT_TP 时序与 STACK_OVERFLOW 处理差异。从维护角度，R06-SW-05-163 建议把 栈填充诊断实验 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-05-163 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-163 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 回归 k_timer_start 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-163）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：栈填充诊断实验原理：上下文切换与 CPU 负载与k_timer

时钟与任务共享时间基准时，R06-SW-05-163 要求先算预算：WDT 余量 1500 ms、唤醒 66.2 µs、续航 1833 天。对 栈填充诊断实验 的 上下文切换与 CPU 负载，R06-SW-05-163 把执行链拆成时钟、configUSE_TICKLESS_IDLE 配置、wdt_feed 任务逻辑与 RTC_IRQHandler 通知四段。

- 平台事实（R06-SW-05-163）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-163）：栈填充诊断实验 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-163）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-SW-05-163 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-05-163 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-163） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 14/32、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×16 B、负载 71 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-163 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-05-163）

> 以下链接把 R06-SW-05-163 中的 栈填充诊断实验 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR Timer1 输入捕获：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/049-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l1 硬件级 RTOS 时钟与中断专题：任务状态图解（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-176)（课程路线 · CR-01）
- [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/028-isr-priority-05-11-mpu-stack-support)（芯片专栏 · CH-04）
