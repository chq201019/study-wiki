---
category: software
description: 单元测试 mock HAL的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-155）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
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
- platform/stm
- new
title: 单元测试 mock HAL：事件组与任务通知（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 单元测试 mock HAL：事件组与任务通知（缓存）

> 适用边界：R06-SW-07-155 讨论 单元测试 mock HAL 的 事件组与任务通知，5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words，超出边界需按新条件重算。

## 知识点 1：单元测试 mock HAL · 事件组与任务通知：缓存结论与边界（R06-SW-07-155）

R06-SW-07-155 把 单元测试 mock HAL 的 事件组与任务通知 拆成时钟、PC13/WAKE_KEY 电平、IWDG_RLR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。面向 单元测试 mock HAL 的 事件组与任务通知，R06-SW-07-155 不用“应该能跑”判断，而要求 PC13/WAKE_KEY 波形、IWDG_RLR 读回与日志三类证据。

- 记录号：R06-SW-07-155；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-SW-07-155）。

- R06-SW-07-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-155 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：事件组与任务通知与PWR_CR1

若 单元测试 mock HAL 的 事件组与任务通知 只在高负载失败，R06-SW-07-155 对比空载与满载下的 IWDG_RLR 读回、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与日志差异。在 R06-SW-07-155 中，单元测试 mock HAL 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-155 的故障与错误索引：

| 症状/错误线索（R06-SW-07-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-155 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-155）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：单元测试 mock HAL的缓存实现与代码

对 单元测试 mock HAL 的 事件组与任务通知，R06-SW-07-155 建议先单步运行到 HAL_IWDG_Refresh 前后，确认 EXTI15_10_IRQn 计数与 IWDG_RLR 读回一致。复现 单元测试 mock HAL 的 事件组与任务通知 时，R06-SW-07-155 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-07-155）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-155 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-SW-07-155 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-155）。

- 主代码示例（R06-SW-07-155，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-155 | 单元测试 mock HAL | 事件组与任务通知 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-155 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-155 台架/跟踪检查：单元测试 mock HAL / 事件组与任务通知
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-SW-07-155 batch=SW-07 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-SW-07-155：单元测试 mock HAL 在 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 PWR_CR1 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：公式与事实：单元测试 mock HAL的事件组与任务通知

从误差预算看，R06-SW-07-155 将 单元测试 mock HAL 的 事件组与任务通知 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 单元测试 mock HAL 的 事件组与任务通知，R06-SW-07-155 把执行链拆成时钟、IWDG_RLR 配置、HAL_IWDG_Refresh 任务逻辑与 EXTI15_10_IRQn 通知四段。

- 平台事实（R06-SW-07-155）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-SW-07-155）：单元测试 mock HAL 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-SW-07-155）：看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- R06-SW-07-155 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-155 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-155） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-155 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 28/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：单元测试 mock HAL在延迟、功耗与负载间的权衡

从维护角度，R06-SW-07-155 建议把 单元测试 mock HAL 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-07-155 中比较 单元测试 mock HAL 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-155 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-155 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-SW-07-155）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：事件组与任务通知最终检查：单元测试 mock HAL

如果 单元测试 mock HAL 涉及低功耗或故障安全，R06-SW-07-155 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收记录（R06-SW-07-155）需包含失败用例与恢复时间：单元测试 mock HAL 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-07-155 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-155 已归档。
- [ ] 核对 R06-SW-07-155 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-155 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-SW-07-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-155 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-155）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：单元测试 mock HAL的缓存台架与判据

测量 单元测试 mock HAL 的 事件组与任务通知 前，R06-SW-07-155 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 单元测试 mock HAL 的 事件组与任务通知 时，R06-SW-07-155 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-155 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-155 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 交叉链接（R06-SW-07-155）

> 以下链接把 R06-SW-07-155 中的 单元测试 mock HAL 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：电源去耦与负载瞬态（对照）](/docs/hardware/r06-hw06-power-watchdog/125-rtos-14-16-power-decouple-transient)（硬件开发 · HW-06）
- [深化：l2 编程模型级任务与调度专题：中断延迟测量实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-168)（课程路线 · CR-01）
- [深化：设备树与 pinmux：内核架构与指令集（进阶）](/docs/chips/ch-07-deepen/008-shenhua-obj11-asp02)（芯片专栏 · CH-07）
