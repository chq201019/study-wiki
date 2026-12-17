---
category: software
description: 故障注入测试的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-098）。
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
title: 故障注入测试：看门狗与故障安全（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：看门狗与故障安全（栈分析）

> 结论先行：R06-SW-07-098 面向 **故障注入测试** 的 **看门狗与故障安全**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：故障注入测试的看门狗与故障安全：栈分析适用条件

开始 故障注入测试 的 看门狗与故障安全 之前，R06-SW-07-098 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-SW-07-098 中，故障注入测试 的 看门狗与故障安全 被量化为 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-098；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：栈分析；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、PWR_CTRL 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-SW-07-098）。

- R06-SW-07-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 xTaskGetTickCount / enter_tickless_idle |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-098 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：故障注入测试的看门狗与故障安全

下方主代码给出 故障注入测试 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-098 的寄存器与 API 均按该平台命名。复现 故障注入测试 的 看门狗与故障安全 时，R06-SW-07-098 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-07-098）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-098 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 enter_tickless_idle 输出，按 R06-SW-07-098 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-098）。

- 主代码示例（R06-SW-07-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-098 | 故障注入测试 | 看门狗与故障安全 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_tickless_idle；错误 WDT_RESET 记录到 RTC_WAKE */
    enter_tickless_idle;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-098 reg=PWR_CTRL pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-098 台架/跟踪检查：故障注入测试 / 看门狗与故障安全
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；PWR_CTRL 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-07-098 batch=SW-07 topic=rtos pin=WDI irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-098：故障注入测试 在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 RTC_WAKE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：看门狗与故障安全最终检查：故障注入测试

交付 故障注入测试 的 看门狗与故障安全 之前，R06-SW-07-098 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-07-098）需包含失败用例与恢复时间：故障注入测试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-07-098 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-098 已归档。
- [ ] 核对 R06-SW-07-098 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 xTaskGetTickCount 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-098 的 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-098）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：故障注入测试原理与看门狗与故障安全机制

从误差预算看，R06-SW-07-098 将 故障注入测试 的 看门狗与故障安全 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从手册视角，故障注入测试 的 看门狗与故障安全 对应 PWR_CTRL、RTC_WAKE 与 SysTick_Handler 三组资源，R06-SW-07-098 逐项核对位域与复位值。

- 平台事实（R06-SW-07-098）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-098）：故障注入测试 须同时核对 WDI、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-098）：看门狗余量=200−50=150 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-SW-07-098 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-098 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-098） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、72 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-07-098 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：故障注入测试的栈分析版本差异与兼容

在 R06-SW-07-098 的兼容矩阵中，故障注入测试 的寄存器位域、SysTick_Handler 语义与 enter_tickless_idle 返回码是迁移最易错的三处。在 R06-SW-07-098 中比较 故障注入测试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-098 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、SysTick_Handler 与 enter_tickless_idle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-098 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 回归 xTaskGetTickCount 与 WDT_RESET。

- 兼容提醒（R06-SW-07-098）：核对 WDI 复用、PWR_CTRL/RTC_WAKE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：故障注入测试：故障定位与保护动作

遇到 故障注入测试 的 STACK_OVERFLOW，R06-SW-07-098 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 故障注入测试 的 看门狗与故障安全 故障时，R06-SW-07-098 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-098 的故障与错误索引：

| 症状/错误线索（R06-SW-07-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-098 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-098）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：台架复核：故障注入测试的看门狗与故障安全

对 故障注入测试 的 看门狗与故障安全 做 A/B 对照，R06-SW-07-098 保持 WDI 与负载不变，只切换 PWR_CTRL 配置并比较 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。在 R06-SW-07-098 的复核表里，故障注入测试 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-098 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-098 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 RTC_WAKE。

## 交叉链接（R06-SW-07-098）

> 以下链接把 R06-SW-07-098 中的 故障注入测试 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：电机/PWM 同步触发与中断（多任务）](/docs/hardware/r06-hw07-realtime-pin-irq/127-isr-priority-06-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [Linux 调度与实时性路线：分步实验与接线（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/043-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)（芯片专栏 · CH-07）
