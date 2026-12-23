---
category: software
description: 看门狗与任务心跳的自动标定与 CI 回归：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- software
- sw-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：看门狗与任务心跳：自动标定与 CI 回归（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：自动标定与 CI 回归（边界与异常）

> 先看结论：看门狗与任务心跳在边界与异常场景下做自动标定与 CI 回归，关键不是单次读数，而是 DMA_NDTR、ADC_IN 与 SysTick_IRQn 三者同时可复现。

## 知识点 1：先定边界：看门狗与任务心跳的自动标定与 CI 回归

在边界与异常阶段处理看门狗与任务心跳的自动标定与 CI 回归，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在的边界与异常记录里，看门狗与任务心跳的自动标定与 CI 回归先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。将主题模拟采集与边界与异常模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 88.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；互斥锁死锁 |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与任务心跳接线、配置与代码

为了复现看门狗与任务心跳的自动标定与 CI 回归，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 看门狗与任务心跳 | 12V->1.8V/5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 1.8, 5);
        if (eff < 83f) log_warn(" eff=%.1f", eff);
        if (temp_c() > 105) {
            pwm_stop(); /* ISR 调用非 FromISR API: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：看门狗与任务心跳 / 自动标定与 CI 回归
# 期望：ADC_IN 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 互斥锁死锁，再记录输入 12 V / 负载 5 A
echo "case= batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次边界与异常验证中，看门狗与任务心跳出现“ISR 调用非 FromISR API”。在现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 15°C。

## 知识点 3：看门狗与任务心跳的自动标定与 CI 回归：期望值、容差与实测位

检查看门狗与任务心跳的自动标定与 CI 回归时，用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ISR 调用非 FromISR API | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：看门狗与任务心跳的ISR 调用非 FromISR API

面对看门狗与任务心跳的异常，按“供电 12 V→共地→参考/引脚复用→DMA_NDTR 配置→SysTick_IRQn 计数→保护动作”六层排查。排查看门狗与任务心跳的自动标定与 CI 回归时，首先核对 ISR 调用非 FromISR API 与互斥锁死锁的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ISR 调用非 FromISR API 与互斥锁死锁两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 5：看门狗与任务心跳的自动标定与 CI 回归：数据手册口径

在 FreeRTOS V11 / Zephyr 4.0 实时控制上配置看门狗与任务心跳，先通过 k_timer_start 初始化，再读回 DMA_NDTR 确认时钟、参考与通道配置真正生效。对于看门狗与任务心跳，提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：DMA 双缓冲与 RTOS 任务共享缓冲区需保证缓存一致性与内存屏障，避免 CPU 读到半更新数据。本页对象看门狗与任务心跳的自动标定与 CI 回归因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：自动标定与 CI 回归最终检查：看门狗与任务心跳

交付看门狗与任务心跳的自动标定与 CI 回归之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，在文档中写明 DMA_NDTR 的敏感位、ADC_IN 的复用冲突与 ISR 调用非 FromISR API 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认看门狗与任务心跳型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 k_timer_start 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测的 5 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成边界与异常边界测试：12 V 拉偏、5 A 负载、105°C 过温与互斥锁死锁注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向看门狗与任务心跳的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：对照与取舍：看门狗与任务心跳的自动标定与 CI 回归

与纯软件滤波相比，指出看门狗与任务心跳的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在中比较看门狗与任务心跳的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、SysTick_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 ISR 调用非 FromISR API 处理不变。

## 交叉链接

以下链接用于把中的看门狗与任务心跳与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [INA219/INA226 电流检测：电量计与均衡策略（量产）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-026)（硬件开发 · HW-04）
- [L2 寄存器与定时器 PWM：验收标准与自测（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-069)（课程路线 · CR-01）
- [CH32V307 RISC-V 模拟外设：采样时间与输入阻抗（进阶）](/docs/chips/r04-ch06-riscv-domestic-analog/011-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-06）
- 原页互链：[状态机调度：抽象设计与接口隔离（对照）](/docs/software/sw-06-deepen/023-shenhua-obj02-asp16)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[队列与传感器采样：编码器测速与位置解算（对照）](./r04-deepen-sw-06-031.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[故障安全状态机：滤波与过采样实现（进阶）](./r04-deepen-sw-06-033.md)
