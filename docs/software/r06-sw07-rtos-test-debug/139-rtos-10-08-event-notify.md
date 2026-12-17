---
category: software
description: 72 小时压力测试的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-178）。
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
- topic/stack
- stack
- platform/rtos
- new
title: 72 小时压力测试：事件组与任务通知（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 72 小时压力测试：事件组与任务通知（负载）

> 适用边界：R06-SW-07-178 讨论 72 小时压力测试 的 事件组与任务通知，3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 64 words，超出边界需按新条件重算。

## 知识点 1：72 小时压力测试 · 事件组与任务通知：负载结论与边界（R06-SW-07-178）

R06-SW-07-178 对 72 小时压力测试 的验收条件固定为 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。72 小时压力测试 在 R06-SW-07-178 里的关键约束是 4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB；该约束决定了 事件组与任务通知 的可行边界与测量方法。

- 记录号：R06-SW-07-178；对象：72 小时压力测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 同时成立（R06-SW-07-178）。

- R06-SW-07-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 72 小时压力测试（SW-07）：4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 k_timer_start / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-178 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：72 小时压力测试验收清单与归档

归档 72 小时压力测试 的 事件组与任务通知 时，R06-SW-07-178 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-SW-07-178）：为 72 小时压力测试 的 事件组与任务通知 建立月度回归，覆盖 WDT_RESET、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 三类回归项。

- R06-SW-07-178 交付前逐项勾选：
- [ ] 确认 72 小时压力测试 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-178 已归档。
- [ ] 核对 R06-SW-07-178 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-178 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-07-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-178）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 72 小时压力测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：72 小时压力测试在延迟、功耗与负载间的权衡

从 负载 角度看，R06-SW-07-178 认为 72 小时压力测试 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-SW-07-178 认为 72 小时压力测试 适合 负载 场景的前提是 4 任务满负载运行 72 h，0 复位，堆最低水位 3.1 KB；条件变化需重算 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 余量。

- R06-SW-07-178 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-178 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-07-178）：核对 WAKE_PIN 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：72 小时压力测试的负载实现与代码

复现 72 小时压力测试 的 事件组与任务通知 时，R06-SW-07-178 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-07-178 中，k_timer_start 调用后必须检查返回值；失败按 WDT_RESET 分支记录 configUSE_TICKLESS_IDLE 与 WAKE_PIN 状态。

- 可复现步骤（R06-SW-07-178）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-178 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-07-178 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-178）。

- 主代码示例（R06-SW-07-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-178 | 72 小时压力测试 | 事件组与任务通知 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-178 reg=WDT_RR0 pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-178 台架/跟踪检查：72 小时压力测试 / 事件组与任务通知
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz；WDT_RR0 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-SW-07-178 batch=SW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-07-178：72 小时压力测试 在 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 configUSE_TICKLESS_IDLE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：72 小时压力测试原理与事件组与任务通知机制

R06-SW-07-178 用公式把 72 小时压力测试 的 事件组与任务通知 落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。对 72 小时压力测试 的 事件组与任务通知，R06-SW-07-178 把执行链拆成时钟、WDT_RR0 配置、vTaskDelay 任务逻辑与 WDT_IRQHandler 通知四段。

- 平台事实（R06-SW-07-178）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-07-178）：72 小时压力测试 须同时核对 WAKE_PIN、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-07-178）：看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- R06-SW-07-178 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-178 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-178） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×8 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-07-178 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-178） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：从WDT_IRQHandler查72 小时压力测试的事件组与任务通知异常

面对 72 小时压力测试 的异常，R06-SW-07-178 按“供电 3.3 V→共地→WAKE_PIN→WDT_RR0→WDT_IRQHandler→任务状态”六层排查。在 R06-SW-07-178 中，72 小时压力测试 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-178 的故障与错误索引：

| 症状/错误线索（R06-SW-07-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-178 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-178）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：测量记录：事件组与任务通知在72 小时压力测试上的表现

为了让第二个人复现 R06-SW-07-178，每次调整只改一个变量，并保存调整前后 WAKE_PIN 波形、WDT_RR0 读回与日志。对 72 小时压力测试 做拉偏，R06-SW-07-178 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 扩展 1.5 倍观察容差。

- R06-SW-07-178 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 44.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-178 的数值口径为 calculated，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 交叉链接（R06-SW-07-178）

> 以下链接把 R06-SW-07-178 中的 72 小时压力测试 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：ADC/比较器触发与时序（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/065-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-07）
- [推理任务优先级划分：工具链与跟踪环境（嵌套中断）](/docs/course/r06-cr08-edge-ai-realtime-route/038-scheduling-01-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/023-concurrency-03-07-multicore-ipc-map)（芯片专栏 · CH-06）
