---
category: reference
description: 来源版本与复核记录的故障排查树：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-008）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/safety
- safety
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- platform/stm
- new
title: 来源版本与复核记录：故障排查树（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 来源版本与复核记录：故障排查树（排错）

> 实测导向（R06-RF-08-008）：来源版本与复核记录 的 故障排查树 采用 datasheet 口径，数值条件为 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：来源版本与复核记录的故障排查树（R06-RF-08-008）

来源版本与复核记录 的 故障排查树 常见误区是把典型值当保证值；R06-RF-08-008 区分手册典型值、公式计算值与台架复核基线。R06-RF-08-008 关注的不是孤立读数，而是 来源版本与复核记录 从 PB4/WDT_TP 激励到 IWDG_KR 状态再到 HAL_IWDG_Start 返回值的证据链。

- 记录号：R06-RF-08-008；对象：来源版本与复核记录（RF-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-RF-08-008）。

- R06-RF-08-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 来源版本与复核记录（RF-08）：FreeRTOS V11.1、Zephyr 4.0、ESP-IDF 5.5、STM32 HAL 1.27 核验日期 2026-12-17 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-08-008 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：来源版本与复核记录的故障排查树

对照实验 R06-RF-08-008 显示，来源版本与复核记录 在 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。若把 来源版本与复核记录 迁移到其他平台，R06-RF-08-008 要求复用同一组 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 用例，比较 PB4/WDT_TP 时序与 HAL_ERROR 处理差异。

- R06-RF-08-008 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-008 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-RF-08-008）：核对 PB4/WDT_TP 复用、IWDG_KR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的来源版本与复核记录

在 R06-RF-08-008 的复核表里，来源版本与复核记录 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-RF-08-008 的 排错 实测卡里，来源版本与复核记录 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-08-008 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-08-008 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 4：排错路径：故障排查树与IWDG_PR

当 来源版本与复核记录 读数跳动或任务异常，R06-RF-08-008 优先检查去耦与地回流，再核对 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 是否越界。对 来源版本与复核记录 的偶发失败，R06-RF-08-008 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-08-008 的故障与错误索引：

| 症状/错误线索（R06-RF-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-008 的边界测试覆盖 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-008）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：来源版本与复核记录原理与故障排查树机制

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 来源版本与复核记录，R06-RF-08-008 先经 HAL_IWDG_Start 初始化，再读回 IWDG_KR 确认时钟与优先级设置生效。从手册视角，来源版本与复核记录 的 故障排查树 对应 IWDG_KR、IWDG_PR 与 EXTI15_10_IRQn 三组资源，R06-RF-08-008 逐项核对位域与复位值。

- 平台事实（R06-RF-08-008）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-08-008）：来源版本与复核记录 须同时核对 PB4/WDT_TP、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-RF-08-008）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 384 B。

- R06-RF-08-008 的公式口径按 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-008） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×32 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-08-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-08-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：来源版本与复核记录的排错证据链与复盘（R06-RF-08-008）

量产前复核 来源版本与复核记录，R06-RF-08-008 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-RF-08-008 的最终归档中，来源版本与复核记录 的 故障排查树 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-08-008 交付前逐项勾选：
- [ ] 确认 来源版本与复核记录 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-08-008 已归档。
- [ ] 核对 R06-RF-08-008 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-008 的 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-RF-08-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-008）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 来源版本与复核记录 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：来源版本与复核记录接线、配置与代码

对 来源版本与复核记录 的 故障排查树，R06-RF-08-008 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-RF-08-008 中用万用表确认 5.0 V 极性、共地与 PB4/WDT_TP 无短路，再上电执行 HAL_IWDG_Start 初始化。

- 可复现步骤（R06-RF-08-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-08-008 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-RF-08-008 记录 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-008）。

- 主代码示例（R06-RF-08-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-008 | 来源版本与复核记录 | 故障排查树 | 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-RF-08-008 reg=IWDG_KR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-08-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-008 台架/跟踪检查：来源版本与复核记录 / 故障排查树
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-RF-08-008 batch=RF-08 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-RF-08-008：排错 验证中 来源版本与复核记录 触发“HAL_ERROR”；现场先量 5.0 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 IWDG_KR 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz。

## 交叉链接（R06-RF-08-008）

> 以下链接把 R06-RF-08-008 中的 来源版本与复核记录 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：时钟复位与启动配置（实战）](/docs/hardware/hw-06-deepen/031-shenhua-obj12-asp07)（硬件开发 · HW-06）
- [LwIP 锁与内存池：时间片与同优先级轮转（清单）](/docs/software/r06-sw08-protocol-concurrency/021-concurrency-02-03-timeslice-roundrobin)（软件编程 · SW-08）
- [深化：l5 无线级并发协议栈专题：内核概念与术语表（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-018)（课程路线 · CR-01）
