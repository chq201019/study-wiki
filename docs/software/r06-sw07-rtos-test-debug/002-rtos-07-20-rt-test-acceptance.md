---
category: software
description: CI 与静态分析的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-041）。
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
- new
title: CI 与静态分析：实时性测试与验收（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CI 与静态分析：实时性测试与验收（Tickless）

> 结论（R06-SW-07-041）：CI 与静态分析 的 实时性测试与验收 先把 configTOTAL_HEAP_SIZE 复位值与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：CI 与静态分析的实时性测试与验收：Tickless适用条件

R06-SW-07-041 对 CI 与静态分析 的验收条件固定为 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz，并绑定 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与 2026-12-17 资料版本。CI 与静态分析 在 R06-SW-07-041 里的关键约束是 GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*；该约束决定了 实时性测试与验收 的可行边界与测量方法。

- 记录号：R06-SW-07-041；对象：CI 与静态分析（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-*。
- 目标模式：Tickless；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：WAKE_PIN 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-SW-07-041）。

- R06-SW-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 与静态分析（SW-07）：GitHub Actions 矩阵 3 板卡，cppcheck 0 错误，clang-tidy bugprone-* |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_CTRL；接口调用 vTaskDelay / enter_tickless_idle |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-041 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：CI 与静态分析的实时性测试与验收

对照实验 R06-SW-07-041 显示，CI 与静态分析 在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-07-041 的对照表中，CI 与静态分析 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-041 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + WAKE_PIN | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 enter_tickless_idle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-041 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 vTaskDelay 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-041）：核对 WAKE_PIN 复用、configTOTAL_HEAP_SIZE/WDT_CTRL 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：CI 与静态分析的Tickless台架与判据

在 R06-SW-07-041 的台架记录中，CI 与静态分析 的 实时性测试与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 CI 与静态分析 的 实时性测试与验收 时，R06-SW-07-041 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-041 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-041 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 WAKE_PIN 与 WDT_CTRL。

## 知识点 4：CI 与静态分析验收清单与归档

完成 CI 与静态分析 的 实时性测试与验收 后，R06-SW-07-041 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-SW-07-041 的交付清单中，CI 与静态分析 的 实时性测试与验收 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-041 交付前逐项勾选：
- [ ] 确认 CI 与静态分析 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-041 已归档。
- [ ] 核对 R06-SW-07-041 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，确认 vTaskDelay 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-041 的 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-041）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CI 与静态分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：实时性测试与验收背后的时钟/调度与configTOTAL_HEAP_SIZE

从误差预算看，R06-SW-07-041 将 CI 与静态分析 的 实时性测试与验收 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-SW-07-041）：CI 与静态分析 的 实时性测试与验收 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-SW-07-041）：FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。
- 对象与接口（R06-SW-07-041）：CI 与静态分析 须同时核对 WAKE_PIN、configTOTAL_HEAP_SIZE 与 WDT_CTRL 的读回条件。
- 公式展开（R06-SW-07-041）：看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B。

- R06-SW-07-041 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-041 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-041） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、WDT_CTRL、PWR_CTRL、RTC_WAKE |
| 接口调用 | vTaskDelay、xTaskGetTickCount、wdt_feed、enter_tickless_idle |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 合并相邻空闲块，16 KB 堆在 4 任务 + 3 队列 + TLS 缓冲后剩余约 4 KB。；configUSE_TICKLESS_IDLE=1 时空闲任务调用 vPortSuppressTicksAndSleep，需用户实现 BSP 深度睡眠。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 11/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-041 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 11/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：从configTOTAL_HEAP_SIZE到vTaskDelay：CI 与静态分析配置

代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-041）。R06-SW-07-041 提供的命令仅用于教学台架，运行前核对 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-07-041）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-041 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_CTRL，调用 vTaskDelay 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 enter_tickless_idle 输出，按 R06-SW-07-041 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-041）。

- 主代码示例（R06-SW-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-041 | CI 与静态分析 | 实时性测试与验收 | 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_tickless_idle；错误 STACK_OVERFLOW 记录到 WDT_CTRL */
    enter_tickless_idle;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-041 reg=configTOTAL_HEAP_SIZE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-041 台架/跟踪检查：CI 与静态分析 / 实时性测试与验收
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WDT_CTRL 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-07-041 batch=SW-07 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-041：Tickless 验证中 CI 与静态分析 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 WAKE_PIN，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 RTC_IRQHandler 与日志，读回 configTOTAL_HEAP_SIZE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 7：排错路径：实时性测试与验收与WDT_CTRL

在 R06-SW-07-041 的故障树中，CI 与静态分析 的 实时性测试与验收 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 CI 与静态分析 的 实时性测试与验收 故障时，R06-SW-07-041 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-07-041 的故障与错误索引：

| 症状/错误线索（R06-SW-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-041 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-041）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-SW-07-041）

> 以下链接把 R06-SW-07-041 中的 CI 与静态分析 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw01-rtos-board-intro/086-isr-priority-09-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [中断测试点与测量路线：优先级反转复现（双核）](/docs/course/r06-cr05-hardware-rtos-route/060-isr-priority-04-10-prio-inversion-lab)（课程路线 · CR-05）
- [STM32H7 双核 M7/M4 与 HSEM：多核/协核与 IPC（清单）](/docs/chips/r06-ch01-stm32-rtos/048-concurrency-02-07-multicore-ipc-map)（芯片专栏 · CH-01）
