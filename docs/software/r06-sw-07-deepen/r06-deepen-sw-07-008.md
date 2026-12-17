---
category: software
deepened_batch: SW-07
deepened_from: software/python/oop.mdx
deepened_in: 第2层R06
description: 覆盖率分析的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-008）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/c
- extra_deepen
title: 深化：覆盖率分析：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：覆盖率分析：WCET 与抖动预算（跟踪）

> 实测导向（R06-SW-07-008）：覆盖率分析 的 WCET 与抖动预算 采用 calculated 口径，数值条件为 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：覆盖率分析 · WCET 与抖动预算：跟踪结论与边界（R06-SW-07-008）

R06-SW-07-008 提醒 覆盖率分析 的 WCET 与抖动预算 先确认 RTC_WAKE 状态字与 WDI 复用，再谈 xTaskGetTickCount 的任务级参数。覆盖率分析 的 WCET 与抖动预算 常见误区是把典型值当保证值；R06-SW-07-008 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-07-008；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、PWR_CTRL 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-SW-07-008）。

- R06-SW-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-008 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：WCET 与抖动预算最终检查：覆盖率分析

归档 覆盖率分析 的 WCET 与抖动预算 时，R06-SW-07-008 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 覆盖率分析 的 WCET 与抖动预算 做复盘，R06-SW-07-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-07-008 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-008 已归档。
- [ ] 核对 R06-SW-07-008 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-008 的 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-008）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：覆盖率分析原理：WCET 与抖动预算与RTC_WAKE

对 覆盖率分析 的 WCET 与抖动预算，R06-SW-07-008 把执行链拆成时钟、PWR_CTRL 配置、wdt_feed 任务逻辑与 WDT_IRQHandler 通知四段。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上配置 覆盖率分析，R06-SW-07-008 先经 xTaskGetTickCount 初始化，再读回 PWR_CTRL 确认时钟与优先级设置生效。

- 平台事实（R06-SW-07-008）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-008）：覆盖率分析 须同时核对 WDI、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-008）：看门狗余量=200−50=150 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- R06-SW-07-008 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-008 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-008） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×4 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-07-008 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：从WDT_IRQHandler查覆盖率分析的WCET 与抖动预算异常

对 覆盖率分析 的 WCET 与抖动预算 看门狗复位，R06-SW-07-008 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 覆盖率分析 的 WCET 与抖动预算 触发 HardFault，R06-SW-07-008 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-008 的故障与错误索引：

| 症状/错误线索（R06-SW-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-008 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-008）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的覆盖率分析

R06-SW-07-008 的测量顺序是：静态电压与共地，再 WDI 波形与 WDT_IRQHandler 计数，然后带载测 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，最后做异常与恢复。对 覆盖率分析 的 WCET 与抖动预算 做稳定性测试，R06-SW-07-008 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-008 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-008 的数值口径为 calculated，在 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 RTC_WAKE。

## 知识点 6：覆盖率分析与相邻方案对照

在 R06-SW-07-008 的对照表中，覆盖率分析 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-SW-07-008 认为 覆盖率分析 适合 跟踪 场景的前提是 gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单；条件变化需重算 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 余量。

- R06-SW-07-008 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-008 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-07-008）：核对 WDI 复用、PWR_CTRL/RTC_WAKE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：覆盖率分析的WCET 与抖动预算

对 覆盖率分析 的 WCET 与抖动预算，R06-SW-07-008 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。若 覆盖率分析 的 WCET 与抖动预算 涉及临界区，R06-SW-07-008 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-07-008）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-008 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-SW-07-008 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-008）。

- 主代码示例（R06-SW-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-008 | 覆盖率分析 | WCET 与抖动预算 | 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 RTC_WAKE */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-008 reg=PWR_CTRL pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-008 台架/跟踪检查：覆盖率分析 / WCET 与抖动预算
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz；PWR_CTRL 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-SW-07-008 batch=SW-07 topic=rtos pin=WDI irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-008：跟踪 验证中 覆盖率分析 触发“WDT_RESET”；现场先量 5.0 V 与 WDI，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 WDT_IRQHandler 与日志，读回 PWR_CTRL 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 200 Hz。

## 交叉链接（R06-SW-07-008）

> 以下链接把 R06-SW-07-008 中的 覆盖率分析 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw03-irq-priority-nesting/025-isr-priority-15-11-pinmux-irq-map)（硬件开发 · HW-03）
- [深化：l0 起步阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/051-shenhua-obj01-asp08)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch02-esp-freertos/055-rtos-kernel-02-16-debug-trace-support)（芯片专栏 · CH-02）
- 原页互链：[面向对象（分页版）](/docs/software/python/oop)（同栏目基础页，R06 独立深化对应原页）
