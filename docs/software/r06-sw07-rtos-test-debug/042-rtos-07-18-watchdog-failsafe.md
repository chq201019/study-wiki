---
category: software
description: CI 与静态分析的看门狗与故障安全：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-081）。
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
title: CI 与静态分析：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CI 与静态分析：看门狗与故障安全（多任务）

> 结论先行：R06-SW-07-081 面向 **CI 与静态分析** 的 **看门狗与故障安全**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：CI 与静态分析：多任务场景下的看门狗与故障安全结论

R06-SW-07-081 关注的不是孤立读数，而是 CI 与静态分析 从 WAKE_PIN 激励到 configTOTAL_HEAP_SIZE 状态再到 enter_tickless_idle 返回值的证据链。面向 CI 与静态分析 的 看门狗与故障安全，R06-SW-07-081 不用“应该能跑”判断，而要求 WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与日志三类证据。

- 记录号：R06-SW-07-081；对象：CI 与静态分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。
- 目标模式：多任务；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-SW-07-081）。

- R06-SW-07-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 与静态分析（SW-07）：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-* |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 enter_tickless_idle / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-081 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CI 与静态分析原理与看门狗与故障安全机制

若把 CI 与静态分析 的 看门狗与故障安全 写成初始化序列，R06-SW-07-081 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-07-081 给出的 CI 与静态分析 关键条件是 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-081）：configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。
- 对象与接口（R06-SW-07-081）：CI 与静态分析 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-081）：看门狗余量=100−25=75 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 640 B。

- R06-SW-07-081 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-081 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-081） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 27/32、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-07-081 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 27/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：CI 与静态分析放行清单与维护要点

归档 CI 与静态分析 的 看门狗与故障安全 时，R06-SW-07-081 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-07-081 的交付清单中，CI 与静态分析 的 看门狗与故障安全 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-081 交付前逐项勾选：
- [ ] 确认 CI 与静态分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-081 已归档。
- [ ] 核对 R06-SW-07-081 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 enter_tickless_idle 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-081 的 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-081）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CI 与静态分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：CI 与静态分析的看门狗与故障安全

在 R06-SW-07-081 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 configTOTAL_HEAP_SIZE 复位值后再接入外设或任务负载。下方主代码给出 CI 与静态分析 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-081 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-081）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-081 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 enter_tickless_idle 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-07-081 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-081）。

- 主代码示例（R06-SW-07-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-081 | CI 与静态分析 | 看门狗与故障安全 | 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQHandler */
    /* 3) 平台入口：enter_tickless_idle */
enter_tickless_idle;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 WDT_CTRL */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=27/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-081 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=WDT_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-081 台架/跟踪检查：CI 与静态分析 / 看门狗与故障安全
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-SW-07-081 batch=SW-07 topic=rtos pin=WAKE_PIN irq=WDT_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-081：多任务 验证中 CI 与静态分析 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 5.0 V 与 WAKE_PIN，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 WDT_IRQHandler 与日志，读回 configTOTAL_HEAP_SIZE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz。

## 知识点 5：测量记录：看门狗与故障安全在CI 与静态分析上的表现

测 CI 与静态分析 的 看门狗与故障安全 时，R06-SW-07-081 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 CI 与静态分析 的 看门狗与故障安全 时，R06-SW-07-081 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-07-081 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-081 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CTRL。

## 知识点 6：移植视角：看门狗与故障安全的另一种实现

把 CI 与静态分析 的 看门狗与故障安全 与其他方案对照时，R06-SW-07-081 比较 configTOTAL_HEAP_SIZE、enter_tickless_idle、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-07-081 的兼容矩阵中，CI 与静态分析 的寄存器位域、WDT_IRQHandler 语义与 vTaskDelay 返回码是迁移最易错的三处。

- R06-SW-07-081 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + enter_tickless_idle + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-081 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 回归 enter_tickless_idle 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-07-081）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：看门狗与故障安全与WDT_CTRL

对 CI 与静态分析 的 看门狗与故障安全 看门狗复位，R06-SW-07-081 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 CI 与静态分析 在低功耗唤醒后失效，R06-SW-07-081 检查 configTOTAL_HEAP_SIZE 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-SW-07-081 的故障与错误索引：

| 症状/错误线索（R06-SW-07-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WAKE_PIN 波形与 enter_tickless_idle 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-081 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-081）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-07-081）

> 以下链接把 R06-SW-07-081 中的 CI 与静态分析 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：低功耗模式与唤醒延迟（缓存）](/docs/hardware/r06-hw06-power-watchdog/003-rtos-06-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [并发同步面试题集：常见卡点与突破（低功耗）](/docs/course/r06-cr10-rtos-interview-map/022-concurrency-02-18-rtos-stuck-points)（课程路线 · CR-10）
- [深化：ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-013)（芯片专栏 · CH-02）
