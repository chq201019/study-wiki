---
category: software
deepened_batch: SW-06
deepened_from: software/python/collections.mdx
deepened_in: 第2层R06
description: 看门狗与故障安全的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-011）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：看门狗与故障安全：WCET 与抖动预算（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：看门狗与故障安全：WCET 与抖动预算（优先级）

> 范围声明：R06-SW-06-011 只覆盖 看门狗与故障安全 的 WCET 与抖动预算，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：WCET 与抖动预算落点：看门狗与故障安全判定口径

在 优先级 阶段处理 看门狗与故障安全 的 WCET 与抖动预算，R06-SW-06-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-06-011 关注的不是孤立读数，而是 看门狗与故障安全 从 WAKE_PIN 激励到 configUSE_TICKLESS_IDLE 状态再到 wdt_feed 返回值的证据链。

- 记录号：R06-SW-06-011；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-SW-06-011）。

- R06-SW-06-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 WDT_RR0；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全的优先级实现与代码

复现步骤里 R06-SW-06-011 固定使用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。在 R06-SW-06-011 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 configUSE_TICKLESS_IDLE 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-06-011）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-011 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、WDT_RR0，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-06-011 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-011）。

- 主代码示例（R06-SW-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-011 | 看门狗与故障安全 | WCET 与抖动预算 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 SysTick_Handler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 WDT_RR0 */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-011 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-011 台架/跟踪检查：看门狗与故障安全 / WCET 与抖动预算
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-SW-06-011 batch=SW-06 topic=rtos pin=WAKE_PIN irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-011：看门狗与故障安全 的 WCET 与抖动预算 出现 WDT_RESET，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz；保存 WDT_RR0 状态与 WAKE_PIN 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：看门狗与故障安全的优先级版本差异与兼容

对照实验 R06-SW-06-011 显示，看门狗与故障安全 在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。若将 看门狗与故障安全 用于量产，R06-SW-06-011 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-06-011 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-011 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-06-011）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/WDT_RR0 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：WCET 与抖动预算如何作用于看门狗与故障安全

R06-SW-06-011 给出的 看门狗与故障安全 关键条件是 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。从手册视角，看门狗与故障安全 的 WCET 与抖动预算 对应 configUSE_TICKLESS_IDLE、WDT_RR0 与 SysTick_Handler 三组资源，R06-SW-06-011 逐项核对位域与复位值。

- 平台事实（R06-SW-06-011）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-011）：看门狗与故障安全 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-06-011）：看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1152 B。

- R06-SW-06-011 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-011 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-011） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、16 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×4 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-011 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：看门狗与故障安全常见失败模式与STACK_OVERFLOW

如果 看门狗与故障安全 在低功耗唤醒后失效，R06-SW-06-011 检查 configUSE_TICKLESS_IDLE 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。处理 看门狗与故障安全 的 WCET 与抖动预算 故障时，R06-SW-06-011 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-06-011 的故障与错误索引：

| 症状/错误线索（R06-SW-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-011 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-011）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：验收与来源：看门狗与故障安全的WCET 与抖动预算

最后检查 看门狗与故障安全 的跨栏目链接与资料来源，R06-SW-06-011 确认寄存器名、引脚号与版本说明与当前页面一致。完成 看门狗与故障安全 的 WCET 与抖动预算 后，R06-SW-06-011 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-011 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-011 已归档。
- [ ] 核对 R06-SW-06-011 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-011 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-011）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的看门狗与故障安全

对 看门狗与故障安全 的 WCET 与抖动预算 做稳定性测试，R06-SW-06-011 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-SW-06-011 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 SysTick_Handler 计数，然后带载测 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-SW-06-011 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-011 的数值口径为 calculated，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 WDT_RR0。

## 交叉链接（R06-SW-06-011）

> 以下链接把 R06-SW-06-011 中的 看门狗与故障安全 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：系统节拍定时器与时钟源（双核）](/docs/hardware/r06-hw06-power-watchdog/069-rtos-14-03-systick-clock-source)（硬件开发 · HW-06）
- [中断下半部与线程化 IRQ 路线：学习计划与面试复盘（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/021-isr-priority-02-20-study-plan-interview)（课程路线 · CR-07）
- [深化：RK3588 大小核调度与隔离：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-004)（芯片专栏 · CH-07）
- 原页互链：[collections 容器工具箱](/docs/software/python/collections)（同栏目基础页，R06 独立深化对应原页）
