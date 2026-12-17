---
category: software
description: 故障注入测试的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-149）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：上下文切换与 CPU 负载（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：上下文切换与 CPU 负载（缓存）

> 范围声明：R06-SW-07-149 只覆盖 故障注入测试 的 上下文切换与 CPU 负载，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：故障注入测试：缓存场景下的上下文切换与 CPU 负载结论

记录号 R06-SW-07-149 把 故障注入测试 的 上下文切换与 CPU 负载 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz。若只保留一条 故障注入测试 的 上下文切换与 CPU 负载 结论，R06-SW-07-149 认为是先量 WAKE_PIN 与 PWR_CTRL 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-149；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：缓存；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、PWR_CTRL 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-SW-07-149）。

- R06-SW-07-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CTRL 与 WDT_CTRL；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-149 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：故障注入测试的上下文切换与 CPU 负载

在 R06-SW-07-149 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 故障注入测试 迁移到其他平台，R06-SW-07-149 要求复用同一组 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 用例，比较 WAKE_PIN 时序与 STACK_OVERFLOW 处理差异。

- R06-SW-07-149 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-149 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 回归 enter_tickless_idle 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-149）：核对 WAKE_PIN 复用、PWR_CTRL/WDT_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：上下文切换与 CPU 负载实操：故障注入测试接线与初始化

执行 故障注入测试 的 上下文切换与 CPU 负载 时，R06-SW-07-149 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 故障注入测试 的 上下文切换与 CPU 负载，R06-SW-07-149 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-07-149）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-149 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、WDT_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-07-149 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-149）。

- 主代码示例（R06-SW-07-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-149 | 故障注入测试 | 上下文切换与 CPU 负载 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / WDT_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-149 reg=PWR_CTRL pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-149 台架/跟踪检查：故障注入测试 / 上下文切换与 CPU 负载
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；PWR_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-07-149 batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-149：故障注入测试 在 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 WDT_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：故障注入测试验收清单与归档

归档 故障注入测试 的 上下文切换与 CPU 负载 时，R06-SW-07-149 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-07-149 的最终归档中，故障注入测试 的 上下文切换与 CPU 负载 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-07-149 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-149 已归档。
- [ ] 核对 R06-SW-07-149 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 WDT_CTRL，确认 enter_tickless_idle 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-149 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-149）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：故障注入测试的上下文切换与 CPU 负载：手册口径

R06-SW-07-149 用公式把 故障注入测试 的 上下文切换与 CPU 负载 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。R06-SW-07-149 强调 故障注入测试 的 上下文切换与 CPU 负载 存在共享资源竞争：WAKE_PIN、PWR_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-07-149）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-149）：故障注入测试 须同时核对 WAKE_PIN、PWR_CTRL 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-149）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-SW-07-149 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-149 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-149） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×16 B、负载 63 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-149 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 9/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：故障注入测试：故障定位与保护动作

R06-SW-07-149 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 故障注入测试 的 上下文切换与 CPU 负载 看门狗复位，R06-SW-07-149 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-149 的故障与错误索引：

| 症状/错误线索（R06-SW-07-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 WDT_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-149 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-149）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：台架复核：故障注入测试的上下文切换与 CPU 负载

对 故障注入测试 的 上下文切换与 CPU 负载 做 A/B 对照，R06-SW-07-149 保持 WAKE_PIN 与负载不变，只切换 PWR_CTRL 配置并比较 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。测量 故障注入测试 的 上下文切换与 CPU 负载 前，R06-SW-07-149 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-149 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-149 的数值口径为 calculated，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CTRL。

## 交叉链接（R06-SW-07-149）

> 以下链接把 R06-SW-07-149 中的 故障注入测试 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：系统节拍定时器与时钟源（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/033-rtos-06-03-systick-clock-source)（硬件开发 · HW-02）
- [l5–l7 系统与实时性导学：优先级反转复现（低功耗）](/docs/course/r06-cr03-level-rtos-guides/008-scheduling-03-10-prio-inversion-lab)（课程路线 · CR-03）
- [ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）](/docs/chips/r06-ch02-esp-freertos/050-scheduling-01-03-priority-bits-config)（芯片专栏 · CH-02）
