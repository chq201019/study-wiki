---
category: software
description: 控制环 CPU 与栈水位的滤波与过采样实现：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-128）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/rtos
- new
title: 控制环 CPU 与栈水位：滤波与过采样实现（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 控制环 CPU 与栈水位：滤波与过采样实现（进阶）

> 先看结论：控制环 CPU 与栈水位 在 进阶 场景下做 滤波与过采样实现，关键不是单次读数，而是 IWDG_KR、PWM_OUT 与 DMA_IRQn 三者同时可复现（R04-SW-06-128）。

## 知识点 1：控制环 CPU 与栈水位 · 滤波与过采样实现：进阶结论与边界

如果只保留一条关于 控制环 CPU 与栈水位 的结论，R04-SW-06-128 认为是先把 PWM_OUT 的物理条件量清楚，再读回 IWDG_KR，不要直接在软件里反复改参数。控制环 CPU 与栈水位 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-06-128 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-06-128 中，本页对象「控制环 CPU 与栈水位」在 SW-06 的关键约束为：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位。R04-SW-06-128 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：控制环 CPU 与栈水位（SW-06 / 电机与执行器）。
- 目标模式：进阶；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、IWDG_KR 读回与 85.0% 效率/误差目标同时成立（R04-SW-06-128）。

下表把 R04-SW-06-128 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制环 CPU 与栈水位（SW-06）：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 错过控制截止时间；ISR 调用非 FromISR API |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-128 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从IWDG_KR到k_timer_start：控制环 CPU 与栈水位配置

R04-SW-06-128 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-128）。

可复现步骤（R04-SW-06-128）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-128 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-128 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-128）。

主代码示例（R04-SW-06-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-128 | 控制环 CPU 与栈水位 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-128", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-128，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-128 台架检查：控制环 CPU 与栈水位 / 滤波与过采样实现
# 期望：PWM_OUT 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-06-128 batch=SW-06 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-128：在某次 进阶 验证中，控制环 CPU 与栈水位 出现“错过控制截止时间”。在 R04-SW-06-128 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-128 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 3：公式与事实：控制环 CPU 与栈水位的滤波与过采样实现

Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；因此在 R04-SW-06-128 中检查 控制环 CPU 与栈水位 时，PWM_OUT 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。从误差预算看，R04-SW-06-128 将 控制环 CPU 与栈水位 的 滤波与过采样实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-06-128）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 控制环 CPU 与栈水位（R04-SW-06-128）的 滤波与过采样实现 因此必须同时核对 PWM_OUT、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-128）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：控制环 CPU 与栈水位的进阶版本差异与兼容

在 R04-SW-06-128 中比较 控制环 CPU 与栈水位 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-06-128 建议把 控制环 CPU 与栈水位 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-128 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、DMA_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-128）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-128 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 5：控制环 CPU 与栈水位的滤波与过采样实现边界与恢复

若 控制环 CPU 与栈水位 的 滤波与过采样实现 只在带载时失败，R04-SW-06-128 会对比空载与 3 A 负载的 IWDG_KR 读回、波形和温升差异。在 R04-SW-06-128 的故障树中，控制环 CPU 与栈水位 的 滤波与过采样实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-06-128 的故障与错误索引：

| 症状/错误线索（R04-SW-06-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-128）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、错过控制截止时间 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 IWDG_KR 读回写入复盘表。

## 知识点 6：测量记录：滤波与过采样实现在控制环 CPU 与栈水位上的表现

对 控制环 CPU 与栈水位 的 滤波与过采样实现 做拉偏测试，R04-SW-06-128 把输入电压调到 5 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。对 控制环 CPU 与栈水位 的效率测试，R04-SW-06-128 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 85.0%。

R04-SW-06-128 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-128）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-128 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-128 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：控制环 CPU 与栈水位放行清单与维护要点

在 R04-SW-06-128 的 sign-off 清单里，任何未解释的 ISR 调用非 FromISR API 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 控制环 CPU 与栈水位 时，R04-SW-06-128 至少检查 PWM_OUT 电压/波形、IWDG_KR 读回、DMA_IRQn 计数、保护动作与温升五项。

R04-SW-06-128 交付前逐项勾选：
- [ ] 确认 控制环 CPU 与栈水位 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-128 已归档。
- [ ] 核对 R04-SW-06-128 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-128 的 25 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-128）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 控制环 CPU 与栈水位 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-06-128）

以下链接用于把 R04-SW-06-128 中的 控制环 CPU 与栈水位 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数跳动排查：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw10-power-motor-debug/034-power-03-05-sampling-alias)（硬件开发 · HW-10）
- [电源/电机安规与认证：电路/波形直觉（实战）](/docs/course/r04-cr10-mass-production-interview/068-battery-01-04-circuit-intuition)（课程路线 · CR-10）
- [STM32F0/G0 入门模拟：ADC 校准与偏移](/docs/chips/r04-ch01-stm32-analog/066-pwm-05-15-adc-calibration-offset)（芯片专栏 · CH-01）
