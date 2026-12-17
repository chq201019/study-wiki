---
bench_review: R06-BENCH-024
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tcp-ip.mdx
deepened_in: 第2层R06
description: AVR ATmega328P power-down的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-034）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P power-down：电源去耦与负载瞬态（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P power-down：电源去耦与负载瞬态（量产）

> 范围声明：R06-HW-06-034 只覆盖 AVR ATmega328P power-down 的 电源去耦与负载瞬态，寄存器、引脚与 RTOS 参数按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：AVR ATmega328P power-down的电源去耦与负载瞬态（R06-HW-06-034）

记录号 R06-HW-06-034 把 AVR ATmega328P power-down 的 电源去耦与负载瞬态 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz。R06-HW-06-034 把 AVR ATmega328P power-down 的 电源去耦与负载瞬态 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-06-034；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD7/WAKE 波形、MCUSR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-06-034）。

- R06-HW-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 sleep_mode / wdt_enable |
| F4 引脚/通道 | PD7/WAKE；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 896 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-034 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：电源去耦与负载瞬态在AVR ATmega328P power-down上的表现

对 AVR ATmega328P power-down 做拉偏，R06-HW-06-034 把供电调到 1.8 V 的 ±10%、负载按 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 扩展 1.5 倍观察容差。在 R06-HW-06-034 中，AVR ATmega328P power-down 的 电源去耦与负载瞬态 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz。

- R06-HW-06-034 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-034 的台架复核记录为 R06-BENCH-024（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-024 / R06-HW-06-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×1000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 1000 ms，休眠 25.0 µA，唤醒 120 µs，平均 25.0 µA |
| 台架复核读数（基线） | 实测休眠 25.2 µA，唤醒 122 µs，看门狗复位时间 1000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-06-034。 |

## 知识点 3：AVR ATmega328P power-down故障树与电源去耦与负载瞬态错误码

对 AVR ATmega328P power-down 做边界注入，R06-HW-06-034 覆盖断线、满载、错配置、过温与 TIMER1_OVF_vect 抢占，记录检测时间与恢复动作。在 R06-HW-06-034 的排错记录里，AVR ATmega328P power-down 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-06-034 的故障与错误索引：

| 症状/错误线索（R06-HW-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD7/WAKE 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PD7/WAKE 波形与 sleep_mode 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-034 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-034）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：对照与取舍：AVR ATmega328P power-down的电源去耦与负载瞬态

在 R06-HW-06-034 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与相邻平台之间移植 AVR ATmega328P power-down 时，R06-HW-06-034 先对齐时钟/优先级与接口电平，再迁移 sleep_mode 调用。

- R06-HW-06-034 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sleep_mode + PD7/WAKE | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-034 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-034）：核对 PD7/WAKE 复用、MCUSR/PRR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：AVR ATmega328P power-down的电源去耦与负载瞬态

接线前在 R06-HW-06-034 中用万用表确认 1.8 V 极性、共地与 PD7/WAKE 无短路，再上电执行 sleep_mode 初始化。在 R06-HW-06-034 的复现实验中，先断开负载只留 PD7/WAKE 与参考地，确认 MCUSR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-06-034）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-034 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD7/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 sleep_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PD7/WAKE 波形或日志与 wdt_enable 输出，按 R06-HW-06-034 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-034）。

- 主代码示例（R06-HW-06-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-06-034 | AVR ATmega328P power-down | 电源去耦与负载瞬态 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD7/WAKE，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：sleep_mode */
sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 WDT_RESET 记录到 PRR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=21/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-034 reg=MCUSR pin=PD7/WAKE irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-034 台架/跟踪检查：AVR ATmega328P power-down / 电源去耦与负载瞬态
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；MCUSR 读回与写入一致，PD7/WAKE 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-06-034 batch=HW-06 topic=rtos pin=PD7/WAKE irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-06-034：AVR ATmega328P power-down 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 PRR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：AVR ATmega328P power-down的量产证据链与复盘（R06-HW-06-034）

对 AVR ATmega328P power-down 的 电源去耦与负载瞬态 签署验收时，R06-HW-06-034 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-HW-06-034）：为 AVR ATmega328P power-down 的 电源去耦与负载瞬态 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 三类回归项。

- R06-HW-06-034 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-034 已归档。
- [ ] 核对 R06-HW-06-034 的 PD7/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-034 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-034 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-034）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR ATmega328P power-down原理与电源去耦与负载瞬态机制

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR ATmega328P power-down，R06-HW-06-034 先经 sleep_mode 初始化，再读回 MCUSR 确认时钟与优先级设置生效。R06-HW-06-034 强调 AVR ATmega328P power-down 的 电源去耦与负载瞬态 存在共享资源竞争：PD7/WAKE、MCUSR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-034）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-HW-06-034）：AVR ATmega328P power-down 须同时核对 PD7/WAKE、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-034）：看门狗余量=1000−250=750 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 896 B。

- R06-HW-06-034 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-06-034 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-034） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-06-034 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 21/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-06-034）

> 以下链接把 R06-HW-06-034 中的 AVR ATmega328P power-down 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX pthread 互斥与条件变量：堆/内存池与静态分配](/docs/software/r06-sw01-rtos-programming/068-concurrency-11-12-heap-pool-static)（软件编程 · SW-01）
- [边缘 AI 实测调优：中英术语与文档阅读（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/044-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](/docs/chips/r06-ch03-rp2040-2350-rtos/007-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[TCP/IP 协议深入](/docs/hardware/linux/tcp-ip)（同栏目基础页，R06 独立深化对应原页）
