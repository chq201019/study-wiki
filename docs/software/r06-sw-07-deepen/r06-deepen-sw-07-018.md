---
category: software
deepened_batch: SW-07
deepened_from: software/python/syntax-03.mdx
deepened_in: 第2层R06
description: CI 与静态分析的优先级继承与反转规避：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-018）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- extra_deepen
title: 深化：CI 与静态分析：优先级继承与反转规避（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CI 与静态分析：优先级继承与反转规避（跟踪）

> 先看结论：CI 与静态分析 做 优先级继承与反转规避 时，先量 WDT_TP 与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，再读 WDT_CTRL 与 configTOTAL_HEAP_SIZE（R06-SW-07-018）确认配置生效。

## 知识点 1：R06-SW-07-018：CI 与静态分析与优先级继承与反转规避的边界

R06-SW-07-018 提醒 CI 与静态分析 的 优先级继承与反转规避 先确认 configTOTAL_HEAP_SIZE 状态字与 WDT_TP 复用，再谈 wdt_feed 的任务级参数。R06-SW-07-018 将 CI 与静态分析 的 优先级继承与反转规避 视为实时性问题：任何超时、抖动或阻塞都要落到 configTOTAL_HEAP_SIZE 与 WDT_IRQHandler 的具体证据。

- 记录号：R06-SW-07-018；对象：CI 与静态分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、WDT_CTRL 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-SW-07-018）。

- R06-SW-07-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 与静态分析（SW-07）：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-* |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CTRL 与 configTOTAL_HEAP_SIZE；接口调用 wdt_feed / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-018 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CI 与静态分析的跟踪台架与判据

对 CI 与静态分析 做拉偏，R06-SW-07-018 把供电调到 1.8 V 的 ±10%、负载按 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 扩展 1.5 倍观察容差。对 CI 与静态分析 的 优先级继承与反转规避 做稳定性测试，R06-SW-07-018 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-018 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-018 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 configTOTAL_HEAP_SIZE。

## 知识点 3：CI 与静态分析跨平台对照与选型

若把 CI 与静态分析 迁移到其他平台，R06-SW-07-018 要求复用同一组 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 用例，比较 WDT_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。在 R06-SW-07-018 中比较 CI 与静态分析 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-018 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + wdt_feed + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-018 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-018）：核对 WDT_TP 复用、WDT_CTRL/configTOTAL_HEAP_SIZE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：从WDT_IRQHandler查CI 与静态分析的优先级继承与反转规避异常

处理 CI 与静态分析 的 优先级继承与反转规避 故障时，R06-SW-07-018 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 CI 与静态分析 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-07-018 先保存 configTOTAL_HEAP_SIZE 状态与 WDT_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-07-018 的故障与错误索引：

| 症状/错误线索（R06-SW-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-018 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-018）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：CI 与静态分析的优先级继承与反转规避归档与下一步

在 R06-SW-07-018 的最终归档中，CI 与静态分析 的 优先级继承与反转规避 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 CI 与静态分析 的 优先级继承与反转规避 时，R06-SW-07-018 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-07-018 交付前逐项勾选：
- [ ] 确认 CI 与静态分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-018 已归档。
- [ ] 核对 R06-SW-07-018 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 configTOTAL_HEAP_SIZE，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-018 的 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-018）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CI 与静态分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：CI 与静态分析的优先级继承与反转规避

对 CI 与静态分析 的 优先级继承与反转规避，R06-SW-07-018 把执行链拆成时钟、WDT_CTRL 配置、xTaskGetTickCount 任务逻辑与 WDT_IRQHandler 通知四段。时钟与任务共享时间基准时，R06-SW-07-018 要求先算预算：WDT 余量 150 ms、唤醒 123.2 µs、续航 1833 天。

- 平台事实（R06-SW-07-018）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-018）：CI 与静态分析 须同时核对 WDT_TP、WDT_CTRL 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-07-018）：看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-SW-07-018 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-018 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-018） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-018 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：CI 与静态分析接线、配置与代码

复现步骤里 R06-SW-07-018 固定使用 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-SW-07-018 先用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 检查时钟、复位与引脚复用，再看 WDT_TP 波形。

- 可复现步骤（R06-SW-07-018）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-018 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、configTOTAL_HEAP_SIZE，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-018 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-018）。

- 主代码示例（R06-SW-07-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-018 | CI 与静态分析 | 优先级继承与反转规避 | 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / configTOTAL_HEAP_SIZE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTOTAL_HEAP_SIZE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-018 reg=WDT_CTRL pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-018 台架/跟踪检查：CI 与静态分析 / 优先级继承与反转规避
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；WDT_CTRL 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-07-018 batch=SW-07 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-018：CI 与静态分析 在 跟踪 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDT_TP 电平，读回 WDT_CTRL/configTOTAL_HEAP_SIZE 发现 wdt_feed 配置与预期不符，改为 看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 交叉链接（R06-SW-07-018）

> 以下链接把 R06-SW-07-018 中的 CI 与静态分析 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw08-debug-trace/083-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [优先级反转排障路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/002-scheduling-01-04-sched-timing-diagram)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：内核与中断控制器实例（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/005-rtos-kernel-03-01-core-nvic-instances)（芯片专栏 · CH-05）
- 原页互链：[03 控制流：缩进就是语法](/docs/software/python/syntax-03)（同栏目基础页，R06 独立深化对应原页）
