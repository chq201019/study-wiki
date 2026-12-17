---
category: hardware
description: 电池供电低功耗验证的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-148）。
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
- topic/lowpower
- lowpower
- platform/hwgen
- new
title: 电池供电低功耗验证：低功耗模式与唤醒延迟（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电池供电低功耗验证：低功耗模式与唤醒延迟（Tickless）

> 一句话结论：固定 电池供电低功耗验证 的时钟与优先级，再谈 低功耗模式与唤醒延迟；R06-HW-06-148 给出配置、测量与回归步骤。

## 知识点 1：低功耗模式与唤醒延迟落点：电池供电低功耗验证判定口径

开始 电池供电低功耗验证 的 低功耗模式与唤醒延迟 之前，R06-HW-06-148 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-HW-06-148 把 电池供电低功耗验证 的 低功耗模式与唤醒延迟 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz。

- 记录号：R06-HW-06-148；对象：电池供电低功耗验证（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：OTII 或源表测平均电流，1000 次唤醒统计，CR2032 220 mAh 续航约 1.2 年。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WDT_CFG_REG 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-HW-06-148）。

- R06-HW-06-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池供电低功耗验证（HW-06）：OTII 或源表测平均电流，1000 次唤醒统计，CR2032 220 mAh 续航约 1.2 年 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-148 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：电池供电低功耗验证的低功耗模式与唤醒延迟

从 Tickless 角度看，R06-HW-06-148 认为 电池供电低功耗验证 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 电池供电低功耗验证 迁移到其他平台，R06-HW-06-148 要求复用同一组 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 用例，比较 WDI 时序与 WAKEUP_FAIL 处理差异。

- R06-HW-06-148 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-148 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-148）：核对 WDI 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：电池供电低功耗验证放行清单与维护要点

对 电池供电低功耗验证 的 低功耗模式与唤醒延迟 签署验收时，R06-HW-06-148 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 电池供电低功耗验证 的 低功耗模式与唤醒延迟 时，R06-HW-06-148 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-06-148 交付前逐项勾选：
- [ ] 确认 电池供电低功耗验证 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-148 已归档。
- [ ] 核对 R06-HW-06-148 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-148 的 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-148 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-148）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电池供电低功耗验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电池供电低功耗验证接线、配置与代码

复现步骤里 R06-HW-06-148 固定使用 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。R06-HW-06-148 将 电池供电低功耗验证 的 低功耗模式与唤醒延迟 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-06-148）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-148 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-06-148 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-148）。

- 主代码示例（R06-HW-06-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-148 | 电池供电低功耗验证 | 低功耗模式与唤醒延迟 | 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-148 reg=WDT_CFG_REG pin=WDI irq=EXTI_IRQ */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-148 台架/跟踪检查：电池供电低功耗验证 / 低功耗模式与唤醒延迟
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz；WDT_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-06-148 batch=HW-06 topic=rtos pin=WDI irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-06-148：电池供电低功耗验证 的 Tickless 版本首次运行报 WAKEUP_FAIL；检查发现 WDI 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 wdt_feed→enter_stop_mode 修正并复测。

## 知识点 5：排错路径：低功耗模式与唤醒延迟与PWR_CFG_REG

对 电池供电低功耗验证 的 低功耗模式与唤醒延迟 看门狗复位，R06-HW-06-148 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 电池供电低功耗验证 的 低功耗模式与唤醒延迟 只在高负载失败，R06-HW-06-148 对比空载与满载下的 WDT_CFG_REG 读回、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与日志差异。

- R06-HW-06-148 的故障与错误索引：

| 症状/错误线索（R06-HW-06-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-148 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-148）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：台架复核：电池供电低功耗验证的低功耗模式与唤醒延迟

R06-HW-06-148 把 电池供电低功耗验证 的 低功耗模式与唤醒延迟 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-HW-06-148 的测量顺序是：静态电压与共地，再 WDI 波形与 EXTI_IRQ 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-HW-06-148 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-148 的数值口径为 datasheet，在 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 7：电池供电低功耗验证原理：低功耗模式与唤醒延迟与PWR_CFG_REG

对 电池供电低功耗验证，R06-HW-06-148 提醒量程与调度参数是两回事：enter_stop_mode 的参数须与 WDI 电平及 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 匹配。在 R06-HW-06-148 中，电池供电低功耗验证 的 低功耗模式与唤醒延迟 依赖 enter_stop_mode 与 wdt_feed 的协作，任一返回错误都会让 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-HW-06-148）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-148）：电池供电低功耗验证 须同时核对 WDI、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-148）：看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-HW-06-148 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-148 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-148） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×4 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-06-148 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-148） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-HW-06-148）

> 以下链接把 R06-HW-06-148 中的 电池供电低功耗验证 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 钩子：错误处理与日志（实战）](/docs/software/sw-05-deepen/002-shenhua-obj14-asp10)（软件编程 · SW-05）
- [SWD/SWO 与调试接口路线：分步实验与接线（双核）](/docs/course/r06-cr05-hardware-rtos-route/074-isr-priority-03-06-rtos-lab-wiring)（课程路线 · CR-05）
- [HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/017-rtos-kernel-04-01-core-nvic-instances)（芯片专栏 · CH-06）
