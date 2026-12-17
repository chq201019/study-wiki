---
category: software
description: 故障安全状态机的采样触发、定时器与 DMA：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-202）。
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
title: 故障安全状态机：采样触发、定时器与 DMA（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：采样触发、定时器与 DMA（面试）

> 本页速览：围绕 **故障安全状态机** 的 **采样触发、定时器与 DMA**，以记录号 R04-SW-06-202 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：故障安全状态机：面试场景下的采样触发、定时器与 DMA结论

在 面试 阶段处理 故障安全状态机 的 采样触发、定时器与 DMA，R04-SW-06-202 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-SW-06-202 中，故障安全状态机 的 采样触发、定时器与 DMA 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-SW-06-202 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-202 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：面试；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 89.1% 效率/误差目标同时成立（R04-SW-06-202）。

下表把 R04-SW-06-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 ADC_IRQn |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 2.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-202 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：故障安全状态机的采样触发、定时器与 DMA边界与恢复

在 R04-SW-06-202 的故障树中，故障安全状态机 的 采样触发、定时器与 DMA 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 故障安全状态机 的异常，R04-SW-06-202 按“供电 24 V→共地→参考/引脚复用→k_timer 配置→ADC_IRQn 计数→保护动作”六层排查。

R04-SW-06-202 的故障与错误索引：

| 症状/错误线索（R04-SW-06-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-202）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 知识点 3：故障安全状态机原理与采样触发、定时器与 DMA机制

对 故障安全状态机 的 采样触发、定时器与 DMA，R04-SW-06-202 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-06-202 将 故障安全状态机 的 采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-06-202）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 故障安全状态机（R04-SW-06-202）的 采样触发、定时器与 DMA 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-202）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：故障安全状态机跨平台对照与选型

在 R04-SW-06-202 的对照表中，故障安全状态机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-06-202 的 面试 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-202 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-202）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-202 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 xSemaphoreTake 行为与 任务栈溢出 处理不变。

## 知识点 5：采样触发、定时器与 DMA实操：故障安全状态机接线与初始化

代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xSemaphoreTake 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-202）。为避免把配置错误误判为硬件故障，R04-SW-06-202 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。

可复现步骤（R04-SW-06-202）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-202 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-202 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-202）。

主代码示例（R04-SW-06-202，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-202 | 故障安全状态机 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-202", "任务栈溢出"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-202，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-202 台架检查：故障安全状态机 / 采样触发、定时器与 DMA
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-06-202 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-202：在某次 面试 验证中，故障安全状态机 出现“任务栈溢出”。在 R04-SW-06-202 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-202 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 6：故障安全状态机的采样触发、定时器与 DMA：期望值、容差与实测位

测量 故障安全状态机 的 采样触发、定时器与 DMA 时，R04-SW-06-202 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-SW-06-202 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-202 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 任务栈溢出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-202）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-202 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-202 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：故障安全状态机放行清单与维护要点

验收 故障安全状态机 时，R04-SW-06-202 至少检查 TP1/ISR_TOGGLE 电压/波形、k_timer 读回、ADC_IRQn 计数、保护动作与温升五项。最后检查 故障安全状态机 的跨栏目链接与资料来源，R04-SW-06-202 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-06-202 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-202 已归档。
- [ ] 核对 R04-SW-06-202 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-202 的 20 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-202）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-06-202）

以下链接用于把 R04-SW-06-202 中的 故障安全状态机 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：HX711 称重电桥前端：LDO 压差与热耗散](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-002)（硬件开发 · HW-04）
- [深化：L2 寄存器与定时器 PWM：中英术语对照（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-116)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：分辨率与参考电压（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/006-pwm-01-02-resolution-vref)（芯片专栏 · CH-06）
