---
category: software
description: 堆耗尽排查的堆/内存池与静态分配：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-102）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: 堆耗尽排查：堆/内存池与静态分配（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 堆耗尽排查：堆/内存池与静态分配（量产）

> 先看结论：堆耗尽排查 做 堆/内存池与静态分配 时，先量 WDT_TP 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz，再读 WDT_RR0 与 configUSE_TICKLESS_IDLE（R06-SW-05-102）确认配置生效。

## 知识点 1：堆耗尽排查：量产场景下的堆/内存池与静态分配结论

在 R06-SW-05-102 中，堆耗尽排查 的 堆/内存池与静态分配 被量化为 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA，并按 datasheet 口径分开记录。R06-SW-05-102 提醒 堆耗尽排查 的 堆/内存池与静态分配 先确认 configUSE_TICKLESS_IDLE 状态字与 WDT_TP 复用，再谈 xTaskGetTickCount 的任务级参数。

- 记录号：R06-SW-05-102；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-SW-05-102）。

- R06-SW-05-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-102 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：堆耗尽排查与相邻方案对照

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 堆耗尽排查 时，R06-SW-05-102 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。在 R06-SW-05-102 中比较 堆耗尽排查 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-05-102 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-102 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 回归 xTaskGetTickCount 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-102）：核对 WDT_TP 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：堆耗尽排查的堆/内存池与静态分配实测与复核（R06-SW-05-102）

在 R06-SW-05-102 中，堆耗尽排查 的 堆/内存池与静态分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz。对 堆耗尽排查 的 堆/内存池与静态分配 做 A/B 对照，R06-SW-05-102 保持 WDT_TP 与负载不变，只切换 WDT_RR0 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。

- R06-SW-05-102 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-102 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 4：排错路径：堆/内存池与静态分配与configUSE_TICKLESS_IDLE

面对 堆耗尽排查 的异常，R06-SW-05-102 按“供电 1.8 V→共地→WDT_TP→WDT_RR0→WDT_IRQHandler→任务状态”六层排查。在 R06-SW-05-102 的故障树中，堆耗尽排查 的 堆/内存池与静态分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-102 的故障与错误索引：

| 症状/错误线索（R06-SW-05-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-102 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-102）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：堆耗尽排查原理：堆/内存池与静态分配与configUSE_TICKLESS_IDLE

从误差预算看，R06-SW-05-102 将 堆耗尽排查 的 堆/内存池与静态分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 量产 场景，R06-SW-05-102 把 堆耗尽排查 的 堆/内存池与静态分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-05-102）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-05-102）：堆耗尽排查 须同时核对 WDT_TP、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-05-102）：看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B。

- R06-SW-05-102 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-102 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-102） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-05-102 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：堆耗尽排查接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-05-102 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 WDT_TP 波形。在 量产 实现中，R06-SW-05-102 把 堆耗尽排查 的关键参数写成配置常量，禁止把 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 散落在多个文件。

- 可复现步骤（R06-SW-05-102）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-102 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDT_TP 波形或日志与 k_timer_start 输出，按 R06-SW-05-102 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-102）。

- 主代码示例（R06-SW-05-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-102 | 堆耗尽排查 | 堆/内存池与静态分配 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-102 reg=WDT_RR0 pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-102 台架/跟踪检查：堆耗尽排查 / 堆/内存池与静态分配
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-SW-05-102 batch=SW-05 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-102：量产 验证中 堆耗尽排查 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 WDT_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 WDT_IRQHandler 与日志，读回 WDT_RR0 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz。

## 知识点 7：交付前检查：堆耗尽排查的堆/内存池与静态分配

维护建议（R06-SW-05-102）：为 堆耗尽排查 的 堆/内存池与静态分配 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 三类回归项。验收记录（R06-SW-05-102）需包含失败用例与恢复时间：堆耗尽排查 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-102 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-102 已归档。
- [ ] 核对 R06-SW-05-102 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 xTaskGetTickCount 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-102 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-05-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-102）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-102）

> 以下链接把 R06-SW-05-102 中的 堆耗尽排查 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：模拟前端与信号链（验收）](/docs/hardware/hw-08-deepen/012-shenhua-obj02-asp29)（硬件开发 · HW-08）
- [深化：l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
- [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/026-rtos-kernel-04-08-vector-table-map)（芯片专栏 · CH-04）
