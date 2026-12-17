---
category: software
description: 低功耗与唤醒抖动的PID 离散化与抗积分饱和：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-112）。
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
- topic/power
- topic/adc
- power
- adc
- platform/rtos
- new
title: 低功耗与唤醒抖动：PID 离散化与抗积分饱和
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 低功耗与唤醒抖动：PID 离散化与抗积分饱和

> 阅读提示：R04-SW-06-112 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 电机与执行器，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：低功耗与唤醒抖动的PID 离散化与抗积分饱和（R04-SW-06-112）

把 低功耗与唤醒抖动 用于 基础 场景前，R04-SW-06-112 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。围绕 低功耗与唤醒抖动 的 PID 离散化与抗积分饱和，R04-SW-06-112 把验收条件固定为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-06-112 中，本页对象「低功耗与唤醒抖动」在 SW-06 的关键约束为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定。R04-SW-06-112 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：低功耗与唤醒抖动（SW-06 / 电机与执行器）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 90.1% 效率/误差目标同时成立（R04-SW-06-112）。

下表把 R04-SW-06-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗与唤醒抖动（SW-06）：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 5 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 k_timer expiry |
| F5 异常与边界 | 互斥锁死锁；看门狗复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-112 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：低功耗与唤醒抖动在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-06-112）：低功耗与唤醒抖动 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-06-112 中比较 低功耗与唤醒抖动 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-06-112 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、k_timer expiry 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-112）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-112 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 互斥锁死锁 处理不变。

## 知识点 3：PID 离散化与抗积分饱和实操：低功耗与唤醒抖动接线与初始化

在 基础 实现中，R04-SW-06-112 把 低功耗与唤醒抖动 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。在 R04-SW-06-112 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 IWDG_KR 复位值后再接入功率级。

可复现步骤（R04-SW-06-112）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-112 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-06-112 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-112）。

主代码示例（R04-SW-06-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-112 | 低功耗与唤醒抖动 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-112", "互斥锁死锁"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-112，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-112 台架检查：低功耗与唤醒抖动 / PID 离散化与抗积分饱和
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、互斥锁死锁 与 看门狗复位，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-112 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-112：在某次 基础 验证中，低功耗与唤醒抖动 出现“互斥锁死锁”。在 R04-SW-06-112 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-112 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 46°C。

## 知识点 4：示波器/万用表下的低功耗与唤醒抖动

对 低功耗与唤醒抖动 的 PID 离散化与抗积分饱和 做拉偏测试，R04-SW-06-112 把输入电压调到 12 V 的 ±10%，观察 TP1/ISR_TOGGLE 与 3.3 V 输出是否仍在容差内。R04-SW-06-112 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-112 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-112）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-112 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-112 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：PID 离散化与抗积分饱和与PWM_CCR

如果 低功耗与唤醒抖动 出现 互斥锁死锁，R04-SW-06-112 建议先保存 PWM_CCR 状态与 TP1/ISR_TOGGLE 波形，再用最小配置复现以隔离外围电路。对 低功耗与唤醒抖动 做边界注入，R04-SW-06-112 覆盖断线、短路、过压、欠压、过温与 k_timer expiry 抢占，记录检测时间与恢复动作。

R04-SW-06-112 的故障与错误索引：

| 症状/错误线索（R04-SW-06-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-112）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、互斥锁死锁 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 6：低功耗与唤醒抖动放行清单与维护要点

面向后续维护，R04-SW-06-112 在文档中写明 IWDG_KR 的敏感位、TP1/ISR_TOGGLE 的复用冲突与 互斥锁死锁 的恢复步骤，避免误改。量产前复核 低功耗与唤醒抖动，R04-SW-06-112 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-112 交付前逐项勾选：
- [ ] 确认 低功耗与唤醒抖动 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-112 已归档。
- [ ] 核对 R04-SW-06-112 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-112 的 20 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-112）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 低功耗与唤醒抖动 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从IWDG_KR看低功耗与唤醒抖动的PID 离散化与抗积分饱和

Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；因此在 R04-SW-06-112 中检查 低功耗与唤醒抖动 时，TP1/ISR_TOGGLE 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从原理看，Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；这解释了 R04-SW-06-112 中 低功耗与唤醒抖动 的 PID 离散化与抗积分饱和 为什么必须同时核对 IWDG_KR 与 PWM_CCR。

平台事实（R04-SW-06-112）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 低功耗与唤醒抖动（R04-SW-06-112）的 PID 离散化与抗积分饱和 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-112）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-112）

以下链接用于把 R04-SW-06-112 中的 低功耗与唤醒抖动 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw04-adc-dac-afe/120-power-11-05-sampling-alias)（硬件开发 · HW-04）
- [预测维护数据管道：学习目标与先修评估（成本）](/docs/course/r04-cr08-edge-ai-analog-route/070-motor-03-01-goals-prereq)（课程路线 · CR-08）
- [STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）](/docs/chips/r04-ch01-stm32-analog/056-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-01）
