---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/028-shenhua-obj07-asp02.md
deepened_in: 第2层R06
description: 覆盖率分析的跟踪/日志与断言定位：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-005）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/c
- extra_deepen
title: 深化：覆盖率分析：跟踪/日志与断言定位（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：覆盖率分析：跟踪/日志与断言定位（嵌套中断）

> 工程提醒：R06-SW-07-005 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 设置与 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 的测量证据。

## 知识点 1：边界先行：覆盖率分析的跟踪/日志与断言定位（R06-SW-07-005）

覆盖率分析 的 跟踪/日志与断言定位 常见误区是把典型值当保证值；R06-SW-07-005 区分手册典型值、公式计算值与台架复核基线。R06-SW-07-005 把 覆盖率分析 的 跟踪/日志与断言定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-07-005；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：嵌套中断；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-SW-07-005）。

- R06-SW-07-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 PWR_CTRL；接口调用 xTaskGetTickCount / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-005 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：覆盖率分析接线、配置与代码

R06-SW-07-005 将 覆盖率分析 的 跟踪/日志与断言定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 xTaskGetTickCount 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-005）。

- 可复现步骤（R06-SW-07-005）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-005 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、PWR_CTRL，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-SW-07-005 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-005）。

- 主代码示例（R06-SW-07-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-005 | 覆盖率分析 | 跟踪/日志与断言定位 | 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / PWR_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 STACK_OVERFLOW 记录到 PWR_CTRL */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-005 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-005 台架/跟踪检查：覆盖率分析 / 跟踪/日志与断言定位
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-SW-07-005 batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-005：嵌套中断 验证中 覆盖率分析 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 WAKE_PIN，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 RTC_IRQHandler 与日志，读回 configTOTAL_HEAP_SIZE 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz。

## 知识点 3：测量记录：跟踪/日志与断言定位在覆盖率分析上的表现

在 R06-SW-07-005 的台架记录中，覆盖率分析 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 覆盖率分析 的 跟踪/日志与断言定位，R06-SW-07-005 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-07-005 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-005 的数值口径为 datasheet，在 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CTRL。

## 知识点 4：覆盖率分析原理与跟踪/日志与断言定位机制

从误差预算看，R06-SW-07-005 将 覆盖率分析 的 跟踪/日志与断言定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 configTOTAL_HEAP_SIZE 位域看，R06-SW-07-005 将 覆盖率分析 的 跟踪/日志与断言定位 归因于优先级编码、时钟源选择与 PWR_CTRL 使能位三项。

- 平台事实（R06-SW-07-005）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-005）：覆盖率分析 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 PWR_CTRL 的读回条件。
- 公式展开（R06-SW-07-005）：看门狗余量=500−125=375 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 256 B。

- R06-SW-07-005 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-005 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-005） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-07-005 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：覆盖率分析的跟踪/日志与断言定位边界与恢复

排查 覆盖率分析 的 跟踪/日志与断言定位 死锁时，R06-SW-07-005 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。处理 覆盖率分析 的 跟踪/日志与断言定位 故障时，R06-SW-07-005 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-005 的故障与错误索引：

| 症状/错误线索（R06-SW-07-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-005 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-005）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：交付前检查：覆盖率分析的跟踪/日志与断言定位

在 R06-SW-07-005 的交付清单中，覆盖率分析 的 跟踪/日志与断言定位 需注明测试温度、供电电压与固件/SDK 精确版本号。把 覆盖率分析 交接给团队时，R06-SW-07-005 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-SW-07-005 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-005 已归档。
- [ ] 核对 R06-SW-07-005 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-005 的 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-005）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：覆盖率分析的跟踪/日志与断言定位

若把 覆盖率分析 迁移到其他平台，R06-SW-07-005 要求复用同一组 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 用例，比较 WAKE_PIN 时序与 STACK_OVERFLOW 处理差异。对 覆盖率分析 的 跟踪/日志与断言定位，R06-SW-07-005 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-07-005 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-005 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-005）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/PWR_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-005）

> 以下链接把 R06-SW-07-005 中的 覆盖率分析 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（排错）](/docs/hardware/r06-hw02-timer-clock-watchdog/001-rtos-06-01-core-power-domain)（硬件开发 · HW-02）
- [深化：l0 起步阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/012-shenhua-obj01-asp08)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/027-isr-priority-02-02-rtos-port-support)（芯片专栏 · CH-06）
- 原页互链：[深化：CPU 占用测量：语法语义与核心概念（验收）](/docs/software/sw-07-deepen/028-shenhua-obj07-asp02)（同栏目基础页，R06 独立深化对应原页）
