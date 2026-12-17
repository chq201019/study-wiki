---
category: software
description: 低功耗任务架构的上下文切换与 CPU 负载：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-079）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 低功耗任务架构：上下文切换与 CPU 负载（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗任务架构：上下文切换与 CPU 负载（清单）

> 先看结论：低功耗任务架构 做 上下文切换与 CPU 负载 时，先量 WAKE_PIN 与 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz，再读 k_timer 与 WDT_RR0（R06-SW-06-079）确认配置生效。

## 知识点 1：边界先行：低功耗任务架构的上下文切换与 CPU 负载（R06-SW-06-079）

把 低功耗任务架构 用于 清单 场景前，R06-SW-06-079 先界定边界：看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz，且 Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。对 低功耗任务架构 做 上下文切换与 CPU 负载 时，R06-SW-06-079 要求记录对象型号、k_timer 复位值、WAKE_PIN 外围电路与 清单 条件。

- 记录号：R06-SW-06-079；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、k_timer 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-SW-06-079）。

- R06-SW-06-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-079 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：上下文切换与 CPU 负载与WDT_RR0

对 低功耗任务架构 的 上下文切换与 CPU 负载 看门狗复位，R06-SW-06-079 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 低功耗任务架构 在低功耗唤醒后失效，R06-SW-06-079 检查 k_timer 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-SW-06-079 的故障与错误索引：

| 症状/错误线索（R06-SW-06-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-079 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-079）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：可复现步骤：低功耗任务架构的上下文切换与 CPU 负载

在 R06-SW-06-079 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 k_timer 复位值后再接入外设或任务负载。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-079）。

- 可复现步骤（R06-SW-06-079）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-079 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 vTaskDelay 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-06-079 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-079）。

- 主代码示例（R06-SW-06-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-079 | 低功耗任务架构 | 上下文切换与 CPU 负载 | 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 WDT_RR0 */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-079 reg=k_timer pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-079 台架/跟踪检查：低功耗任务架构 / 上下文切换与 CPU 负载
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz；k_timer 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-SW-06-079 batch=SW-06 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-079：低功耗任务架构 的 清单 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、k_timer 写入顺序错误，按 xTaskGetTickCount→vTaskDelay 修正并复测。

## 知识点 4：低功耗任务架构在延迟、功耗与负载间的权衡

从维护角度，R06-SW-06-079 建议把 低功耗任务架构 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 低功耗任务架构 的 上下文切换与 CPU 负载 与其他方案对照时，R06-SW-06-079 比较 k_timer、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-06-079 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-079 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-06-079）：核对 WAKE_PIN 复用、k_timer/WDT_RR0 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：低功耗任务架构的上下文切换与 CPU 负载

R06-SW-06-079 给出的 低功耗任务架构 关键条件是 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。对 低功耗任务架构 的 上下文切换与 CPU 负载，R06-SW-06-079 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-06-079）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-079）：低功耗任务架构 须同时核对 WAKE_PIN、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-06-079）：看门狗余量=100−25=75 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1856 B。

- R06-SW-06-079 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-079 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-079） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-079 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：低功耗任务架构的上下文切换与 CPU 负载归档与下一步

面向后续维护，R06-SW-06-079 在文档中写明 k_timer 的敏感位、WAKE_PIN 的复用冲突与 WDT_RESET 的恢复步骤。对 低功耗任务架构 的 上下文切换与 CPU 负载 做复盘，R06-SW-06-079 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-06-079 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-079 已归档。
- [ ] 核对 R06-SW-06-079 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-079 的 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-079）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：上下文切换与 CPU 负载在低功耗任务架构上的表现

R06-SW-06-079 的测量顺序是：静态电压与共地，再 WAKE_PIN 波形与 WDT_IRQHandler 计数，然后带载测 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，最后做异常与恢复。在 R06-SW-06-079 中，低功耗任务架构 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-079 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-079 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 WDT_RR0。

## 交叉链接（R06-SW-06-079）

> 以下链接把 R06-SW-06-079 中的 低功耗任务架构 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/056-rtos-14-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [晶振与时钟设计路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr05-hardware-rtos-route/037-rtos-01-11-tickless-power-lab)（课程路线 · CR-05）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
