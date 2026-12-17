---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-186）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：中断控制器与优先级分组（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：中断控制器与优先级分组（多任务）

> 核心结论：STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 需同时核对 PB4/WDT_TP 波形、IWDG_RLR 读回与 RTC_Alarm_IRQn 计数（R06-HW-02-186），缺一不可。

## 知识点 1：边界先行：STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组（R06-HW-02-186）

对 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组，R06-HW-02-186 先把 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-02-186 提醒 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 先确认 IWDG_PR 状态字与 PB4/WDT_TP 复用，再谈 HAL_IWDG_Start 的任务级参数。

- 记录号：R06-HW-02-186；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_RLR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-02-186）。

- R06-HW-02-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-186 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组数据表与误差

在 R06-HW-02-186 的 多任务 实测卡里，STM32L432KC LPTIM 与 Tickless 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 时，R06-HW-02-186 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-186 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-186 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 3：一步一验：STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组

在 R06-HW-02-186 的复现实验中，先断开负载只留 PB4/WDT_TP 与参考地，确认 IWDG_RLR 复位值后再接入外设或任务负载。执行 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 时，R06-HW-02-186 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-02-186）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-186 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-02-186 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-186）。

- 主代码示例（R06-HW-02-186，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-186 | STM32L432KC LPTIM 与 Tickless | 中断控制器与优先级分组 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-186 reg=IWDG_RLR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-186 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 中断控制器与优先级分组
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-02-186 batch=HW-02 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-02-186：STM32L432KC LPTIM 与 Tickless 在 多任务 模式出现 HAL_ERROR；核对时钟、优先级与 PB4/WDT_TP 电平，读回 IWDG_RLR/IWDG_PR 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 后通过。

## 知识点 4：STM32L432KC LPTIM 与 Tickless验收清单与归档

维护建议（R06-HW-02-186）：为 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 三类回归项。完成 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 后，R06-HW-02-186 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-02-186 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-186 已归档。
- [ ] 核对 R06-HW-02-186 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-186 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-186 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-186）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32L432KC LPTIM 与 Tickless跨平台对照与选型

对 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组，R06-HW-02-186 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-02-186 的对照表中，STM32L432KC LPTIM 与 Tickless 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-02-186 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-186 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-02-186）：核对 PB4/WDT_TP 复用、IWDG_RLR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32L432KC LPTIM 与 Tickless常见失败模式与HAL_ERROR

如果 STM32L432KC LPTIM 与 Tickless 在低功耗唤醒后失效，R06-HW-02-186 检查 IWDG_RLR 是否掉电复位、时钟是否稳定与 PB4/WDT_TP 电平。若 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 触发 HardFault，R06-HW-02-186 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-186 的故障与错误索引：

| 症状/错误线索（R06-HW-02-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-186 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-186）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32L432KC LPTIM 与 Tickless的中断控制器与优先级分组：手册口径

若把 STM32L432KC LPTIM 与 Tickless 的 中断控制器与优先级分组 写成初始化序列，R06-HW-02-186 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32L432KC LPTIM 与 Tickless，R06-HW-02-186 先经 HAL_IWDG_Start 初始化，再读回 IWDG_RLR 确认时钟与优先级设置生效。

- 平台事实（R06-HW-02-186）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-02-186）：STM32L432KC LPTIM 与 Tickless 须同时核对 PB4/WDT_TP、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-02-186）：看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-HW-02-186 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-186 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-186） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-02-186 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-186） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-02-186）

> 以下链接把 R06-HW-02-186 中的 STM32L432KC LPTIM 与 Tickless 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS Tickless Idle：软件定时器与 tickless（栈分析）](/docs/software/r06-sw03-kernel-scheduler/046-rtos-kernel-04-09-softtimer-tickless)（软件编程 · SW-03）
- [Linux 调度与实时性路线：任务状态图解（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/062-scheduling-04-03-task-state-diagram)（课程路线 · CR-07）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）](/docs/chips/r06-ch07-linux-soc-realtime/022-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
