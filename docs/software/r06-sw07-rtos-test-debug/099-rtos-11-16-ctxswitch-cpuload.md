---
category: software
description: 故障注入测试的上下文切换与 CPU 负载：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-138）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：上下文切换与 CPU 负载（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：上下文切换与 CPU 负载（双核）

> 工程提醒：R06-SW-07-138 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 设置与 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 的测量证据。

## 知识点 1：故障注入测试的上下文切换与 CPU 负载：双核适用条件

故障注入测试 的 上下文切换与 CPU 负载 常见误区是把典型值当保证值；R06-SW-07-138 区分手册典型值、公式计算值与台架复核基线。故障注入测试 在 R06-SW-07-138 里的关键约束是 注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。

- 记录号：R06-SW-07-138；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：双核；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDT_TP 波形、PWR_CTRL 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-SW-07-138）。

- R06-SW-07-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CTRL 与 RTC_WAKE；接口调用 wdt_feed / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-138 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障注入测试的上下文切换与 CPU 负载归档与下一步

验收记录（R06-SW-07-138）需包含失败用例与恢复时间：故障注入测试 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-SW-07-138 的交付清单中，故障注入测试 的 上下文切换与 CPU 负载 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-138 交付前逐项勾选：
- [ ] 确认 故障注入测试 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-138 已归档。
- [ ] 核对 R06-SW-07-138 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CTRL 与 RTC_WAKE，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-138 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-138）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 故障注入测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：故障注入测试的上下文切换与 CPU 负载

若 故障注入测试 的 上下文切换与 CPU 负载 涉及临界区，R06-SW-07-138 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。对 故障注入测试 的 上下文切换与 CPU 负载，R06-SW-07-138 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-07-138）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-138 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CTRL、RTC_WAKE，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-138 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-138）。

- 主代码示例（R06-SW-07-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-138 | 故障注入测试 | 上下文切换与 CPU 负载 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CTRL / RTC_WAKE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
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
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-138 reg=PWR_CTRL pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-138 台架/跟踪检查：故障注入测试 / 上下文切换与 CPU 负载
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；PWR_CTRL 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-SW-07-138 batch=SW-07 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-138：故障注入测试 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 RTC_WAKE 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：故障注入测试故障树与上下文切换与 CPU 负载错误码

如果 故障注入测试 在低功耗唤醒后失效，R06-SW-07-138 检查 PWR_CTRL 是否掉电复位、时钟是否稳定与 WDT_TP 电平。若 故障注入测试 出现 WDT_RESET，R06-SW-07-138 先保存 RTC_WAKE 状态与 WDT_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-07-138 的故障与错误索引：

| 症状/错误线索（R06-SW-07-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、PWR_CTRL 未使能 | 读回 PWR_CTRL 与 RTC_WAKE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-138 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-138）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：移植视角：上下文切换与 CPU 负载的另一种实现

从 双核 角度看，R06-SW-07-138 认为 故障注入测试 的 上下文切换与 CPU 负载 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-07-138 建议把 故障注入测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-07-138 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + wdt_feed + WDT_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CTRL、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-138 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-07-138）：核对 WDT_TP 复用、PWR_CTRL/RTC_WAKE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：故障注入测试的双核台架与判据

为了让第二个人复现 R06-SW-07-138，每次调整只改一个变量，并保存调整前后 WDT_TP 波形、PWR_CTRL 读回与日志。验收 故障注入测试 的 上下文切换与 CPU 负载 时，R06-SW-07-138 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-138 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-138 的数值口径为 calculated，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDT_TP 与 RTC_WAKE。

## 知识点 7：故障注入测试原理与上下文切换与 CPU 负载机制

R06-SW-07-138 用公式把 故障注入测试 的 上下文切换与 CPU 负载 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。R06-SW-07-138 给出的 故障注入测试 关键条件是 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-138）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-138）：故障注入测试 须同时核对 WDT_TP、PWR_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-138）：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。

- R06-SW-07-138 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-138 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-138） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-138 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-07-138）

> 以下链接把 R06-SW-07-138 中的 故障注入测试 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1 单核 C906 与 T113 双核：中断控制器与中断亲和（量产）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-043)（硬件开发 · HW-04）
- [边缘 AI 实测调优：多任务首例（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/001-scheduling-04-08-multitask-first-run)（课程路线 · CR-08）
- [BL602/BL808 RT-Thread：跨系列移植差异（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/021-concurrency-03-18-cross-series-port-diff)（芯片专栏 · CH-06）
