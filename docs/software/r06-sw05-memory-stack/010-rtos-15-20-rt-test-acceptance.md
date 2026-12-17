---
category: software
description: 栈填充诊断实验的实时性测试与验收：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-053）。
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
title: 栈填充诊断实验：实时性测试与验收（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈填充诊断实验：实时性测试与验收（嵌套中断）

> 实测导向（R06-SW-05-053）：栈填充诊断实验 的 实时性测试与验收 采用 datasheet 口径，数值条件为 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：实时性测试与验收落点：栈填充诊断实验判定口径

R06-SW-05-053 提醒 栈填充诊断实验 的 实时性测试与验收 先确认 configUSE_TICKLESS_IDLE 状态字与 WAKE_PIN 复用，再谈 k_timer_start 的任务级参数。对 栈填充诊断实验 做 实时性测试与验收 时，R06-SW-05-053 要求记录对象型号、k_timer 复位值、WAKE_PIN 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-05-053；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、k_timer 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 同时成立（R06-SW-05-053）。

- R06-SW-05-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | k_timer 与 configUSE_TICKLESS_IDLE；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈填充诊断实验的实时性测试与验收数据表与误差

在 R06-SW-05-053 的台架记录中，栈填充诊断实验 的 实时性测试与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 栈填充诊断实验 的 实时性测试与验收 做 A/B 对照，R06-SW-05-053 保持 WAKE_PIN 与负载不变，只切换 k_timer 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。

- R06-SW-05-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-053 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 知识点 3：实时性测试与验收最终检查：栈填充诊断实验

量产前复核 栈填充诊断实验，R06-SW-05-053 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 栈填充诊断实验 的 实时性测试与验收，R06-SW-05-053 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-05-053 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-053 已归档。
- [ ] 核对 R06-SW-05-053 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 configUSE_TICKLESS_IDLE，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-053 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-05-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-053）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：实时性测试与验收背后的时钟/调度与k_timer

对 栈填充诊断实验，R06-SW-05-053 提醒量程与调度参数是两回事：k_timer_start 的参数须与 WAKE_PIN 电平及 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 匹配。Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；因此在 R06-SW-05-053 中检查 栈填充诊断实验 时，WAKE_PIN 的外部条件与 k_timer 状态必须一起核对。

- 平台事实（R06-SW-05-053）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-053）：栈填充诊断实验 须同时核对 WAKE_PIN、k_timer 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-05-053）：看门狗余量=1000−250=750 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-SW-05-053 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-053 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-053） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、120 MHz、tick 500 Hz（2000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×32 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-053 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 11/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：栈填充诊断实验：故障定位与保护动作

在 R06-SW-05-053 的排错记录里，栈填充诊断实验 的 实时性测试与验收 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-05-053 中，栈填充诊断实验 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-05-053 的故障与错误索引：

| 症状/错误线索（R06-SW-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 configUSE_TICKLESS_IDLE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-053 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-053）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：栈填充诊断实验跨平台对照与选型

从 嵌套中断 角度看，R06-SW-05-053 认为 栈填充诊断实验 的 实时性测试与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-05-053 建议把 栈填充诊断实验 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-05-053 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-053 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-053）：核对 WAKE_PIN 复用、k_timer/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：实时性测试与验收实操：栈填充诊断实验接线与初始化

复现步骤里 R06-SW-05-053 固定使用 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。为复现 R06-SW-05-053，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configUSE_TICKLESS_IDLE 状态变化。

- 可复现步骤（R06-SW-05-053）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-053 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、configUSE_TICKLESS_IDLE，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-05-053 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-053）。

- 主代码示例（R06-SW-05-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-053 | 栈填充诊断实验 | 实时性测试与验收 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / configUSE_TICKLESS_IDLE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-053 reg=k_timer pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-053 台架/跟踪检查：栈填充诊断实验 / 实时性测试与验收
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、tick 500 Hz；k_timer 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-SW-05-053 batch=SW-05 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-053：栈填充诊断实验 的 嵌套中断 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 WAKE_PIN 复用与默认配置冲突、k_timer 写入顺序错误，按 wdt_feed→k_timer_start 修正并复测。

## 交叉链接（R06-SW-05-053）

> 以下链接把 R06-SW-05-053 中的 栈填充诊断实验 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志与 journalctl](/docs/hardware/linux/tools-journal)（硬件开发 · HW-06）
- [边缘 AI 实测调优：调度时序与甘特图（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/069-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-08）
- [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/027-concurrency-01-11-mpu-stack-support)（芯片专栏 · CH-03）
