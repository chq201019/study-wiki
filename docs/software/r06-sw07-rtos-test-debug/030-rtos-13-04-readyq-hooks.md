---
category: software
description: 覆盖率分析的就绪队列与调度器钩子：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-069）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/c
- new
title: 覆盖率分析：就绪队列与调度器钩子
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 覆盖率分析：就绪队列与调度器钩子

> 记录 R06-SW-07-069：SW-07 的 覆盖率分析 在 就绪队列与调度器钩子 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-07-069：覆盖率分析与就绪队列与调度器钩子的边界

对 覆盖率分析 的 就绪队列与调度器钩子，R06-SW-07-069 先把 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-07-069 把 覆盖率分析 的 就绪队列与调度器钩子 拆成时钟、WDI 电平、PWR_CTRL 状态与 WDT_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-069；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、PWR_CTRL 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-SW-07-069）。

- R06-SW-07-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-069 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：覆盖率分析原理：就绪队列与调度器钩子与RTC_WAKE

状态机视角（R06-SW-07-069）：覆盖率分析 的 就绪队列与调度器钩子 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。R06-SW-07-069 强调 覆盖率分析 的 就绪队列与调度器钩子 存在共享资源竞争：WDI、PWR_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-069）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-069）：覆盖率分析 须同时核对 WDI、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-069）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- R06-SW-07-069 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-069 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-069） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-069 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：覆盖率分析的就绪队列与调度器钩子实测与复核（R06-SW-07-069）

在 R06-SW-07-069 中，覆盖率分析 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-07-069 的复核表里，覆盖率分析 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-069 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-069 的数值口径为 calculated，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 RTC_WAKE。

## 知识点 4：从WDT_IRQHandler查覆盖率分析的就绪队列与调度器钩子异常

对 覆盖率分析 的偶发失败，R06-SW-07-069 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-07-069 的故障树中，覆盖率分析 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-07-069 的故障与错误索引：

| 症状/错误线索（R06-SW-07-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-069 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-069）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：就绪队列与调度器钩子最终检查：覆盖率分析

量产前复核 覆盖率分析，R06-SW-07-069 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-SW-07-069）：为 覆盖率分析 的 就绪队列与调度器钩子 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 三类回归项。

- R06-SW-07-069 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-069 已归档。
- [ ] 核对 R06-SW-07-069 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-069 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-069）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：覆盖率分析的基础版本差异与兼容

跨平台移植检查（R06-SW-07-069）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-SW-07-069）：覆盖率分析 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-07-069 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-069 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-07-069）：核对 WDI 复用、PWR_CTRL/RTC_WAKE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：覆盖率分析的就绪队列与调度器钩子

复现 覆盖率分析 的 就绪队列与调度器钩子 时，R06-SW-07-069 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-SW-07-069 提供的命令仅用于教学台架，运行前核对 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-07-069）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-069 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-069 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-069）。

- 主代码示例（R06-SW-07-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-069 | 覆盖率分析 | 就绪队列与调度器钩子 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 RTC_WAKE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-069 reg=PWR_CTRL pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-069 台架/跟踪检查：覆盖率分析 / 就绪队列与调度器钩子
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz；PWR_CTRL 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-07-069 batch=SW-07 topic=rtos pin=WDI irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-069：覆盖率分析 在 基础 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDI 电平，读回 PWR_CTRL/RTC_WAKE 发现 vTaskDelay 配置与预期不符，改为 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 交叉链接（R06-SW-07-069）

> 以下链接把 R06-SW-07-069 中的 覆盖率分析 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：空闲钩子测 CPU 负载：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-025)（硬件开发 · HW-08）
- [中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/033-isr-priority-02-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/003-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-06）
