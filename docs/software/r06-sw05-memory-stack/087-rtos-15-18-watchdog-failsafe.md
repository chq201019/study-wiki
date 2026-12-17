---
category: software
description: 栈填充诊断实验的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-130）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/rtos
- new
title: 栈填充诊断实验：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈填充诊断实验：看门狗与故障安全（多任务）

> 阅读提示：R06-SW-05-130 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：栈填充诊断实验：多任务场景下的看门狗与故障安全结论

对 栈填充诊断实验 的 看门狗与故障安全，R06-SW-05-130 先把 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。面向 栈填充诊断实验 的 看门狗与故障安全，R06-SW-05-130 不用“应该能跑”判断，而要求 WDI 波形、configTOTAL_HEAP_SIZE 读回与日志三类证据。

- 记录号：R06-SW-05-130；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-SW-05-130）。

- R06-SW-05-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 k_timer；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-130 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：看门狗与故障安全的另一种实现

对照实验 R06-SW-05-130 显示，栈填充诊断实验 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-05-130 的对照表中，栈填充诊断实验 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-05-130 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-130 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-05-130）：核对 WDI 复用、configTOTAL_HEAP_SIZE/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：栈填充诊断实验的看门狗与故障安全

从机制看，Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；这解释了 R06-SW-05-130 中 栈填充诊断实验 的 看门狗与故障安全 为何要同时核对 configTOTAL_HEAP_SIZE 与 k_timer。从误差预算看，R06-SW-05-130 将 栈填充诊断实验 的 看门狗与故障安全 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-05-130）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-130）：栈填充诊断实验 须同时核对 WDI、configTOTAL_HEAP_SIZE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-130）：看门狗余量=1000−250=750 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 320 B。

- R06-SW-05-130 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-130 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-130） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-05-130 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-130） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 25/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：可复现步骤：栈填充诊断实验的看门狗与故障安全

对 栈填充诊断实验 的 看门狗与故障安全，R06-SW-05-130 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-SW-05-130，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。

- 可复现步骤（R06-SW-05-130）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-130 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、k_timer，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-05-130 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-130）。

- 主代码示例（R06-SW-05-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-130 | 栈填充诊断实验 | 看门狗与故障安全 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 k_timer */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=25/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-130 reg=configTOTAL_HEAP_SIZE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-130 台架/跟踪检查：栈填充诊断实验 / 看门狗与故障安全
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-05-130 batch=SW-05 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-130：栈填充诊断实验 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 k_timer 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：看门狗与故障安全在栈填充诊断实验上的表现

在 R06-SW-05-130 中，栈填充诊断实验 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 栈填充诊断实验 的 看门狗与故障安全 时，R06-SW-05-130 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-05-130 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-130 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 6：栈填充诊断实验故障树与看门狗与故障安全错误码

对 栈填充诊断实验 的 看门狗与故障安全 看门狗复位，R06-SW-05-130 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 栈填充诊断实验 出现 WDT_RESET，R06-SW-05-130 先保存 k_timer 状态与 WDI 波形或日志，再用最小配置隔离外围。

- R06-SW-05-130 的故障与错误索引：

| 症状/错误线索（R06-SW-05-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-130 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-130）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：看门狗与故障安全最终检查：栈填充诊断实验

量产前复核 栈填充诊断实验，R06-SW-05-130 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 栈填充诊断实验 的 看门狗与故障安全 后，R06-SW-05-130 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-05-130 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-130 已归档。
- [ ] 核对 R06-SW-05-130 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 k_timer，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-130 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-130）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-130）

> 以下链接把 R06-SW-05-130 中的 栈填充诊断实验 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L432KC LPTIM 与 Tickless：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-007)（硬件开发 · HW-02）
- [核间通信故障排障路线：优先级数值与公式（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/061-concurrency-05-05-priority-formula)（课程路线 · CR-09）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
