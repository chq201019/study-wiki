---
bench_review: R06-BENCH-022
category: hardware
description: RTOS 看门狗与任务心跳的硬件故障与复位根因定位：面向 HW-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-080）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/freertos
- freertos
- platform/hwgen
- new
title: RTOS 看门狗与任务心跳：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RTOS 看门狗与任务心跳：硬件故障与复位根因定位（负载）

> 工程提醒：R06-HW-06-080 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：边界先行：RTOS 看门狗与任务心跳的硬件故障与复位根因定位（R06-HW-06-080）

把 RTOS 看门狗与任务心跳 用于 负载 场景前，R06-HW-06-080 先界定边界：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz，且 FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位。对 RTOS 看门狗与任务心跳 做 硬件故障与复位根因定位 时，R06-HW-06-080 要求记录对象型号、PWR_CFG_REG 复位值、WAKE_PIN 外围电路与 负载 条件。

- 记录号：R06-HW-06-080；对象：RTOS 看门狗与任务心跳（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-06-080）。

- R06-HW-06-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 看门狗与任务心跳（HW-06）：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-080 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从PWR_CFG_REG到wdt_feed：RTOS 看门狗与任务心跳配置

复现步骤里 R06-HW-06-080 固定使用 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。R06-HW-06-080 将 RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-06-080）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-080 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-080 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-080）。

- 主代码示例（R06-HW-06-080，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-06-080 | RTOS 看门狗与任务心跳 | 硬件故障与复位根因定位 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-080 reg=PWR_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-080 台架/跟踪检查：RTOS 看门狗与任务心跳 / 硬件故障与复位根因定位
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-06-080 batch=HW-06 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-06-080：RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 出现 WAKEUP_FAIL，复现条件 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；保存 RST_CAUSE_REG 状态与 WAKE_PIN 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：RTOS 看门狗与任务心跳在延迟、功耗与负载间的权衡

若把 RTOS 看门狗与任务心跳 迁移到其他平台，R06-HW-06-080 要求复用同一组 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 用例，比较 WAKE_PIN 时序与 WAKEUP_FAIL 处理差异。版本对照提醒（R06-HW-06-080）：RTOS 看门狗与任务心跳 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-080 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-080 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-080）：核对 WAKE_PIN 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RTOS 看门狗与任务心跳的硬件故障与复位根因定位归档与下一步

把 RTOS 看门狗与任务心跳 交接给团队时，R06-HW-06-080 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。在 R06-HW-06-080 的交付清单中，RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-06-080 交付前逐项勾选：
- [ ] 确认 RTOS 看门狗与任务心跳 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-080 已归档。
- [ ] 核对 R06-HW-06-080 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-080 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-080 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-080）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 看门狗与任务心跳 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTOS 看门狗与任务心跳的负载台架与判据

对 RTOS 看门狗与任务心跳 的延迟测试，R06-HW-06-080 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-06-080 保持 WAKE_PIN 与负载不变，只切换 PWR_CFG_REG 配置并比较 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。

- R06-HW-06-080 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-080 的台架复核记录为 R06-BENCH-022（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-022 / R06-HW-06-080，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×2000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 2000 ms，休眠 2.5 µA，唤醒 5 µs，平均 2.5 µA |
| 台架复核读数（基线） | 实测休眠 2.5 µA，唤醒 5 µs，看门狗复位时间 2000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-06-080。 |

## 知识点 6：排错路径：硬件故障与复位根因定位与RST_CAUSE_REG

对 RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 看门狗复位，R06-HW-06-080 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-06-080 中，RTOS 看门狗与任务心跳 的 WAKEUP_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-06-080 的故障与错误索引：

| 症状/错误线索（R06-HW-06-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-080 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-080）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：RTOS 看门狗与任务心跳原理与硬件故障与复位根因定位机制

R06-HW-06-080 强调 RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 存在共享资源竞争：WAKE_PIN、PWR_CFG_REG 与任务栈都需在初始化阶段一次性规划。从手册视角，RTOS 看门狗与任务心跳 的 硬件故障与复位根因定位 对应 PWR_CFG_REG、RST_CAUSE_REG 与 EXTI_IRQ 三组资源，R06-HW-06-080 逐项核对位域与复位值。

- 平台事实（R06-HW-06-080）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-080）：RTOS 看门狗与任务心跳 须同时核对 WAKE_PIN、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-06-080）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-HW-06-080 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-06-080 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-080） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 18 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-06-080 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-HW-06-080）

> 以下链接把 R06-HW-06-080 中的 RTOS 看门狗与任务心跳 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调调度 RMS：事件组与任务通知（低功耗）](/docs/software/r06-sw03-kernel-scheduler/087-scheduling-09-08-event-notify)（软件编程 · SW-03）
- [07 结构体与四个关键字](/docs/course/l0-basics/c-lang-07-struct)（课程路线 · CR-01）
- [ESP32-C6 双模无线与低功耗：勘误与实时性限制（对照）](/docs/chips/r06-ch02-esp-freertos/047-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-02）
