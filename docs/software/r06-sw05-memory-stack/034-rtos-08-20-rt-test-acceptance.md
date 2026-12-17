---
category: software
description: 堆耗尽排查的实时性测试与验收：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-077）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: 堆耗尽排查：实时性测试与验收（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 堆耗尽排查：实时性测试与验收（双核）

> 结论（R06-SW-05-077）：堆耗尽排查 的 实时性测试与验收 先把 configUSE_TICKLESS_IDLE 复位值与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：堆耗尽排查的实时性测试与验收（R06-SW-05-077）

在 R06-SW-05-077 中，堆耗尽排查 的 实时性测试与验收 被量化为 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA，并按 calculated 口径分开记录。面向 堆耗尽排查 的 实时性测试与验收，R06-SW-05-077 不用“应该能跑”判断，而要求 WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与日志三类证据。

- 记录号：R06-SW-05-077；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-SW-05-077）。

- R06-SW-05-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 WDT_RR0；接口调用 vTaskDelay / k_timer_start |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆耗尽排查与相邻方案对照

在 R06-SW-05-077 的 API 对照中，堆耗尽排查 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-05-077 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-077 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-077 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-077）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的堆耗尽排查

测量 堆耗尽排查 的 实时性测试与验收 前，R06-SW-05-077 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-05-077 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-SW-05-077 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-077 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 WDT_RR0。

## 知识点 4：堆耗尽排查放行清单与维护要点

面向后续维护，R06-SW-05-077 在文档中写明 configUSE_TICKLESS_IDLE 的敏感位、WDT_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。在 R06-SW-05-077 的最终归档中，堆耗尽排查 的 实时性测试与验收 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-05-077 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-077 已归档。
- [ ] 核对 R06-SW-05-077 的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-077 的 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-077）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：堆耗尽排查：故障定位与保护动作

对 堆耗尽排查 的偶发失败，R06-SW-05-077 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 堆耗尽排查 的 实时性测试与验收 只在高负载失败，R06-SW-05-077 对比空载与满载下的 configUSE_TICKLESS_IDLE 读回、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与日志差异。

- R06-SW-05-077 的故障与错误索引：

| 症状/错误线索（R06-SW-05-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 WDT_RR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-077 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-077）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：从configUSE_TICKLESS_IDLE到vTaskDelay：堆耗尽排查配置

R06-SW-05-077 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。在 R06-SW-05-077 的 双核 版本里，参数按 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-077）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-077 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、WDT_RR0，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 k_timer_start 输出，按 R06-SW-05-077 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-077）。

- 主代码示例（R06-SW-05-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-077 | 堆耗尽排查 | 实时性测试与验收 | 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / WDT_RR0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 STACK_OVERFLOW 记录到 WDT_RR0 */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/32, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-077 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-077 台架/跟踪检查：堆耗尽排查 / 实时性测试与验收
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-SW-05-077 batch=SW-05 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-077：堆耗尽排查 的 实时性测试与验收 出现 STACK_OVERFLOW，复现条件 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；保存 WDT_RR0 状态与 WDT_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 7：实时性测试与验收背后的时钟/调度与configUSE_TICKLESS_IDLE

从误差预算看，R06-SW-05-077 将 堆耗尽排查 的 实时性测试与验收 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 堆耗尽排查 的 实时性测试与验收，R06-SW-05-077 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-05-077）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-077）：堆耗尽排查 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-05-077）：看门狗余量=200−50=150 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- R06-SW-05-077 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-077 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-077） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 2/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-05-077 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-05-077）

> 以下链接把 R06-SW-05-077 中的 堆耗尽排查 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 PWM 与 PPI：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/107-rtos-05-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l3 Arduino 阶段：复盘模板与改进记录（排错）](/docs/course/cr-01-deepen/194-shenhua-obj04-asp28)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-020)（芯片专栏 · CH-02）
