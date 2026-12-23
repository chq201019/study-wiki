---
category: software
description: 看门狗与任务心跳的实时曲线与数据管道：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- software
- sw-06
- 模拟电源电机电池
- topic/power
- power
- platform/rtos
- new
title: 看门狗与任务心跳：实时曲线与数据管道（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：实时曲线与数据管道（热设计）

> 适用边界：讨论看门狗与任务心跳的实时曲线与数据管道，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：看门狗与任务心跳的实时曲线与数据管道

 将看门狗与任务心跳的实时曲线与数据管道放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于看门狗与任务心跳的结论，认为是先把 FAULT_IN 的物理条件量清楚，再读回 IWDG_KR，不要直接在软件里反复改参数。

记录号中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。将主题电源与保护与热设计模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / 电源与保护）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：FAULT_IN 波形、IWDG_KR 读回与 85.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 24 V 输入转 1.8 V/2 A，开关 150 kHz，纹波 10 mVpp，目标效率 85.9% |
| F3 寄存器/配置 | IWDG_KR 与 DMA_NDTR；接口调用 xSemaphoreGive / xQueueSendFromISR |
| F4 引脚/通道 | FAULT_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 优先级反转；互斥锁死锁 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 85.9%，输入约 4.2 W，损耗 0.6 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与任务心跳在速率、功耗与成本间的权衡

若把看门狗与任务心跳迁移到其他平台，要求复用同一组 5.0 V/5 kHz 用例，比较 FAULT_IN 时序与优先级反转处理差异。从选型看，认为看门狗与任务心跳适合热设计场景的前提是独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；若条件变化，需重新核算 10 mV 与 43°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreGive + FAULT_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、SysTick_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 FAULT_IN 后，要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 xSemaphoreGive 行为与优先级反转处理不变。

## 知识点 3：看门狗与任务心跳的热设计实现与代码

为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪检查时钟、复位与引脚复用，再观察 FAULT_IN 的输出。提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-06 基线。
2. 核对 FAULT_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、DMA_NDTR，调用 xSemaphoreGive 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 FAULT_IN 波形与 xQueueSendFromISR 输出，按记录偏差。
5. 注入优先级反转对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 看门狗与任务心跳 | 24V->1.8V/2A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 1.8, 2);
        if (eff < 80f) log_warn(" eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 优先级反转: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：看门狗与任务心跳 / 实时曲线与数据管道
# 期望：FAULT_IN 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、优先级反转 与 互斥锁死锁，再记录输入 24 V / 负载 2 A
echo "case= batch=SW-06 topic=power pin=FAULT_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次热设计验证中，看门狗与任务心跳出现“优先级反转”。在现场，工程师先测量 24 V 供电与 FAULT_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该案例的根因是初始化顺序与 xSemaphoreGive 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 43°C。

## 知识点 4：看门狗与任务心跳常见失败模式与互斥锁死锁

排查看门狗与任务心跳的实时曲线与数据管道时，首先核对优先级反转与互斥锁死锁的出现条件，而不是直接更换芯片或模块。处理看门狗与任务心跳的实时曲线与数据管道故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | FAULT_IN 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 DMA_NDTR，量供电 24 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 FAULT_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、优先级反转与互斥锁死锁两类异常；每次只改一个变量，并把修复前后 FAULT_IN 波形与 IWDG_KR 读回写入复盘表。

## 知识点 5：看门狗与任务心跳原理：实时曲线与数据管道与DMA_NDTR

功率与模拟共享同一参考地时，要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。给出的看门狗与任务心跳关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象看门狗与任务心跳的实时曲线与数据管道因此必须同时核对 FAULT_IN、IWDG_KR 与 DMA_NDTR 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：实时曲线与数据管道最终检查：看门狗与任务心跳

在的 sign-off 清单里，任何未解释的互斥锁死锁日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查看门狗与任务心跳的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认看门狗与任务心跳型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 FAULT_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 DMA_NDTR，确认 xSemaphoreGive 调用成功且无优先级反转。
- [ ] 用示波器/万用表实测的 5 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成热设计边界测试：24 V 拉偏、2 A 负载、100°C 过温与互斥锁死锁注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向看门狗与任务心跳的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：看门狗与任务心跳的实时曲线与数据管道：期望值、容差与实测位

对看门狗与任务心跳的实时曲线与数据管道做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在中，看门狗与任务心跳的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.9% | Pin≈4.2 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤43°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的看门狗与任务心跳与实时曲线与数据管道放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4–20 mA 电流环：功率环路布局与 EMC（热设计）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-051)（硬件开发 · HW-06）
- [Linux IIO ADC：进阶路线与专题（低功耗）](/docs/course/r04-cr07-linux-iio-route/044-adc-01-19-advanced-roadmap)（课程路线 · CR-07）
- [ATmega328P ADC 与 PWM：外设实例与通道数量（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/016-pwm-01-01-instances-channels)（芯片专栏 · CH-05）

---

**上一篇**：[故障安全状态机：采样触发、定时器与 DMA（面试）](./156-pwm-08-03-timer-dma.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[DMA 缓存一致性处理：PID 离散化与抗积分饱和（实战）](./158-motor-04-07-pid-antiwindup.md)
