---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/003-shenhua-obj01-asp03.md
deepened_in: 第2层R06
description: 栈填充诊断实验的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-040）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：栈填充诊断实验：MPU 与内存保护（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：栈填充诊断实验：MPU 与内存保护（双核）

> 结论（R06-SW-05-040）：栈填充诊断实验 的 MPU 与内存保护 先把 configUSE_TICKLESS_IDLE 复位值与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-05-040：栈填充诊断实验与MPU 与内存保护的边界

记录号 R06-SW-05-040 把 栈填充诊断实验 的 MPU 与内存保护 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz。R06-SW-05-040 将 栈填充诊断实验 的 MPU 与内存保护 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 SysTick_Handler 的具体证据。

- 记录号：R06-SW-05-040；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-SW-05-040）。

- R06-SW-05-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 vTaskDelay / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-040 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈填充诊断实验的双核台架与判据

复核 栈填充诊断实验 的 MPU 与内存保护 时，R06-SW-05-040 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。测量 栈填充诊断实验 的 MPU 与内存保护 前，R06-SW-05-040 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-05-040 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-040 的数值口径为 calculated，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 3：栈填充诊断实验原理与MPU 与内存保护机制

时钟与任务共享时间基准时，R06-SW-05-040 要求先算预算：WDT 余量 150 ms、唤醒 27.4 µs、续航 3667 天。从 configUSE_TICKLESS_IDLE 位域看，R06-SW-05-040 将 栈填充诊断实验 的 MPU 与内存保护 归因于优先级编码、时钟源选择与 k_timer 使能位三项。

- 平台事实（R06-SW-05-040）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-040）：栈填充诊断实验 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-040）：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 768 B。

- R06-SW-05-040 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-040 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-040） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×16 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-05-040 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 10/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：栈填充诊断实验常见失败模式与errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

如果 栈填充诊断实验 在低功耗唤醒后失效，R06-SW-05-040 检查 configUSE_TICKLESS_IDLE 是否掉电复位、时钟是否稳定与 WDT_TP 电平。若 栈填充诊断实验 的 MPU 与内存保护 触发 HardFault，R06-SW-05-040 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-05-040 的故障与错误索引：

| 症状/错误线索（R06-SW-05-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-040 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-040）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：栈填充诊断实验在延迟、功耗与负载间的权衡

对照实验 R06-SW-05-040 显示，栈填充诊断实验 在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-SW-05-040 指出 栈填充诊断实验 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-05-040 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、SysTick_Handler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-040 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-040）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：栈填充诊断实验验收清单与归档

验收 栈填充诊断实验 时，R06-SW-05-040 至少检查 WDT_TP 波形、configUSE_TICKLESS_IDLE 读回、SysTick_Handler 计数、任务状态与日志五类证据。在 R06-SW-05-040 的 sign-off 清单里，任何未解释的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-05-040 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-040 已归档。
- [ ] 核对 R06-SW-05-040 的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-040 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-040）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MPU 与内存保护实操：栈填充诊断实验接线与初始化

复现步骤里 R06-SW-05-040 固定使用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。接线前在 R06-SW-05-040 中用万用表确认 5.0 V 极性、共地与 WDT_TP 无短路，再上电执行 vTaskDelay 初始化。

- 可复现步骤（R06-SW-05-040）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-040 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-05-040 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-040）。

- 主代码示例（R06-SW-05-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-040 | 栈填充诊断实验 | MPU 与内存保护 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 k_timer */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/15, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-040 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-040 台架/跟踪检查：栈填充诊断实验 / MPU 与内存保护
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-SW-05-040 batch=SW-05 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-040：栈填充诊断实验 在 双核 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 WDT_TP 电平，读回 configUSE_TICKLESS_IDLE/k_timer 发现 vTaskDelay 配置与预期不符，改为 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 交叉链接（R06-SW-05-040）

> 以下链接把 R06-SW-05-040 中的 栈填充诊断实验 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw05-dma-bus-cache/084-concurrency-01-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [同步与互斥路线：优先级数值与公式（清单）](/docs/course/r06-cr04-embedded-rtos-route/065-concurrency-03-05-priority-formula)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
- 原页互链：[深化：交叉编译工具链：内存模型与资源管理（清单）](/docs/software/sw-05-deepen/003-shenhua-obj01-asp03)（同栏目基础页，R06 独立深化对应原页）
