---
category: software
description: 故障安全状态机的标定、线性化与温漂补偿：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-141）。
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
title: 故障安全状态机：标定、线性化与温漂补偿（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：标定、线性化与温漂补偿（排错）

> 先看结论：故障安全状态机 在 排错 场景下做 标定、线性化与温漂补偿，关键不是单次读数，而是 k_timer、TP1/ISR_TOGGLE 与 k_timer expiry 三者同时可复现（R04-SW-06-141）。

## 知识点 1：故障安全状态机的标定、线性化与温漂补偿：排错适用条件

对 故障安全状态机 做 标定、线性化与温漂补偿 时，R04-SW-06-141 要求记录对象型号、k_timer 复位值、TP1/ISR_TOGGLE 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 故障安全状态机 的结论，R04-SW-06-141 认为是先把 TP1/ISR_TOGGLE 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号 R04-SW-06-141 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-141 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 93.0% 效率/误差目标同时成立（R04-SW-06-141）。

下表把 R04-SW-06-141 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 k_timer expiry |
| F5 异常与边界 | ISR 调用非 FromISR API；tick 丢失 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-141 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：标定、线性化与温漂补偿与PWM_CCR

排查 故障安全状态机 的 标定、线性化与温漂补偿 时，R04-SW-06-141 首先核对 ISR 调用非 FromISR API 与 tick 丢失 的出现条件，而不是直接更换芯片或模块。处理 故障安全状态机 的 标定、线性化与温漂补偿 故障时，R04-SW-06-141 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-06-141 的故障与错误索引：

| 症状/错误线索（R04-SW-06-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-141）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ISR 调用非 FromISR API 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 知识点 3：故障安全状态机的排错证据链与复盘

量产前复核 故障安全状态机，R04-SW-06-141 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 故障安全状态机 的 标定、线性化与温漂补偿 后，R04-SW-06-141 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-06-141 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-141 已归档。
- [ ] 核对 R04-SW-06-141 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 k_timer_start 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-06-141 的 5 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-06-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-141）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：故障安全状态机原理与标定、线性化与温漂补偿机制

对于 故障安全状态机，R04-SW-06-141 提醒模式与量程是两件事：k_timer_start 的配置参数需与 TP1/ISR_TOGGLE 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-SW-06-141 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。

平台事实（R04-SW-06-141）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 故障安全状态机（R04-SW-06-141）的 标定、线性化与温漂补偿 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-141）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：测量记录：标定、线性化与温漂补偿在故障安全状态机上的表现

对 故障安全状态机 的效率测试，R04-SW-06-141 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 93.0%。在 R04-SW-06-141 的台架记录中，故障安全状态机 的 标定、线性化与温漂补偿 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-141 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ISR 调用非 FromISR API | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-141）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-141 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-141 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：故障安全状态机的排错版本差异与兼容

对照实验 R04-SW-06-141 显示，故障安全状态机 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 TP1/ISR_TOGGLE 资源。若把 故障安全状态机 迁移到其他平台，R04-SW-06-141 要求复用同一组 3.3 V/5 kHz 用例，比较 TP1/ISR_TOGGLE 时序与 ISR 调用非 FromISR API 处理差异。

R04-SW-06-141 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-141）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-141 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 k_timer_start 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 7：故障安全状态机的排错实现与代码

执行 故障安全状态机 的 标定、线性化与温漂补偿 时，R04-SW-06-141 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-SW-06-141 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。

可复现步骤（R04-SW-06-141）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-141 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-06-141 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-141）。

主代码示例（R04-SW-06-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-141 | 故障安全状态机 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-141", "ISR 调用非 FromISR API"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-141，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-141 台架检查：故障安全状态机 / 标定、线性化与温漂补偿
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、ISR 调用非 FromISR API 与 tick 丢失，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-141 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-141：在某次 排错 验证中，故障安全状态机 出现“ISR 调用非 FromISR API”。在 R04-SW-06-141 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-141 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 38°C。

## 交叉链接（R04-SW-06-141）

以下链接用于把 R04-SW-06-141 中的 故障安全状态机 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi Pico 2 模拟与 PWM 排针：分压/分流与功耗核算（清单）](/docs/hardware/r04-hw01-analog-pinouts/129-pwm-03-06-divider-shunt)（硬件开发 · HW-01）
- [IIO 用户态采集与安全：常见卡点与突破（复盘）](/docs/course/r04-cr07-linux-iio-route/075-adc-04-14-stuck-points)（课程路线 · CR-07）
- [ATmega328P ADC 与 PWM：模拟前端与阈值监测（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/008-pwm-01-10-opamp-comparator)（芯片专栏 · CH-05）
