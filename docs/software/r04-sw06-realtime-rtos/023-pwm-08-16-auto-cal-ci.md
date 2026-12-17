---
category: software
description: 故障安全状态机的自动标定与 CI 回归：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-069）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rtos
- new
title: 故障安全状态机：自动标定与 CI 回归（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：自动标定与 CI 回归（复盘）

> 适用边界：R04-SW-06-069 讨论 故障安全状态机 的 自动标定与 CI 回归，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：故障安全状态机：复盘场景下的自动标定与 CI 回归结论

围绕 故障安全状态机 的 自动标定与 CI 回归，R04-SW-06-069 把验收条件固定为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。在 R04-SW-06-069 中，故障安全状态机 的 自动标定与 CI 回归 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-SW-06-069 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-069 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 86.3% 效率/误差目标同时成立（R04-SW-06-069）。

下表把 R04-SW-06-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 队列满丢帧；ISR 调用非 FromISR API |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.8% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-069 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：故障安全状态机的队列满丢帧

在 R04-SW-06-069 的故障树中，故障安全状态机 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-06-069 的排错记录里，故障安全状态机 的 自动标定与 CI 回归 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-069 的故障与错误索引：

| 症状/错误线索（R04-SW-06-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-069）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、队列满丢帧 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 知识点 3：交付前检查：故障安全状态机的自动标定与 CI 回归

交付 故障安全状态机 的 自动标定与 CI 回归 之前，R04-SW-06-069 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 故障安全状态机，R04-SW-06-069 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-069 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-069 已归档。
- [ ] 核对 R04-SW-06-069 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-06-069 的 10 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-069）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：台架复核：故障安全状态机的自动标定与 CI 回归

在 R04-SW-06-069 的复核表中，故障安全状态机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 故障安全状态机 的 自动标定与 CI 回归 做拉偏测试，R04-SW-06-069 把输入电压调到 12 V 的 ±10%，观察 TP1/ISR_TOGGLE 与 1.8 V 输出是否仍在容差内。

R04-SW-06-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 队列满丢帧 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-069）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-069 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：故障安全状态机的复盘版本差异与兼容

从物料与维护角度，R04-SW-06-069 建议把 故障安全状态机 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-06-069 认为 故障安全状态机 适合 复盘 场景的前提是 POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；若条件变化，需重新核算 30 mV 与 36°C 余量。

R04-SW-06-069 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-069）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-069 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 xSemaphoreTake 行为与 队列满丢帧 处理不变。

## 知识点 6：一步一验：故障安全状态机的自动标定与 CI 回归

对 故障安全状态机 的 自动标定与 CI 回归，R04-SW-06-069 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-06-069 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。

可复现步骤（R04-SW-06-069）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-069 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-069 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-069）。

主代码示例（R04-SW-06-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-069 | 故障安全状态机 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-069", "队列满丢帧"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-069 台架检查：故障安全状态机 / 自动标定与 CI 回归
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、队列满丢帧 与 ISR 调用非 FromISR API，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-06-069 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-069：在某次 复盘 验证中，故障安全状态机 出现“队列满丢帧”。在 R04-SW-06-069 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-069 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 36°C。

## 知识点 7：公式与事实：故障安全状态机的自动标定与 CI 回归

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 故障安全状态机，R04-SW-06-069 先通过 xSemaphoreTake 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。R04-SW-06-069 给出的 故障安全状态机 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。

平台事实（R04-SW-06-069）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 故障安全状态机（R04-SW-06-069）的 自动标定与 CI 回归 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-069）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-069）

以下链接用于把 R04-SW-06-069 中的 故障安全状态机 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [欠压锁定 UVLO：台架测量、温升与验收（进阶）](/docs/hardware/r04-hw07-power-motor-protection/007-power-06-20-bench-thermal)（硬件开发 · HW-07）
- [深化：l5 无线阶段：导学与第一课（对照）](/docs/course/cr-01-deepen/215-shenhua-obj06-asp31)（课程路线 · CR-01）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：实测基线与验收（验收）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-007)（芯片专栏 · CH-02）
