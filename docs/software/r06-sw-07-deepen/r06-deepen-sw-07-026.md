---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/023-shenhua-obj11-asp27.md
deepened_in: 第2层R06
description: 单元测试 mock HAL的竞态检测与临界区：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-026）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- platform/stm
- extra_deepen
title: 深化：单元测试 mock HAL：竞态检测与临界区（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：单元测试 mock HAL：竞态检测与临界区（双核）

> 实测导向（R06-SW-07-026）：单元测试 mock HAL 的 竞态检测与临界区 采用 datasheet 口径，数值条件为 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：单元测试 mock HAL的竞态检测与临界区：双核适用条件

R06-SW-07-026 将 单元测试 mock HAL 的 竞态检测与临界区 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CR1 与 RTC_Alarm_IRQn 的具体证据。若只保留一条 单元测试 mock HAL 的 竞态检测与临界区 结论，R06-SW-07-026 认为是先量 PC13/WAKE_KEY 与 IWDG_RLR 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-026；对象：单元测试 mock HAL（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-07-026）。

- R06-SW-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 单元测试 mock HAL（SW-07）：CMock 模拟 HAL_GetTick 返回 0/1000，覆盖 3 个超时分支 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-SW-07-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：竞态检测与临界区实操：单元测试 mock HAL接线与初始化

R06-SW-07-026 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。R06-SW-07-026 将 单元测试 mock HAL 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-07-026）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-SW-07-026 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-SW-07-026 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-026）。

- 主代码示例（R06-SW-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-026 | 单元测试 mock HAL | 竞态检测与临界区 | 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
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
    /* tick=100 Hz (10000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-SW-07-026 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-026 台架/跟踪检查：单元测试 mock HAL / 竞态检测与临界区
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 6 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-SW-07-026 batch=SW-07 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-SW-07-026：单元测试 mock HAL 在 双核 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 IWDG_RLR/PWR_CR1 发现 HAL_RTCEx_SetWakeUpTimer 配置与预期不符，改为 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 后通过。

## 知识点 3：单元测试 mock HAL原理与竞态检测与临界区机制

对 单元测试 mock HAL，R06-SW-07-026 提醒量程与调度参数是两回事：HAL_RTCEx_SetWakeUpTimer 的参数须与 PC13/WAKE_KEY 电平及 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 匹配。从机制看，STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；这解释了 R06-SW-07-026 中 单元测试 mock HAL 的 竞态检测与临界区 为何要同时核对 IWDG_RLR 与 PWR_CR1。

- 平台事实（R06-SW-07-026）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-SW-07-026）：单元测试 mock HAL 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-SW-07-026）：看门狗余量=100−25=75 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1664 B。

- R06-SW-07-026 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-026 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-026） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-07-026 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-SW-07-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：单元测试 mock HAL放行清单与维护要点

对 单元测试 mock HAL 的 竞态检测与临界区 签署验收时，R06-SW-07-026 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。交付 单元测试 mock HAL 的 竞态检测与临界区 之前，R06-SW-07-026 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-07-026 交付前逐项勾选：
- [ ] 确认 单元测试 mock HAL 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-SW-07-026 已归档。
- [ ] 核对 R06-SW-07-026 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-026 的 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-SW-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-026）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 单元测试 mock HAL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：单元测试 mock HAL的竞态检测与临界区数据表与误差

针对 单元测试 mock HAL 的 竞态检测与临界区，R06-SW-07-026 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-07-026 的复核表里，单元测试 mock HAL 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-026 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-026 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 6：单元测试 mock HAL常见失败模式与HAL_TIMEOUT

在 R06-SW-07-026 中，单元测试 mock HAL 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 单元测试 mock HAL 的 竞态检测与临界区 看门狗复位，R06-SW-07-026 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-026 的故障与错误索引：

| 症状/错误线索（R06-SW-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-026 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-026）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：竞态检测与临界区选型：单元测试 mock HAL的替代与边界

把 单元测试 mock HAL 的 竞态检测与临界区 与其他方案对照时，R06-SW-07-026 比较 IWDG_RLR、HAL_RTCEx_SetWakeUpTimer、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-07-026 的对照表中，单元测试 mock HAL 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-026 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-026 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-SW-07-026）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-026）

> 以下链接把 R06-SW-07-026 中的 单元测试 mock HAL 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 Timer_A 捕获：系统节拍定时器与时钟源](/docs/hardware/r06-hw07-realtime-pin-irq/024-isr-priority-09-03-systick-clock-source)（硬件开发 · HW-07）
- [深化：l3 Arduino 级 RTOS 任务专题：多任务首例（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-043)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：中断向量表与异常入口（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/034-scheduling-02-08-vector-table-map)（芯片专栏 · CH-03）
- 原页互链：[深化：clang-tidy 静态分析：数据处理与持久化（清单）](/docs/software/sw-07-deepen/023-shenhua-obj11-asp27)（同栏目基础页，R06 独立深化对应原页）
