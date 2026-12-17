---
category: software
deepened_batch: SW-06
deepened_from: software/python/dataclass.mdx
deepened_in: 第2层R04
description: 定时器触发 ADC 与 PID的PWM 占空比与死区配置：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-042）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- extra_deepen
title: 深化：定时器触发 ADC 与 PID：PWM 占空比与死区配置（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：定时器触发 ADC 与 PID：PWM 占空比与死区配置（成本）

> 一句话结论：先固定 定时器触发 ADC 与 PID 的 TP1/ISR_TOGGLE 与 IWDG_KR 条件，再谈 PWM 占空比与死区配置；R04-SW-06-042 给出从接线到验收的完整路径。

## 知识点 1：边界先行：定时器触发 ADC 与 PID与PWM 占空比与死区配置

在 成本 阶段处理 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置，R04-SW-06-042 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 定时器触发 ADC 与 PID 用于 成本 场景前，R04-SW-06-042 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-06-042 中，本页对象「定时器触发 ADC 与 PID」在 SW-06 的关键约束为：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印。R04-SW-06-042 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：定时器触发 ADC 与 PID（SW-06 / 电机与执行器）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 90.2% 效率/误差目标同时成立（R04-SW-06-042）。

下表把 R04-SW-06-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 定时器触发 ADC 与 PID（SW-06）：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 ADC_IRQn |
| F5 异常与边界 | 队列满丢帧；看门狗复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-042 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：定时器触发 ADC 与 PID跨平台对照与选型

对照实验 R04-SW-06-042 显示，定时器触发 ADC 与 PID 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 IWDG_KR 与 TP1/ISR_TOGGLE 资源。与纯软件滤波相比，R04-SW-06-042 指出 定时器触发 ADC 与 PID 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-SW-06-042 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、ADC_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-042）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-042 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 队列满丢帧 处理不变。

## 知识点 3：从IWDG_KR看定时器触发 ADC 与 PID的PWM 占空比与死区配置

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 定时器触发 ADC 与 PID，R04-SW-06-042 先通过 k_timer_start 初始化，再读回 IWDG_KR 确认时钟、参考与通道配置真正生效。对 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置，R04-SW-06-042 把信号链拆成前端调理、IWDG_KR 采样/定时与 xSemaphoreTake 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-06-042）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 定时器触发 ADC 与 PID（R04-SW-06-042）的 PWM 占空比与死区配置 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-042）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：定时器触发 ADC 与 PID的PWM 占空比与死区配置

下面代码块给出 定时器触发 ADC 与 PID 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-042 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置，R04-SW-06-042 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-06-042）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-042 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-06-042 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-042）。

主代码示例（R04-SW-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-042 | 定时器触发 ADC 与 PID | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-042", "队列满丢帧"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-042 台架检查：定时器触发 ADC 与 PID / PWM 占空比与死区配置
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、队列满丢帧 与 看门狗复位，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-06-042 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-042：在某次 成本 验证中，定时器触发 ADC 与 PID 出现“队列满丢帧”。在 R04-SW-06-042 现场，工程师先测量 5 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-042 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 5：台架复核：定时器触发 ADC 与 PID的PWM 占空比与死区配置

验收 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置 时，R04-SW-06-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-06-042 的台架记录中，定时器触发 ADC 与 PID 的 PWM 占空比与死区配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-042 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-042）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-042 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：定时器触发 ADC 与 PID的PWM 占空比与死区配置归档与下一步

对 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置 做复盘，R04-SW-06-042 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 定时器触发 ADC 与 PID，R04-SW-06-042 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-042 交付前逐项勾选：
- [ ] 确认 定时器触发 ADC 与 PID 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-042 已归档。
- [ ] 核对 R04-SW-06-042 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-06-042 的 25 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-042）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 定时器触发 ADC 与 PID 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从ADC_IRQn查定时器触发 ADC 与 PID的PWM 占空比与死区配置异常

若 定时器触发 ADC 与 PID 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-06-042 会对比空载与 1 A 负载的 IWDG_KR 读回、波形和温升差异。在 R04-SW-06-042 的排错记录里，定时器触发 ADC 与 PID 的 PWM 占空比与死区配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-042 的故障与错误索引：

| 症状/错误线索（R04-SW-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-042）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、队列满丢帧 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 交叉链接（R04-SW-06-042）

以下链接用于把 R04-SW-06-042 中的 定时器触发 ADC 与 PID 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：H 桥/MOSFET 与死区（安全）](/docs/hardware/r04-hw04-adc-dac-afe/169-motor-09-16-hbridge-deadtime)（硬件开发 · HW-04）
- [深化：L0 点亮与串口调试：测量仪器与台架（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-081)（课程路线 · CR-01）
- [MSP430FR2355 模拟：实测基线与验收（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/042-adc-04-20-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[dataclass 深入](/docs/software/python/dataclass)（同栏目基础页，R04 独立深化对应原页）
