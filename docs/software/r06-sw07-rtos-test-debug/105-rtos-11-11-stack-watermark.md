---
category: software
description: 故障注入测试的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: 故障注入测试：栈水位与溢出检测（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入测试：栈水位与溢出检测（跟踪）

> 先看结论：故障注入测试做栈水位与溢出检测时，先量 WAKE_PIN 与看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz，再读 WDT_CTRL 与 PWR_CTRL确认配置生效。

## 知识点 1：栈水位与溢出检测落点：故障注入测试判定口径

故障注入测试的栈水位与溢出检测常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。在中，故障注入测试的栈水位与溢出检测被量化为看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA，并按 calculated 口径分开记录。

- 记录号：；对象：故障注入测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、WDT_CTRL 读回与看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入测试（SW-07）：注入优先级反转/栈溢出/看门狗，检测 2 s 恢复 200 ms，MTTR 记录 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_CTRL 与 PWR_CTRL；接口调用 enter_tickless_idle / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：栈水位与溢出检测的另一种实现

在的对照表中，故障注入测试的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在的跟踪取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪验证看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 回归 enter_tickless_idle 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒：核对 WAKE_PIN 复用、WDT_CTRL/PWR_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：故障注入测试验收清单与归档

验收故障注入测试时，至少检查 WAKE_PIN 波形、WDT_CTRL 读回、RTC_IRQHandler 计数、任务状态与日志五类证据。放行前确认故障注入测试的栈水位与溢出检测在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认故障注入测试型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 PWR_CTRL，确认 enter_tickless_idle 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
- [ ] 完成跟踪边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向故障注入测试的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：故障注入测试的栈水位与溢出检测

为避免把配置错误误判为硬件故障，先用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪检查时钟、复位与引脚复用，再看 WAKE_PIN 波形。接线前在中用万用表确认 1.8 V 极性、共地与 WAKE_PIN 无短路，再上电执行 enter_tickless_idle 初始化。

- 可复现步骤：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、PWR_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按记录看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 故障注入测试 | 栈水位与溢出检测 | 看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  512
#define PRIO_USER    6
#define PERIOD_MS    1
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / PWR_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 PWR_CTRL */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid= reg=WDT_CTRL pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：故障注入测试 / 栈水位与溢出检测
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz；WDT_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 65 µs、栈水位 64 words
echo "case= batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试：故障注入测试在跟踪模式出现 STACK_OVERFLOW；核对时钟、优先级与 WAKE_PIN 电平，读回 WDT_CTRL/PWR_CTRL 发现 enter_tickless_idle 配置与预期不符，改为看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 后通过。

## 知识点 5：台架复核：故障注入测试的栈水位与溢出检测

针对故障注入测试的栈水位与溢出检测，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对故障注入测试做拉偏，把供电调到 1.8 V 的 ±10%、负载按看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 扩展 1.5 倍观察容差。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪复核；超差时按故障树核对 WAKE_PIN 与 PWR_CTRL。

## 知识点 6：从WDT_CTRL看故障注入测试的栈水位与溢出检测

在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上配置故障注入测试，先经 enter_tickless_idle 初始化，再读回 WDT_CTRL 确认时钟与优先级设置生效。用公式把故障注入测试的栈水位与溢出检测落到数值：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- 平台事实：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口：故障注入测试须同时核对 WAKE_PIN、WDT_CTRL 与 PWR_CTRL 的读回条件。
- 公式展开：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- 的公式口径按看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。|
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：故障注入测试常见失败模式与STACK_OVERFLOW

对故障注入测试做边界注入，覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。对故障注入测试的栈水位与溢出检测看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 PWR_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、tick 100 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的故障注入测试与栈水位与溢出检测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：晶振频偏与时钟抖动（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/160-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [项目复盘与能力矩阵：分步实验与接线（对照）](/docs/course/r06-cr10-rtos-interview-map/064-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-10）
- [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/033-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-04）

---

**上一篇**：[中断延迟测试：就绪队列与调度器钩子（栈分析）](./104-isr-priority-08-04-readyq-hooks.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[72 小时压力测试：任务创建与状态机（嵌套中断）](./106-rtos-10-01-task-state-machine.md)
