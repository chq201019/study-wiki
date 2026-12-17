---
category: software
description: ISR 与任务分层的自动标定与 CI 回归：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-068）。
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
title: ISR 与任务分层：自动标定与 CI 回归（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ISR 与任务分层：自动标定与 CI 回归（实战）

> 先看结论：ISR 与任务分层 在 实战 场景下做 自动标定与 CI 回归，关键不是单次读数，而是 IWDG_KR、TP1/ISR_TOGGLE 与 SysTick_IRQn 三者同时可复现（R04-SW-06-068）。

## 知识点 1：先定边界：ISR 与任务分层的自动标定与 CI 回归（R04-SW-06-068）

R04-SW-06-068 将 ISR 与任务分层 的 自动标定与 CI 回归 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 ISR 与任务分层 的 自动标定与 CI 回归 之前，R04-SW-06-068 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-06-068 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-068 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电机与执行器）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 93.9% 效率/误差目标同时成立（R04-SW-06-068）。

下表把 R04-SW-06-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 错过控制截止时间；ISR 调用非 FromISR API |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-068 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ISR 与任务分层的自动标定与 CI 回归：期望值、容差与实测位

为了让第二个人复现 R04-SW-06-068，每次调整只改一个变量，并保存调整前后 TP1/ISR_TOGGLE 波形、IWDG_KR 读回与串口日志。对 ISR 与任务分层 的 自动标定与 CI 回归 做温升测试，R04-SW-06-068 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-06-068 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-068）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-068 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：自动标定与 CI 回归选型：ISR 与任务分层的替代与边界

在 R04-SW-06-068 的 实战 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-06-068 中比较 ISR 与任务分层 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-06-068 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-068）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-068 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 4：ISR 与任务分层验收清单与归档

量产前复核 ISR 与任务分层，R04-SW-06-068 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 ISR 与任务分层 的跨栏目链接与资料来源，R04-SW-06-068 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-06-068 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-068 已归档。
- [ ] 核对 R04-SW-06-068 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-068 的 25 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-068）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：异常定位：ISR 与任务分层的错过控制截止时间

在 R04-SW-06-068 的故障树中，ISR 与任务分层 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 ISR 与任务分层 的异常，R04-SW-06-068 按“供电 24 V→共地→参考/引脚复用→IWDG_KR 配置→SysTick_IRQn 计数→保护动作”六层排查。

R04-SW-06-068 的故障与错误索引：

| 症状/错误线索（R04-SW-06-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-068）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、错过控制截止时间 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 6：ISR 与任务分层的自动标定与 CI 回归：数据手册口径

若把 ISR 与任务分层 的 自动标定与 CI 回归 写成初始化序列，R04-SW-06-068 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-06-068 给出的 ISR 与任务分层 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 1 kSPS 与 25 kHz 核算。

平台事实（R04-SW-06-068）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 ISR 与任务分层（R04-SW-06-068）的 自动标定与 CI 回归 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-068）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：ISR 与任务分层的自动标定与 CI 回归

为避免把配置错误误判为硬件故障，R04-SW-06-068 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。接线前在 R04-SW-06-068 中用万用表确认 24 V 电源极性、共地与 TP1/ISR_TOGGLE 无短路，再上电执行 xSemaphoreTake 初始化。

可复现步骤（R04-SW-06-068）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-068 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-068 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-068）。

主代码示例（R04-SW-06-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-068 | ISR 与任务分层 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-068", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-068 台架检查：ISR 与任务分层 / 自动标定与 CI 回归
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-06-068 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-068：在某次 实战 验证中，ISR 与任务分层 出现“错过控制截止时间”。在 R04-SW-06-068 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-068 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-SW-06-068）

以下链接用于把 R04-SW-06-068 中的 ISR 与任务分层 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [采样保持与源阻抗匹配：电机反馈与换相/编码器（排错）](/docs/hardware/r04-hw04-adc-dac-afe/037-motor-10-18-motor-feedback)（硬件开发 · HW-04）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
- [深化：STM32H7 高解析定时器：电气阈值与驱动能力（验收）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-018)（芯片专栏 · CH-01）
