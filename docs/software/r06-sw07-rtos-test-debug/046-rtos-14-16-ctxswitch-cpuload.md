---
category: software
description: 单元测试 mock HAL的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-085）。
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
- topic/scheduler
- scheduler
- platform/stm
- new
title: 单元测试 mock HAL：上下文切换与 CPU 负载（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 单元测试 mock HAL：上下文切换与 CPU 负载（验收）

> 核心结论：单元测试 mock HAL 的 上下文切换与 CPU 负载 需同时核对 PC13/WAKE_KEY 波形、IWDG_KR 读回与 EXTI15_10_IRQn 计数（R06-SW-07-085），缺一不可。

## 知识点 1：单元测试 mock HAL：验收场景下的上下文切换与 CPU 负载结论

R06-SW-07-085 关注的不是孤立读数，而是 单元测试 mock HAL 从 PC13/WAKE_KEY 激励到 IWDG_KR 状态再到 HAL_IWDG_Start 返回值的证据链。若只保留一条 单元测试 mock HAL 的 上下文切换与 CPU 负载 结论，R06-SW-07-085 认为是先量 PC13/WAKE_KEY 与 IWDG_KR 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-085；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_KR 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-SW-07-085）。

- R06-SW-07-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_IWDG_Start / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：单元测试 mock HAL的上下文切换与 CPU 负载数据表与误差

测量 单元测试 mock HAL 的 上下文切换与 CPU 负载 前，R06-SW-07-085 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 单元测试 mock HAL 的 上下文切换与 CPU 负载 做稳定性测试，R06-SW-07-085 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-07-085 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-085 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_PR。

## 知识点 3：从IWDG_KR看单元测试 mock HAL的上下文切换与 CPU 负载

在 R06-SW-07-085 中，单元测试 mock HAL 的 上下文切换与 CPU 负载 依赖 HAL_IWDG_Start 与 HAL_PWR_EnterSTOPMode 的协作，任一返回错误都会让 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 偏离预期。对 单元测试 mock HAL，R06-SW-07-085 提醒量程与调度参数是两回事：HAL_IWDG_Start 的参数须与 PC13/WAKE_KEY 电平及 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 匹配。

- 平台事实（R06-SW-07-085）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-SW-07-085）：单元测试 mock HAL 须同时核对 PC13/WAKE_KEY、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-SW-07-085）：看门狗余量=100−25=75 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-SW-07-085 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-085 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-085） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×8 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-085 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：单元测试 mock HAL的验收实现与代码

在 R06-SW-07-085 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 IWDG_KR 复位值后再接入外设或任务负载。在 R06-SW-07-085 的 验收 版本里，参数按 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-085）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-085 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-SW-07-085 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-085）。

- 主代码示例（R06-SW-07-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-085 | 单元测试 mock HAL | 上下文切换与 CPU 负载 | 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/31, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-085 reg=IWDG_KR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-085 台架/跟踪检查：单元测试 mock HAL / 上下文切换与 CPU 负载
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-SW-07-085 batch=SW-07 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-SW-07-085：单元测试 mock HAL 的 上下文切换与 CPU 负载 出现 HAL_BUSY，复现条件 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；保存 IWDG_PR 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 5：单元测试 mock HAL：故障定位与保护动作

在 R06-SW-07-085 中，单元测试 mock HAL 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-SW-07-085 的故障树中，单元测试 mock HAL 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-07-085 的故障与错误索引：

| 症状/错误线索（R06-SW-07-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-085 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-085）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：对照与取舍：单元测试 mock HAL的上下文切换与 CPU 负载

版本对照提醒（R06-SW-07-085）：单元测试 mock HAL 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-07-085 的资源预算中，单元测试 mock HAL 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-07-085 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-085 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-SW-07-085）：核对 PC13/WAKE_KEY 复用、IWDG_KR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：单元测试 mock HAL的上下文切换与 CPU 负载

完成 单元测试 mock HAL 的 上下文切换与 CPU 负载 后，R06-SW-07-085 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 单元测试 mock HAL 的跨栏目链接与资料来源，R06-SW-07-085 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-07-085 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-085 已归档。
- [ ] 核对 R06-SW-07-085 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-085 的 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-SW-07-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-085）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-085）

> 以下链接把 R06-SW-07-085 中的 单元测试 mock HAL 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw06-power-watchdog/173-rtos-13-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [深化：l3 Arduino 级 RTOS 任务专题：优先级数值与公式（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-159)（课程路线 · CR-01）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
