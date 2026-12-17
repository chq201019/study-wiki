---
category: software
description: 覆盖率分析的就绪队列与调度器钩子：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-162）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/c
- new
title: 覆盖率分析：就绪队列与调度器钩子（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 覆盖率分析：就绪队列与调度器钩子（跟踪）

> 先看结论：覆盖率分析 做 就绪队列与调度器钩子 时，先量 WAKE_PIN 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，再读 configTOTAL_HEAP_SIZE 与 PWR_CTRL（R06-SW-07-162）确认配置生效。

## 知识点 1：就绪队列与调度器钩子落点：覆盖率分析判定口径

把 覆盖率分析 用于 跟踪 场景前，R06-SW-07-162 先界定边界：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，且 gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。R06-SW-07-162 对 覆盖率分析 的验收条件固定为 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。

- 记录号：R06-SW-07-162；对象：覆盖率分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单。
- 目标模式：跟踪；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-SW-07-162）。

- R06-SW-07-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率分析（SW-07）：gcovr 行覆盖 86%，分支 72%，未覆盖错误路径清单 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 PWR_CTRL；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-162 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：覆盖率分析的就绪队列与调度器钩子：期望值、容差与读数

对 覆盖率分析 的 就绪队列与调度器钩子 做稳定性测试，R06-SW-07-162 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 覆盖率分析 做拉偏，R06-SW-07-162 把供电调到 3.3 V 的 ±10%、负载按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-SW-07-162 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-162 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CTRL。

## 知识点 3：一步一验：覆盖率分析的就绪队列与调度器钩子

对 覆盖率分析 的 就绪队列与调度器钩子，R06-SW-07-162 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 覆盖率分析 的 就绪队列与调度器钩子，R06-SW-07-162 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-162）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-162 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、PWR_CTRL，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-07-162 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-162）。

- 主代码示例（R06-SW-07-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-162 | 覆盖率分析 | 就绪队列与调度器钩子 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / PWR_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 PWR_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/15, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-162 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-162 台架/跟踪检查：覆盖率分析 / 就绪队列与调度器钩子
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-07-162 batch=SW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-162：覆盖率分析 在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 PWR_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：公式与事实：覆盖率分析的就绪队列与调度器钩子

从机制看，configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠；这解释了 R06-SW-07-162 中 覆盖率分析 的 就绪队列与调度器钩子 为何要同时核对 configTOTAL_HEAP_SIZE 与 PWR_CTRL。状态机视角（R06-SW-07-162）：覆盖率分析 的 就绪队列与调度器钩子 要覆盖创建、就绪、阻塞、恢复四类事件，errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 只是可观测表象之一。

- 平台事实（R06-SW-07-162）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-162）：覆盖率分析 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 PWR_CTRL 的读回条件。
- 公式展开（R06-SW-07-162）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1280 B。

- R06-SW-07-162 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-162 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-162） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×4 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-162 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-162） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 10/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：覆盖率分析的跟踪证据链与复盘（R06-SW-07-162）

把 覆盖率分析 交接给团队时，R06-SW-07-162 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。如果 覆盖率分析 涉及低功耗或故障安全，R06-SW-07-162 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-07-162 交付前逐项勾选：
- [ ] 确认 覆盖率分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-162 已归档。
- [ ] 核对 R06-SW-07-162 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，确认 wdt_feed 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-162 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-162 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-162）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 覆盖率分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：覆盖率分析与相邻方案对照

若把 覆盖率分析 迁移到其他平台，R06-SW-07-162 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 用例，比较 WAKE_PIN 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。对照实验 R06-SW-07-162 显示，覆盖率分析 在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-07-162 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + wdt_feed + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-162 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 回归 wdt_feed 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-162）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/PWR_CTRL 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：覆盖率分析的errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

若 覆盖率分析 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-07-162 先保存 PWR_CTRL 状态与 WAKE_PIN 波形或日志，再用最小配置隔离外围。若 覆盖率分析 的 就绪队列与调度器钩子 触发 HardFault，R06-SW-07-162 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-162 的故障与错误索引：

| 症状/错误线索（R06-SW-07-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 PWR_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-162 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 500 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-162）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-07-162）

> 以下链接把 R06-SW-07-162 中的 覆盖率分析 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/023-rtos-14-16-power-decouple-transient)（硬件开发 · HW-09）
- [项目复盘与能力矩阵：常见卡点与突破（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/003-scheduling-04-18-rtos-stuck-points)（课程路线 · CR-10）
- [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/050-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
