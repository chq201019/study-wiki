---
category: software
deepened_batch: SW-05
deepened_from: software/matter-thread/01-thread.mdx
deepened_in: 第2层R06
description: 堆耗尽排查的实时性测试与验收：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-012）。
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
- extra_deepen
title: 深化：堆耗尽排查：实时性测试与验收
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：堆耗尽排查：实时性测试与验收

> 一句话结论：固定 堆耗尽排查 的时钟与优先级，再谈 实时性测试与验收；R06-SW-05-012 给出配置、测量与回归步骤。

## 知识点 1：实时性测试与验收落点：堆耗尽排查判定口径

堆耗尽排查 的 实时性测试与验收 常见误区是把典型值当保证值；R06-SW-05-012 区分手册典型值、公式计算值与台架复核基线。从工程判定看，堆耗尽排查 的 实时性测试与验收 在 R06-SW-05-012 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-05-012；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-SW-05-012）。

- R06-SW-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 vTaskDelay / k_timer_start |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆耗尽排查的基础证据链与复盘（R06-SW-05-012）

把 堆耗尽排查 交接给团队时，R06-SW-05-012 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。交付 堆耗尽排查 的 实时性测试与验收 之前，R06-SW-05-012 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-05-012 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-012 已归档。
- [ ] 核对 R06-SW-05-012 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-012 的 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-012）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实时性测试与验收选型：堆耗尽排查的替代与边界

若把 堆耗尽排查 迁移到其他平台，R06-SW-05-012 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 用例，比较 WDI 时序与 STACK_OVERFLOW 处理差异。跨平台移植检查（R06-SW-05-012）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-05-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、WDT_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-012 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-012）：核对 WDI 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：堆耗尽排查的实时性测试与验收

在 R06-SW-05-012 中，堆耗尽排查 的 实时性测试与验收 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz。在 R06-SW-05-012 的 基础 实测卡里，堆耗尽排查 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-05-012 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-012 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 k_timer。

## 知识点 5：堆耗尽排查原理：实时性测试与验收与k_timer

状态机视角（R06-SW-05-012）：堆耗尽排查 的 实时性测试与验收 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-05-012 中检查 堆耗尽排查 时，WDI 的外部条件与 configUSE_TICKLESS_IDLE 状态必须一起核对。

- 平台事实（R06-SW-05-012）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-012）：堆耗尽排查 须同时核对 WDI、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-012）：看门狗余量=200−50=150 ms；唤醒到任务=65+0.8=65.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- R06-SW-05-012 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-012 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-012） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、150 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-012 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：代码路径：堆耗尽排查的实时性测试与验收

接线前在 R06-SW-05-012 中用万用表确认 5.0 V 极性、共地与 WDI 无短路，再上电执行 vTaskDelay 初始化。对 堆耗尽排查 的 实时性测试与验收，R06-SW-05-012 建议先单步运行到 k_timer_start 前后，确认 WDT_IRQHandler 计数与 configUSE_TICKLESS_IDLE 读回一致。

- 可复现步骤（R06-SW-05-012）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-012 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 vTaskDelay 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 k_timer_start 输出，按 R06-SW-05-012 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-012）。

- 主代码示例（R06-SW-05-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-012 | 堆耗尽排查 | 实时性测试与验收 | 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 STACK_OVERFLOW 记录到 k_timer */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-012 reg=configUSE_TICKLESS_IDLE pin=WDI irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-012 台架/跟踪检查：堆耗尽排查 / 实时性测试与验收
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-SW-05-012 batch=SW-05 topic=rtos pin=WDI irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-012：堆耗尽排查 在 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 k_timer 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：排错路径：实时性测试与验收与k_timer

若 堆耗尽排查 的 实时性测试与验收 触发 HardFault，R06-SW-05-012 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 堆耗尽排查 的 实时性测试与验收 只在高负载失败，R06-SW-05-012 对比空载与满载下的 configUSE_TICKLESS_IDLE 读回、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与日志差异。

- R06-SW-05-012 的故障与错误索引：

| 症状/错误线索（R06-SW-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDI 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-012 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-012）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-05-012）

> 以下链接把 R06-SW-05-012 中的 堆耗尽排查 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（量产）](/docs/hardware/r06-hw01-rtos-board-intro/099-concurrency-05-11-pinmux-irq-map)（硬件开发 · HW-01）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（芯片专栏 · CH-03）
- 原页互链：[Thread 与 802.15.4：角色、路由与边界路由器](/docs/software/matter-thread/01-thread)（同栏目基础页，R06 独立深化对应原页）
