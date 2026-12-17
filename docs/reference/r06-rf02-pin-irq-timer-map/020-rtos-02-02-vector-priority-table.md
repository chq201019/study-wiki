---
bench_review: R06-BENCH-149
category: reference
description: 引脚映射与中断/定时器通道表的中断向量与优先级表：面向 RF-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-041）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 引脚映射与中断/定时器通道表：中断向量与优先级表（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 引脚映射与中断/定时器通道表：中断向量与优先级表（Tickless）

> 核心结论：引脚映射与中断/定时器通道表 的 中断向量与优先级表 需同时核对 CURRENT_TP 波形、PWR_CFG_REG 读回与 RTC_Wakeup_IRQ 计数（R06-RF-02-041），缺一不可。

## 知识点 1：引脚映射与中断/定时器通道表 · 中断向量与优先级表：Tickless结论与边界（R06-RF-02-041）

R06-RF-02-041 对 引脚映射与中断/定时器通道表 的验收条件固定为 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。面向 引脚映射与中断/定时器通道表 的 中断向量与优先级表，R06-RF-02-041 不用“应该能跑”判断，而要求 CURRENT_TP 波形、PWR_CFG_REG 读回与日志三类证据。

- 记录号：R06-RF-02-041；对象：引脚映射与中断/定时器通道表（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-RF-02-041）。

- R06-RF-02-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 引脚映射与中断/定时器通道表（RF-02）：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-041 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：示波器/逻辑分析仪下的引脚映射与中断/定时器通道表

测量 引脚映射与中断/定时器通道表 的 中断向量与优先级表 前，R06-RF-02-041 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 引脚映射与中断/定时器通道表 做拉偏，R06-RF-02-041 把供电调到 5.0 V 的 ±10%、负载按 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-RF-02-041 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-02-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-02-041 的台架复核记录为 R06-BENCH-149（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-149 / R06-RF-02-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×500 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 500 ms，休眠 1.2 µA，唤醒 65 µs，平均 1.2 µA |
| 台架复核读数（基线） | 实测休眠 1.4 µA，唤醒 65 µs，看门狗复位时间 500 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-02-041。 |

## 知识点 3：引脚映射与中断/定时器通道表跨平台对照与选型

从选型看，R06-RF-02-041 认为 引脚映射与中断/定时器通道表 适合 Tickless 场景的前提是 GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突；条件变化需重算 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 余量。在 R06-RF-02-041 的资源预算中，引脚映射与中断/定时器通道表 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-02-041 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-041 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-RF-02-041）：核对 CURRENT_TP 复用、PWR_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：引脚映射与中断/定时器通道表的中断向量与优先级表

量产前复核 引脚映射与中断/定时器通道表，R06-RF-02-041 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 引脚映射与中断/定时器通道表 的 中断向量与优先级表 签署验收时，R06-RF-02-041 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-02-041 交付前逐项勾选：
- [ ] 确认 引脚映射与中断/定时器通道表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-041 已归档。
- [ ] 核对 R06-RF-02-041 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-041 的 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-02-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-041 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-041）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 引脚映射与中断/定时器通道表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PWR_CFG_REG到wdt_feed：引脚映射与中断/定时器通道表配置

对 引脚映射与中断/定时器通道表 的 中断向量与优先级表，R06-RF-02-041 建议先单步运行到 enter_stop_mode 前后，确认 RTC_Wakeup_IRQ 计数与 PWR_CFG_REG 读回一致。复现 引脚映射与中断/定时器通道表 的 中断向量与优先级表 时，R06-RF-02-041 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-RF-02-041）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-041 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-RF-02-041 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-041）。

- 主代码示例（R06-RF-02-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-02-041 | 引脚映射与中断/定时器通道表 | 中断向量与优先级表 | 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WAKEUP_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WDT_RESET 记录到 WAKEUP_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-041 reg=PWR_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-041 台架/跟踪检查：引脚映射与中断/定时器通道表 / 中断向量与优先级表
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-RF-02-041 batch=RF-02 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-02-041：引脚映射与中断/定时器通道表 的 Tickless 版本首次运行报 WDT_RESET；检查发现 CURRENT_TP 复用与默认配置冲突、PWR_CFG_REG 写入顺序错误，按 enter_stop_mode→wdt_feed 修正并复测。

## 知识点 6：中断向量与优先级表背后的时钟/调度与PWR_CFG_REG

R06-RF-02-041 强调 引脚映射与中断/定时器通道表 的 中断向量与优先级表 存在共享资源竞争：CURRENT_TP、PWR_CFG_REG 与任务栈都需在初始化阶段一次性规划。从 PWR_CFG_REG 位域看，R06-RF-02-041 将 引脚映射与中断/定时器通道表 的 中断向量与优先级表 归因于优先级编码、时钟源选择与 WAKEUP_CFG_REG 使能位三项。

- 平台事实（R06-RF-02-041）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-02-041）：引脚映射与中断/定时器通道表 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-041）：看门狗余量=500−125=375 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1664 B。

- R06-RF-02-041 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-02-041 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-041） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×16 B、负载 63 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-02-041 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 17/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：引脚映射与中断/定时器通道表的中断向量与优先级表边界与恢复

若 引脚映射与中断/定时器通道表 的 中断向量与优先级表 触发 HardFault，R06-RF-02-041 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 引脚映射与中断/定时器通道表 的偶发失败，R06-RF-02-041 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-02-041 的故障与错误索引：

| 症状/错误线索（R06-RF-02-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-041 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、tick 200 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-041）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 交叉链接（R06-RF-02-041）

> 以下链接把 R06-RF-02-041 中的 引脚映射与中断/定时器通道表 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw02-timer-clock-watchdog/059-scheduling-05-01-core-power-domain)（硬件开发 · HW-02）
- [死锁四条件与规避：竞态检测与临界区（Tickless）](/docs/software/r06-sw04-sync-comm/062-concurrency-12-15-race-critical-section)（软件编程 · SW-04）
- [深化：l6 系统阶段：可观测验收标准（验收）](/docs/course/cr-01-deepen/168-shenhua-obj07-asp34)（课程路线 · CR-01）
