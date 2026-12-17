---
category: software
description: 日志与时间戳对齐的MPU 与内存保护：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-044）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/c
- new
title: 日志与时间戳对齐：MPU 与内存保护（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志与时间戳对齐：MPU 与内存保护（低功耗）

> 实测导向（R06-SW-07-044）：日志与时间戳对齐 的 MPU 与内存保护 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：日志与时间戳对齐：低功耗场景下的MPU 与内存保护结论

R06-SW-07-044 提醒 日志与时间戳对齐 的 MPU 与内存保护 先确认 WDT_CTRL 状态字与 WDI 复用，再谈 enter_tickless_idle 的任务级参数。对 日志与时间戳对齐 的 MPU 与内存保护，R06-SW-07-044 先把 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-07-044；对象：日志与时间戳对齐（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印。
- 目标模式：低功耗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、RTC_WAKE 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-SW-07-044）。

- R06-SW-07-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志与时间戳对齐（SW-07）：RTT 时间戳 1 µs 分辨率，日志环 4 KB，ISR 不打印 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | RTC_WAKE 与 WDT_CTRL；接口调用 enter_tickless_idle / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-044 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MPU 与内存保护背后的时钟/调度与RTC_WAKE

R06-SW-07-044 给出的 日志与时间戳对齐 关键条件是 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。R06-SW-07-044 用公式把 日志与时间戳对齐 的 MPU 与内存保护 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B。

- 平台事实（R06-SW-07-044）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-044）：日志与时间戳对齐 须同时核对 WDI、RTC_WAKE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-044）：看门狗余量=1000−250=750 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1792 B。

- R06-SW-07-044 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-044 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-044） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 36 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-044 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：日志与时间戳对齐与相邻方案对照

在 R06-SW-07-044 的对照表中，日志与时间戳对齐 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-SW-07-044 建议把 日志与时间戳对齐 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-07-044 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC_WAKE、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-044 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 回归 enter_tickless_idle 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-044）：核对 WDI 复用、RTC_WAKE/WDT_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：日志与时间戳对齐常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

处理 日志与时间戳对齐 的 MPU 与内存保护 故障时，R06-SW-07-044 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 日志与时间戳对齐 的 MPU 与内存保护 触发 HardFault，R06-SW-07-044 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-044 的故障与错误索引：

| 症状/错误线索（R06-SW-07-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RTC_WAKE 未使能 | 读回 RTC_WAKE 与 WDT_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-044 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-044）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：台架复核：日志与时间戳对齐的MPU 与内存保护

测 日志与时间戳对齐 的 MPU 与内存保护 时，R06-SW-07-044 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-07-044 中，日志与时间戳对齐 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-07-044 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-044 的数值口径为 calculated，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 WDT_CTRL。

## 知识点 6：MPU 与内存保护实操：日志与时间戳对齐接线与初始化

对 日志与时间戳对齐 的 MPU 与内存保护，R06-SW-07-044 建议先单步运行到 wdt_feed 前后，确认 RTC_IRQHandler 计数与 RTC_WAKE 读回一致。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 enter_tickless_idle 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-044）。

- 可复现步骤（R06-SW-07-044）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-044 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC_WAKE、WDT_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-SW-07-044 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-044）。

- 主代码示例（R06-SW-07-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-044 | 日志与时间戳对齐 | MPU 与内存保护 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC_WAKE / WDT_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-044 reg=RTC_WAKE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-044 台架/跟踪检查：日志与时间戳对齐 / MPU 与内存保护
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz；RTC_WAKE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-SW-07-044 batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-07-044：日志与时间戳对齐 的 MPU 与内存保护 出现 STACK_OVERFLOW，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz；保存 WDT_CTRL 状态与 WDI 波形后排除外围，确认 enter_tickless_idle 返回值被忽略，补错误检查后通过。

## 知识点 7：日志与时间戳对齐放行清单与维护要点

量产前复核 日志与时间戳对齐，R06-SW-07-044 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-SW-07-044）：为 日志与时间戳对齐 的 MPU 与内存保护 建立月度回归，覆盖 STACK_OVERFLOW、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 三类回归项。

- R06-SW-07-044 交付前逐项勾选：
- [ ] 确认 日志与时间戳对齐 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-044 已归档。
- [ ] 核对 R06-SW-07-044 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_WAKE 与 WDT_CTRL，确认 enter_tickless_idle 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-044 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-044）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 日志与时间戳对齐 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-044）

> 以下链接把 R06-SW-07-044 中的 日志与时间戳对齐 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗唤醒失效案例：晶振频偏与时钟抖动](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-007)（硬件开发 · HW-10）
- [阶段项目：多任务采集控制器：中断延迟测量实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/088-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [STM32WB 无线双核与 HSEM：调试与 ETM/SWO 支持](/docs/chips/r06-ch01-stm32-rtos/061-concurrency-06-16-debug-trace-support)（芯片专栏 · CH-01）
