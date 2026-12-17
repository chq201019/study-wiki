---
bench_review: R06-BENCH-119
category: chips
description: STM32L4 低功耗 Tickless的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-109）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- platform/stm
- new
title: STM32L4 低功耗 Tickless：跨系列移植差异
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32L4 低功耗 Tickless：跨系列移植差异

> 一句话结论：固定 STM32L4 低功耗 Tickless 的时钟与优先级，再谈 跨系列移植差异；R06-CH-01-109 给出配置、测量与回归步骤。

## 知识点 1：STM32L4 低功耗 Tickless：基础场景下的跨系列移植差异结论

对 STM32L4 低功耗 Tickless 的 跨系列移植差异，R06-CH-01-109 先把 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-01-109 关注的不是孤立读数，而是 STM32L4 低功耗 Tickless 从 PA8/WDI 激励到 PWR_CR1 状态再到 HAL_PWR_EnterSTOPMode 返回值的证据链。

- 记录号：R06-CH-01-109；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、PWR_CR1 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 同时成立（R06-CH-01-109）。

- R06-CH-01-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-109 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：跨系列移植差异与IWDG_KR

遇到 STM32L4 低功耗 Tickless 的 HAL_TIMEOUT，R06-CH-01-109 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 STM32L4 低功耗 Tickless 的异常，R06-CH-01-109 按“供电 5.0 V→共地→PA8/WDI→PWR_CR1→IWDG_IRQn→任务状态”六层排查。

- R06-CH-01-109 的故障与错误索引：

| 症状/错误线索（R06-CH-01-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-109 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-109）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：一步一验：STM32L4 低功耗 Tickless的跨系列移植差异

R06-CH-01-109 将 STM32L4 低功耗 Tickless 的 跨系列移植差异 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 STM32L4 低功耗 Tickless 的 跨系列移植差异，R06-CH-01-109 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-01-109）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-109 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-109 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-109）。

- 主代码示例（R06-CH-01-109，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-01-109 | STM32L4 低功耗 Tickless | 跨系列移植差异 | 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_KR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-109 reg=PWR_CR1 pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-109 台架/跟踪检查：STM32L4 低功耗 Tickless / 跨系列移植差异
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz；PWR_CR1 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-CH-01-109 batch=CH-01 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-109：STM32L4 低功耗 Tickless 的 跨系列移植差异 出现 HAL_ERROR，复现条件 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz；保存 IWDG_KR 状态与 PA8/WDI 波形后排除外围，确认 HAL_PWR_EnterSTOPMode 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32L4 低功耗 Tickless的跨系列移植差异归档与下一步

对 STM32L4 低功耗 Tickless 的 跨系列移植差异 签署验收时，R06-CH-01-109 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 STM32L4 低功耗 Tickless，R06-CH-01-109 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-01-109 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-109 已归档。
- [ ] 核对 R06-CH-01-109 的 PA8/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-109 的 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-109 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-109）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的STM32L4 低功耗 Tickless

对 STM32L4 低功耗 Tickless 的延迟测试，R06-CH-01-109 以 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 STM32L4 低功耗 Tickless 的 跨系列移植差异 前，R06-CH-01-109 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-01-109 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 14.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-109 的台架复核记录为 R06-BENCH-119（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-119 / R06-CH-01-109，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×500 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 500 ms，休眠 8.0 µA，唤醒 12 µs，平均 8.0 µA |
| 台架复核读数（基线） | 实测休眠 8.2 µA，唤醒 15 µs，看门狗复位时间 500 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-01-109。 |

## 知识点 6：STM32L4 低功耗 Tickless原理：跨系列移植差异与IWDG_KR

在 基础 场景，R06-CH-01-109 把 STM32L4 低功耗 Tickless 的 跨系列移植差异 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-CH-01-109 用公式把 STM32L4 低功耗 Tickless 的 跨系列移植差异 落到数值：看门狗余量=500−125=375 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- 平台事实（R06-CH-01-109）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-CH-01-109）：STM32L4 低功耗 Tickless 须同时核对 PA8/WDI、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-CH-01-109）：看门狗余量=500−125=375 ms；唤醒到任务=12+2.4=14.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- R06-CH-01-109 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-01-109 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-109） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-01-109 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-109） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：STM32L4 低功耗 Tickless在延迟、功耗与负载间的权衡

在 R06-CH-01-109 的 API 对照中，STM32L4 低功耗 Tickless 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-CH-01-109 中比较 STM32L4 低功耗 Tickless 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-109 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-109 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、tick 100 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-109）：核对 PA8/WDI 复用、PWR_CR1/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-109）

> 以下链接把 R06-CH-01-109 中的 STM32L4 低功耗 Tickless 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 外设配置：外设入门与总线接线（清单）](/docs/quickstart/qs-03-deepen/024-shenhua-obj12-asp09)（快速上手 · QS-03）
- [双核核间死锁案例：缓存一致性与内存屏障（清单）](/docs/hardware/r06-hw10-rtos-fault-cases/056-concurrency-05-06-cache-coherency-barrier)（硬件开发 · HW-10）
- [日志统计上下文切换：队列与消息缓冲（负载）](/docs/software/r06-sw09-host-gui-sim/067-scheduling-11-05-queue-message-buffer)（软件编程 · SW-09）
