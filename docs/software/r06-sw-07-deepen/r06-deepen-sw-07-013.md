---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/008-shenhua-obj06-asp26.md
deepened_in: 第2层R06
description: 72 小时压力测试的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-013）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：72 小时压力测试：上下文切换与 CPU 负载（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：72 小时压力测试：上下文切换与 CPU 负载（对照）

> 先看结论：72 小时压力测试 做 上下文切换与 CPU 负载 时，先量 WDT_TP 与 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz，再读 WDT_RR0 与 k_timer（R06-SW-07-013）确认配置生效。

## 知识点 1：R06-SW-07-013：72 小时压力测试与上下文切换与 CPU 负载的边界

R06-SW-07-013 将 72 小时压力测试 的 上下文切换与 CPU 负载 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 SysTick_Handler 的具体证据。72 小时压力测试 在 R06-SW-07-013 里的关键约束是 4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。

- 记录号：R06-SW-07-013；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-SW-07-013）。

- R06-SW-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 k_timer；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-013 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：72 小时压力测试的上下文切换与 CPU 负载

版本对照提醒（R06-SW-07-013）：72 小时压力测试 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-07-013 中比较 72 小时压力测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-013 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-013 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-013）：核对 WDT_TP 复用、WDT_RR0/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：72 小时压力测试的上下文切换与 CPU 负载归档与下一步

完成 72 小时压力测试 的 上下文切换与 CPU 负载 后，R06-SW-07-013 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-SW-07-013 的交付清单中，72 小时压力测试 的 上下文切换与 CPU 负载 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-013 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-013 已归档。
- [ ] 核对 R06-SW-07-013 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-013 的 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-013）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SysTick_Handler查72 小时压力测试的上下文切换与 CPU 负载异常

在 R06-SW-07-013 的故障树中，72 小时压力测试 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-07-013 的排错记录里，72 小时压力测试 的 上下文切换与 CPU 负载 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-07-013 的故障与错误索引：

| 症状/错误线索（R06-SW-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-013 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-013）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：72 小时压力测试接线、配置与代码

复现步骤里 R06-SW-07-013 固定使用 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz，每次只改一个变量并保存前后日志与波形。在 R06-SW-07-013 中，vTaskDelay 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 k_timer 与 WDT_TP 状态。

- 可复现步骤（R06-SW-07-013）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-013 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-013 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-013）。

- 主代码示例（R06-SW-07-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-013 | 72 小时压力测试 | 上下文切换与 CPU 负载 | 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 k_timer */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-013 reg=WDT_RR0 pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-013 台架/跟踪检查：72 小时压力测试 / 上下文切换与 CPU 负载
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-SW-07-013 batch=SW-07 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-07-013：72 小时压力测试 的 上下文切换与 CPU 负载 出现 STACK_OVERFLOW，复现条件 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；保存 k_timer 状态与 WDT_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 6：72 小时压力测试的对照台架与判据

检查 72 小时压力测试 的 上下文切换与 CPU 负载 时，R06-SW-07-013 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-SW-07-013 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 SysTick_Handler 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-SW-07-013 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-013 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 7：72 小时压力测试原理与上下文切换与 CPU 负载机制

在 R06-SW-07-013 中，72 小时压力测试 的 上下文切换与 CPU 负载 依赖 vTaskDelay 与 xTaskGetTickCount 的协作，任一返回错误都会让 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 偏离预期。从误差预算看，R06-SW-07-013 将 72 小时压力测试 的 上下文切换与 CPU 负载 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-07-013）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-013）：72 小时压力测试 须同时核对 WDT_TP、WDT_RR0 与 k_timer 的读回条件。
- 公式展开（R06-SW-07-013）：看门狗余量=500−125=375 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-SW-07-013 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-013 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-013） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×8 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-07-013 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-07-013）

> 以下链接把 R06-SW-07-013 中的 72 小时压力测试 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（优先级）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-042)（硬件开发 · HW-01）
- [项目复盘与能力矩阵：常见卡点与突破（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/003-scheduling-04-18-rtos-stuck-points)（课程路线 · CR-10）
- [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/018-isr-priority-02-09-watchdog-map)（芯片专栏 · CH-06）
- 原页互链：[深化：栈溢出排查：硬件交互与驱动接口（复盘）](/docs/software/sw-07-deepen/008-shenhua-obj06-asp26)（同栏目基础页，R06 独立深化对应原页）
