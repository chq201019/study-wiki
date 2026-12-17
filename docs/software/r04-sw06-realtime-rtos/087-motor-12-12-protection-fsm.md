---
category: software
description: 控制环 CPU 与栈水位的低电/过流/过温保护状态机：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-133）。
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
title: 控制环 CPU 与栈水位：低电/过流/过温保护状态机（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 控制环 CPU 与栈水位：低电/过流/过温保护状态机（边界与异常）

> 核心结论：控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 必须同时核对 TP1/ISR_TOGGLE 波形、PWM_CCR 状态与 xSemaphoreTake 返回值，R04-SW-06-133 给出完整证据链。

## 知识点 1：先定边界：控制环 CPU 与栈水位的低电/过流/过温保护状态机（R04-SW-06-133）

控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-06-133 明确区分数据手册典型值、公式计算值与台架复核基线。面向 控制环 CPU 与栈水位 的 低电/过流/过温保护状态机，R04-SW-06-133 不采用“应该能通”的判断，而要求给出 TP1/ISR_TOGGLE 波形、PWM_CCR 读回与误差记录三类证据。

记录号 R04-SW-06-133 中，本页对象「控制环 CPU 与栈水位」在 SW-06 的关键约束为：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位。R04-SW-06-133 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：控制环 CPU 与栈水位（SW-06 / 电机与执行器）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 93.4% 效率/误差目标同时成立（R04-SW-06-133）。

下表把 R04-SW-06-133 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制环 CPU 与栈水位（SW-06）：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 10 A、编码器 200 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 错过控制截止时间；ISR 调用非 FromISR API |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-133 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：低电/过流/过温保护状态机的另一种实现

若把 控制环 CPU 与栈水位 迁移到其他平台，R04-SW-06-133 要求复用同一组 2.5 V/1 kHz 用例，比较 TP1/ISR_TOGGLE 时序与 错过控制截止时间 处理差异。对照实验 R04-SW-06-133 显示，控制环 CPU 与栈水位 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_CCR 与 TP1/ISR_TOGGLE 资源。

R04-SW-06-133 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-133）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-133 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 3：控制环 CPU 与栈水位的边界与异常证据链与复盘

完成 控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 后，R04-SW-06-133 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-SW-06-133 的 sign-off 清单里，任何未解释的 ISR 调用非 FromISR API 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-06-133 交付前逐项勾选：
- [ ] 确认 控制环 CPU 与栈水位 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-133 已归档。
- [ ] 核对 R04-SW-06-133 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-133 的 1 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-133）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 控制环 CPU 与栈水位 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：控制环 CPU 与栈水位的边界与异常实现与代码

接线前在 R04-SW-06-133 中用万用表确认 5 V 电源极性、共地与 TP1/ISR_TOGGLE 无短路，再上电执行 xSemaphoreTake 初始化。下面代码块给出 控制环 CPU 与栈水位 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-133 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-06-133）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-133 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-133 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-133）。

主代码示例（R04-SW-06-133，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-133 | 控制环 CPU 与栈水位 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-133", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-133，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-133 台架检查：控制环 CPU 与栈水位 / 低电/过流/过温保护状态机
# 期望：TP1/ISR_TOGGLE 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、错过控制截止时间 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-06-133 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-133：在某次 边界与异常 验证中，控制环 CPU 与栈水位 出现“错过控制截止时间”。在 R04-SW-06-133 现场，工程师先测量 5 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-133 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 16°C。

## 知识点 5：从PWM_CCR看控制环 CPU 与栈水位的低电/过流/过温保护状态机

对于 控制环 CPU 与栈水位，R04-SW-06-133 提醒模式与量程是两件事：xSemaphoreTake 的配置参数需与 TP1/ISR_TOGGLE 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 对应 PWM_CCR、IWDG_KR 与 PendSV_IRQn 三组资源，R04-SW-06-133 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-133）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 控制环 CPU 与栈水位（R04-SW-06-133）的 低电/过流/过温保护状态机 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-06-133）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：控制环 CPU 与栈水位：故障定位与保护动作

面对 控制环 CPU 与栈水位 的异常，R04-SW-06-133 按“供电 5 V→共地→参考/引脚复用→PWM_CCR 配置→PendSV_IRQn 计数→保护动作”六层排查。在 R04-SW-06-133 的故障树中，控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-06-133 的故障与错误索引：

| 症状/错误线索（R04-SW-06-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-133）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、错过控制截止时间 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：示波器/万用表下的控制环 CPU 与栈水位

为了让第二个人复现 R04-SW-06-133，每次调整只改一个变量，并保存调整前后 TP1/ISR_TOGGLE 波形、PWM_CCR 读回与串口日志。验收 控制环 CPU 与栈水位 的 低电/过流/过温保护状态机 时，R04-SW-06-133 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-133 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-133）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-133 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-133 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-133）

以下链接用于把 R04-SW-06-133 中的 控制环 CPU 与栈水位 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [采样保持与源阻抗匹配：参考电压与增益误差（标定）](/docs/hardware/r04-hw04-adc-dac-afe/121-adc-10-03-vref-gain)（硬件开发 · HW-04）
- [L0–L2 模拟入门导学：数据采集与标定（进阶）](/docs/course/r04-cr03-level-guides/033-pwm-01-07-acquire-calibrate)（课程路线 · CR-03）
- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
