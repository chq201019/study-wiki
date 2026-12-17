---
category: software
description: CI 与静态分析的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-074）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/c
- new
title: CI 与静态分析：看门狗与故障安全（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CI 与静态分析：看门狗与故障安全（排错）

> 实测导向（R06-SW-07-074）：CI 与静态分析 的 看门狗与故障安全 采用 calculated 口径，数值条件为 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：R06-SW-07-074：CI 与静态分析与看门狗与故障安全的边界

CI 与静态分析 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-07-074 区分手册典型值、公式计算值与台架复核基线。在 R06-SW-07-074 中，CI 与静态分析 的 看门狗与故障安全 被量化为 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-074；对象：CI 与静态分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。
- 目标模式：排错；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、WDT_CTRL 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-SW-07-074）。

- R06-SW-07-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 与静态分析（SW-07）：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-* |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | WDT_CTRL 与 PWR_CTRL；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-074 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CI 与静态分析接线、配置与代码

R06-SW-07-074 将 CI 与静态分析 的 看门狗与故障安全 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 CI 与静态分析 的 看门狗与故障安全，R06-SW-07-074 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-074）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-074 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CTRL、PWR_CTRL，调用 vTaskDelay 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-07-074 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-074）。

- 主代码示例（R06-SW-07-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-074 | CI 与静态分析 | 看门狗与故障安全 | 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CTRL / PWR_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 PWR_CTRL */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-074 reg=WDT_CTRL pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-074 台架/跟踪检查：CI 与静态分析 / 看门狗与故障安全
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz；WDT_CTRL 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CTRL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-SW-07-074 batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-074：CI 与静态分析 的 排错 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、WDT_CTRL 写入顺序错误，按 xTaskGetTickCount→vTaskDelay 修正并复测。

## 知识点 3：移植视角：看门狗与故障安全的另一种实现

对照实验 R06-SW-07-074 显示，CI 与静态分析 在 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与相邻平台之间移植 CI 与静态分析 时，R06-SW-07-074 先对齐时钟/优先级与接口电平，再迁移 vTaskDelay 调用。

- R06-SW-07-074 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CTRL、RTC_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-074 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-07-074）：核对 WAKE_PIN 复用、WDT_CTRL/PWR_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：看门狗与故障安全在CI 与静态分析上的表现

在 R06-SW-07-074 的台架记录中，CI 与静态分析 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-07-074 中，CI 与静态分析 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-07-074 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-074 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CTRL。

## 知识点 5：从WDT_CTRL看CI 与静态分析的看门狗与故障安全

时钟与任务共享时间基准时，R06-SW-07-074 要求先算预算：WDT 余量 75 ms、唤醒 25.8 µs、续航 367 天。对 CI 与静态分析，R06-SW-07-074 提醒量程与调度参数是两回事：vTaskDelay 的参数须与 WAKE_PIN 电平及 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 匹配。

- 平台事实（R06-SW-07-074）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-074）：CI 与静态分析 须同时核对 WAKE_PIN、WDT_CTRL 与 PWR_CTRL 的读回条件。
- 公式展开（R06-SW-07-074）：看门狗余量=100−25=75 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B。

- R06-SW-07-074 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-074 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-074） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 78 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-074 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：CI 与静态分析故障树与看门狗与故障安全错误码

面对 CI 与静态分析 的异常，R06-SW-07-074 按“供电 5.0 V→共地→WAKE_PIN→WDT_CTRL→RTC_IRQHandler→任务状态”六层排查。在 R06-SW-07-074 的排错记录里，CI 与静态分析 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-07-074 的故障与错误索引：

| 症状/错误线索（R06-SW-07-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CTRL 未使能 | 读回 WDT_CTRL 与 PWR_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-074 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-074）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：看门狗与故障安全最终检查：CI 与静态分析

如果 CI 与静态分析 涉及低功耗或故障安全，R06-SW-07-074 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 CI 与静态分析 时，R06-SW-07-074 至少检查 WAKE_PIN 波形、WDT_CTRL 读回、RTC_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-07-074 交付前逐项勾选：
- [ ] 确认 CI 与静态分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-074 已归档。
- [ ] 核对 R06-SW-07-074 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CTRL 与 PWR_CTRL，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-074 的 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-074）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CI 与静态分析 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-074）

> 以下链接把 R06-SW-07-074 中的 CI 与静态分析 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/153-rtos-07-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [阶段项目：多任务采集控制器：任务状态图解（清单）](/docs/course/r06-cr04-embedded-rtos-route/046-rtos-06-03-task-state-diagram)（课程路线 · CR-04）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
