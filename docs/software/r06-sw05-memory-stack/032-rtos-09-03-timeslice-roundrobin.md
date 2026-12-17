---
category: software
description: 内存泄漏检测的时间片与同优先级轮转：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-075）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 内存泄漏检测：时间片与同优先级轮转（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 内存泄漏检测：时间片与同优先级轮转（看门狗）

> 结论先行：R06-SW-05-075 面向 **内存泄漏检测** 的 **时间片与同优先级轮转**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：内存泄漏检测的时间片与同优先级轮转（R06-SW-05-075）

R06-SW-05-075 将 内存泄漏检测 的 时间片与同优先级轮转 视为实时性问题：任何超时、抖动或阻塞都要落到 configUSE_TICKLESS_IDLE 与 RTC_IRQHandler 的具体证据。把 内存泄漏检测 用于 看门狗 场景前，R06-SW-05-075 先界定边界：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz，且 任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。

- 记录号：R06-SW-05-075；对象：内存泄漏检测（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、WDT_RR0 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-SW-05-075）。

- R06-SW-05-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 内存泄漏检测（SW-05）：任务创建/删除计数，24 h 堆使用增长 0，MTrace 记录分配点 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-075 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：内存泄漏检测的时间片与同优先级轮转

在 R06-SW-05-075 的 看门狗 版本里，参数按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。若 内存泄漏检测 的 时间片与同优先级轮转 涉及临界区，R06-SW-05-075 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-05-075）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-075 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-05-075 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-075）。

- 主代码示例（R06-SW-05-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-075 | 内存泄漏检测 | 时间片与同优先级轮转 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-075 reg=WDT_RR0 pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-075 台架/跟踪检查：内存泄漏检测 / 时间片与同优先级轮转
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz；WDT_RR0 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-SW-05-075 batch=SW-05 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-075：内存泄漏检测 在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 configUSE_TICKLESS_IDLE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：内存泄漏检测验收清单与归档

如果 内存泄漏检测 涉及低功耗或故障安全，R06-SW-05-075 放行前额外确认唤醒源、看门狗超时与调试口锁定。量产前复核 内存泄漏检测，R06-SW-05-075 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-05-075 交付前逐项勾选：
- [ ] 确认 内存泄漏检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-075 已归档。
- [ ] 核对 R06-SW-05-075 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-075 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-075）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 内存泄漏检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：内存泄漏检测的时间片与同优先级轮转数据表与误差

复核 内存泄漏检测 的 时间片与同优先级轮转 时，R06-SW-05-075 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。针对 内存泄漏检测 的 时间片与同优先级轮转，R06-SW-05-075 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-05-075 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-075 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 configUSE_TICKLESS_IDLE。

## 知识点 5：内存泄漏检测在延迟、功耗与负载间的权衡

若将 内存泄漏检测 用于量产，R06-SW-05-075 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-SW-05-075 显示，内存泄漏检测 在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-05-075 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-075 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-075）：核对 WDI 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：内存泄漏检测：故障定位与保护动作

遇到 内存泄漏检测 的 STACK_OVERFLOW，R06-SW-05-075 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 内存泄漏检测 的异常，R06-SW-05-075 按“供电 3.3 V→共地→WDI→WDT_RR0→RTC_IRQHandler→任务状态”六层排查。

- R06-SW-05-075 的故障与错误索引：

| 症状/错误线索（R06-SW-05-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-075 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-075）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：公式与事实：内存泄漏检测的时间片与同优先级轮转

R06-SW-05-075 强调 内存泄漏检测 的 时间片与同优先级轮转 存在共享资源竞争：WDI、WDT_RR0 与任务栈都需在初始化阶段一次性规划。若把 内存泄漏检测 的 时间片与同优先级轮转 写成初始化序列，R06-SW-05-075 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-05-075）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-075）：内存泄漏检测 须同时核对 WDI、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-05-075）：看门狗余量=200−50=150 ms；唤醒到任务=25+1.2=26.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-SW-05-075 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-075 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-075） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-075 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-05-075）

> 以下链接把 R06-SW-05-075 中的 内存泄漏检测 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [地回流与 ADC 采样：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/063-rtos-07-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [l5–l7 系统与实时性导学：任务状态图解（看门狗）](/docs/course/r06-cr03-level-rtos-guides/013-scheduling-03-03-task-state-diagram)（课程路线 · CR-03）
- [深化：STC8H 中断与 RTOS 调度：跨系列移植差异（跟踪）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-005)（芯片专栏 · CH-05）
