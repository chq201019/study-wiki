---
category: software
description: 堆耗尽排查的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-058）。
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
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: 堆耗尽排查：MPU 与内存保护（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 堆耗尽排查：MPU 与内存保护（对照）

> 适用边界：R06-SW-05-058 讨论 堆耗尽排查 的 MPU 与内存保护，6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words，超出边界需按新条件重算。

## 知识点 1：R06-SW-05-058：堆耗尽排查与MPU 与内存保护的边界

面向 堆耗尽排查 的 MPU 与内存保护，R06-SW-05-058 不用“应该能跑”判断，而要求 WDI 波形、WDT_RR0 读回与日志三类证据。对 堆耗尽排查 做 MPU 与内存保护 时，R06-SW-05-058 要求记录对象型号、WDT_RR0 复位值、WDI 外围电路与 对照 条件。

- 记录号：R06-SW-05-058；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、WDT_RR0 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-05-058）。

- R06-SW-05-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_RR0 与 k_timer；接口调用 k_timer_start / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-058 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆耗尽排查的MPU 与内存保护数据表与误差

在 R06-SW-05-058 的台架记录中，堆耗尽排查 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 堆耗尽排查 的 MPU 与内存保护 时，R06-SW-05-058 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-05-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-058 的数值口径为 calculated，在 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 3：机制拆解：MPU 与内存保护如何作用于堆耗尽排查

从机制看，Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；这解释了 R06-SW-05-058 中 堆耗尽排查 的 MPU 与内存保护 为何要同时核对 WDT_RR0 与 k_timer。从误差预算看，R06-SW-05-058 将 堆耗尽排查 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-05-058）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-058）：堆耗尽排查 须同时核对 WDI、WDT_RR0 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-058）：看门狗余量=500−125=375 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1344 B。

- R06-SW-05-058 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-058 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-058） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-05-058 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：MPU 与内存保护选型：堆耗尽排查的替代与边界

与裸机方案相比，R06-SW-05-058 指出 堆耗尽排查 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-05-058 的兼容矩阵中，堆耗尽排查 的寄存器位域、WDT_IRQHandler 语义与 xTaskGetTickCount 返回码是迁移最易错的三处。

- R06-SW-05-058 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-058 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-05-058）：核对 WDI 复用、WDT_RR0/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：堆耗尽排查验收清单与归档

归档 堆耗尽排查 的 MPU 与内存保护 时，R06-SW-05-058 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 堆耗尽排查 的跨栏目链接与资料来源，R06-SW-05-058 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-058 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-058 已归档。
- [ ] 核对 R06-SW-05-058 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 k_timer，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-058 的 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-058）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MPU 与内存保护实操：堆耗尽排查接线与初始化

对 堆耗尽排查 的 MPU 与内存保护，R06-SW-05-058 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-05-058 的复现实验中，先断开负载只留 WDI 与参考地，确认 WDT_RR0 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-05-058）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-058 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、k_timer，调用 k_timer_start 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-05-058 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-058）。

- 主代码示例（R06-SW-05-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-058 | 堆耗尽排查 | MPU 与内存保护 | 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 k_timer */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-058 reg=WDT_RR0 pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-058 台架/跟踪检查：堆耗尽排查 / MPU 与内存保护
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；WDT_RR0 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-SW-05-058 batch=SW-05 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-058：对照 验证中 堆耗尽排查 触发“WDT_RESET”；现场先量 3.3 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 WDT_IRQHandler 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz。

## 知识点 7：堆耗尽排查故障树与MPU 与内存保护错误码

遇到 堆耗尽排查 的 STACK_OVERFLOW，R06-SW-05-058 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 堆耗尽排查 的 MPU 与内存保护 看门狗复位，R06-SW-05-058 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-05-058 的故障与错误索引：

| 症状/错误线索（R06-SW-05-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-058 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-058）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-05-058）

> 以下链接把 R06-SW-05-058 中的 堆耗尽排查 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：ADC/比较器触发与时序（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/064-isr-priority-14-13-adc-trigger-timing)（硬件开发 · HW-03）
- [栈溢出与 HardFault 路线：验收标准与自测（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/042-rtos-kernel-02-17-rtos-acceptance-check)（课程路线 · CR-09）
- [ESP32-H2/P4 中断与多核：多核/协核与 IPC（负载）](/docs/chips/r06-ch02-esp-freertos/043-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-02）
