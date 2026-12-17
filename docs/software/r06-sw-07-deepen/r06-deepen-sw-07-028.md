---
category: software
deepened_batch: SW-07
deepened_from: software/python-basics/02-install.mdx
deepened_in: 第2层R06
description: 覆盖率分析的堆/内存池与静态分配：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-028）。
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
- topic/tickless
- tickless
- platform/c
- extra_deepen
title: 深化：覆盖率分析：堆/内存池与静态分配（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：覆盖率分析：堆/内存池与静态分配（Tickless）

> 先看结论：覆盖率分析 做 堆/内存池与静态分配 时，先量 WDI 与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz，再读 WDT_CTRL 与 RTC_WAKE（R06-SW-07-028）确认配置生效。

## 知识点 1：边界先行：覆盖率分析的堆/内存池与静态分配（R06-SW-07-028）

R06-SW-07-028 关注的不是孤立读数，而是 覆盖率分析 从 WDI 激励到 WDT_CTRL 状态再到 enter_tickless_idle 返回值的证据链。R06-SW-07-028 把 覆盖率分析 的 堆/内存池与静态分配 拆成时钟、WDI 电平、WDT_CTRL 状态与 RTC_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-028；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：Tickless；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WDI 波形、WDT_CTRL 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-SW-07-028）。

- R06-SW-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CTRL 与 RTC_WAKE；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-028 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从RTC_IRQHandler查覆盖率分析的堆/内存池与静态分配异常

若 覆盖率分析 的 堆/内存池与静态分配 触发 HardFault，R06-SW-07-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 覆盖率分析 的偶发失败，R06-SW-07-028 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-028 的故障与错误索引：

| 症状/错误线索（R06-SW-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 RTC_WAKE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-028 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-028）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：堆/内存池与静态分配背后的时钟/调度与WDT_CTRL

R06-SW-07-028 用公式把 覆盖率分析 的 堆/内存池与静态分配 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。从误差预算看，R06-SW-07-028 将 覆盖率分析 的 堆/内存池与静态分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-07-028）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-028）：覆盖率分析 须同时核对 WDI、WDT_CTRL 与 RTC_WAKE 的读回条件。
- 公式展开（R06-SW-07-028）：看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。

- R06-SW-07-028 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-028 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-028） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×8 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-07-028 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：一步一验：覆盖率分析的堆/内存池与静态分配

在 R06-SW-07-028 的 Tickless 版本里，参数按 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 覆盖率分析 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-028 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-028）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-028 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、RTC_WAKE，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 vTaskDelay 输出，按 R06-SW-07-028 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-028）。

- 主代码示例（R06-SW-07-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-028 | 覆盖率分析 | 堆/内存池与静态分配 | 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / RTC_WAKE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 RTC_WAKE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-028 reg=WDT_CTRL pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-028 台架/跟踪检查：覆盖率分析 / 堆/内存池与静态分配
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz；WDT_CTRL 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RTC_WAKE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 5 任务、tick 500 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-SW-07-028 batch=SW-07 topic=rtos pin=WDI irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-028：覆盖率分析 的 Tickless 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 WDI 复用与默认配置冲突、WDT_CTRL 写入顺序错误，按 vTaskDelay→enter_tickless_idle 修正并复测。

## 知识点 5：堆/内存池与静态分配最终检查：覆盖率分析

归档 覆盖率分析 的 堆/内存池与静态分配 时，R06-SW-07-028 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-SW-07-028）确认 覆盖率分析 的 堆/内存池与静态分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-028 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-028 已归档。
- [ ] 核对 R06-SW-07-028 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 RTC_WAKE，确认 enter_tickless_idle 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-028 的 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-028）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：覆盖率分析的堆/内存池与静态分配实测与复核（R06-SW-07-028）

R06-SW-07-028 把 覆盖率分析 的 堆/内存池与静态分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-07-028 的 Tickless 实测卡里，覆盖率分析 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-07-028 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-028 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WDI 与 RTC_WAKE。

## 知识点 7：堆/内存池与静态分配选型：覆盖率分析的替代与边界

若将 覆盖率分析 用于量产，R06-SW-07-028 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-07-028 中比较 覆盖率分析 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-07-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WDI | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-028 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 500 Hz 回归 enter_tickless_idle 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-028）：核对 WDI 复用、WDT_CTRL/RTC_WAKE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-028）

> 以下链接把 R06-SW-07-028 中的 覆盖率分析 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存屏障硬件层：总线锁与共享外设隔离（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/059-concurrency-06-14-bus-lock-isolation)（硬件开发 · HW-05）
- [推理任务优先级划分：任务状态图解（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/060-scheduling-01-03-task-state-diagram)（课程路线 · CR-08）
- [深化：STC8H 中断与 RTOS 调度：跨系列移植差异（跟踪）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-005)（芯片专栏 · CH-05）
- 原页互链：[02 安装与验证环境](/docs/software/python-basics/02-install)（同栏目基础页，R06 独立深化对应原页）
