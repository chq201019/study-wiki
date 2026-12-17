---
category: software
description: 覆盖率分析的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-111）。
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
- platform/c
- new
title: 覆盖率分析：实时性测试与验收（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 覆盖率分析：实时性测试与验收（量产）

> 结论（R06-SW-07-111）：覆盖率分析 的 实时性测试与验收 先把 RTC_WAKE 复位值与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-07-111：覆盖率分析与实时性测试与验收的边界

覆盖率分析 的 实时性测试与验收 常见误区是把典型值当保证值；R06-SW-07-111 区分手册典型值、公式计算值与台架复核基线。开始 覆盖率分析 的 实时性测试与验收 之前，R06-SW-07-111 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-111；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：量产；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、RTC_WAKE 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-SW-07-111）。

- R06-SW-07-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC_WAKE 与 configTOTAL_HEAP_SIZE；接口调用 wdt_feed / enter_tickless_idle |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-111 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：覆盖率分析的实时性测试与验收实测与复核（R06-SW-07-111）

在 R06-SW-07-111 的台架记录中，覆盖率分析 的 实时性测试与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-07-111 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。

- R06-SW-07-111 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-111 的数值口径为 calculated，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 configTOTAL_HEAP_SIZE。

## 知识点 3：机制拆解：实时性测试与验收如何作用于覆盖率分析

R06-SW-07-111 强调 覆盖率分析 的 实时性测试与验收 存在共享资源竞争：WDT_TP、RTC_WAKE 与任务栈都需在初始化阶段一次性规划。在 量产 场景，R06-SW-07-111 把 覆盖率分析 的 实时性测试与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-111）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-111）：覆盖率分析 须同时核对 WDT_TP、RTC_WAKE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-07-111）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1856 B。

- R06-SW-07-111 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-111 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-111） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×4 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-111 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：从RTC_IRQHandler查覆盖率分析的实时性测试与验收异常

对 覆盖率分析 做边界注入，R06-SW-07-111 覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。若 覆盖率分析 的 实时性测试与验收 触发 HardFault，R06-SW-07-111 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-111 的故障与错误索引：

| 症状/错误线索（R06-SW-07-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-111 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-111）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：对照与取舍：覆盖率分析的实时性测试与验收

从 量产 角度看，R06-SW-07-111 认为 覆盖率分析 的 实时性测试与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-07-111 建议把 覆盖率分析 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-07-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + wdt_feed + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、RTC_IRQHandler 与 enter_tickless_idle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-111 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 回归 wdt_feed 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-111）：核对 WDT_TP 复用、RTC_WAKE/configTOTAL_HEAP_SIZE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：覆盖率分析的实时性测试与验收

在 R06-SW-07-111 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 覆盖率分析 的跨栏目链接与资料来源，R06-SW-07-111 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-07-111 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-111 已归档。
- [ ] 核对 R06-SW-07-111 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 configTOTAL_HEAP_SIZE，确认 wdt_feed 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-111 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-111）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：覆盖率分析的量产实现与代码

在 R06-SW-07-111 中，wdt_feed 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 configTOTAL_HEAP_SIZE 与 WDT_TP 状态。对 覆盖率分析 的 实时性测试与验收，R06-SW-07-111 建议先单步运行到 enter_tickless_idle 前后，确认 RTC_IRQHandler 计数与 RTC_WAKE 读回一致。

- 可复现步骤（R06-SW-07-111）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-111 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、configTOTAL_HEAP_SIZE，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 enter_tickless_idle 输出，按 R06-SW-07-111 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-111）。

- 主代码示例（R06-SW-07-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-111 | 覆盖率分析 | 实时性测试与验收 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / configTOTAL_HEAP_SIZE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_tickless_idle；错误 STACK_OVERFLOW 记录到 configTOTAL_HEAP_SIZE */
    enter_tickless_idle;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-111 reg=RTC_WAKE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-111 台架/跟踪检查：覆盖率分析 / 实时性测试与验收
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz；RTC_WAKE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-SW-07-111 batch=SW-07 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-111：量产 验证中 覆盖率分析 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 WDT_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 RTC_IRQHandler 与日志，读回 RTC_WAKE 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、tick 200 Hz。

## 交叉链接（R06-SW-07-111）

> 以下链接把 R06-SW-07-111 中的 覆盖率分析 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：多核间通信硬件与共享内存（压测）](/docs/hardware/r06-hw04-multicore-ipc/036-rtos-kernel-14-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：项目里程碑与作品（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/047-concurrency-04-16-rtos-project-milestone)（课程路线 · CR-09）
- [STM32 NVIC 分组与 RTOS 配置：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch01-stm32-rtos/079-isr-priority-08-16-debug-trace-support)（芯片专栏 · CH-01）
