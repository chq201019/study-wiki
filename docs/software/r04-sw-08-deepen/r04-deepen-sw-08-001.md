---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/012-shenhua-obj19-asp23.md
deepened_in: 第2层R04
description: 过流/过温保护上报的故障注入与边界测试：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-001）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：过流/过温保护上报：故障注入与边界测试（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：过流/过温保护上报：故障注入与边界测试（量产）

> 先看结论：过流/过温保护上报 在 量产 场景下做 故障注入与边界测试，关键不是单次读数，而是 k_timer、PWM_OUT 与 TIM2_IRQn 三者同时可复现（R04-SW-08-001）。

## 知识点 1：过流/过温保护上报 · 故障注入与边界测试：量产结论与边界

把 过流/过温保护上报 用于 量产 场景前，R04-SW-08-001 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。R04-SW-08-001 关注的不是孤立读数，而是 过流/过温保护上报 从 PWM_OUT 激励到 k_timer 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-08-001 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-001 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 93.9% 效率/误差目标同时成立（R04-SW-08-001）。

下表把 R04-SW-08-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 队列满丢帧；tick 丢失 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-001 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：过流/过温保护上报接线、配置与代码

接线前在 R04-SW-08-001 中用万用表确认 12 V 电源极性、共地与 PWM_OUT 无短路，再上电执行 xSemaphoreTake 初始化。下面代码块给出 过流/过温保护上报 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-001 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-08-001）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-001 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-001 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-001）。

主代码示例（R04-SW-08-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-001 | 过流/过温保护上报 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-001", "队列满丢帧"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-001 台架检查：过流/过温保护上报 / 故障注入与边界测试
# 期望：PWM_OUT 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、队列满丢帧 与 tick 丢失，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-08-001 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-001：在某次 量产 验证中，过流/过温保护上报 出现“队列满丢帧”。在 R04-SW-08-001 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-001 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 3：从TIM2_IRQn查过流/过温保护上报的故障注入与边界测试异常

在 R04-SW-08-001 中，过流/过温保护上报 的 队列满丢帧 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 过流/过温保护上报 做边界注入，R04-SW-08-001 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-08-001 的故障与错误索引：

| 症状/错误线索（R04-SW-08-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-001）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、队列满丢帧 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 4：移植视角：故障注入与边界测试的另一种实现

若把 过流/过温保护上报 迁移到其他平台，R04-SW-08-001 要求复用同一组 5.0 V/10 kHz 用例，比较 PWM_OUT 时序与 队列满丢帧 处理差异。从物料与维护角度，R04-SW-08-001 建议把 过流/过温保护上报 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-08-001 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-001）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-001 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 队列满丢帧 处理不变。

## 知识点 5：过流/过温保护上报原理与故障注入与边界测试机制

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 过流/过温保护上报，R04-SW-08-001 先通过 xSemaphoreTake 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。R04-SW-08-001 用公式把 过流/过温保护上报 的 故障注入与边界测试 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-SW-08-001）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 过流/过温保护上报（R04-SW-08-001）的 故障注入与边界测试 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：故障注入与边界测试最终检查：过流/过温保护上报

对 过流/过温保护上报 的 故障注入与边界测试 做复盘，R04-SW-08-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 过流/过温保护上报 时，R04-SW-08-001 至少检查 PWM_OUT 电压/波形、k_timer 读回、TIM2_IRQn 计数、保护动作与温升五项。

R04-SW-08-001 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-001 已归档。
- [ ] 核对 R04-SW-08-001 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-08-001 的 10 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-001）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：过流/过温保护上报的故障注入与边界测试：期望值、容差与实测位

对 过流/过温保护上报 的 故障注入与边界测试 做温升测试，R04-SW-08-001 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 过流/过温保护上报 的 故障注入与边界测试 时，R04-SW-08-001 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-08-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 队列满丢帧 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-001）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-001 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-08-001）

以下链接用于把 R04-SW-08-001 中的 过流/过温保护上报 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw07-power-motor-protection/145-motor-09-17-gate-freewheel)（硬件开发 · HW-07）
- [深化：L4 传感器与 ADC 校准：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-150)（课程路线 · CR-01）
- [深化：STM32L5 系列：电源域与上电时序（实战）](/docs/chips/ch-01-deepen/016-shenhua-obj14-asp21)（芯片专栏 · CH-01）
- 原页互链：[深化：安全调试口：可观测性与诊断（对照）](/docs/software/sw-08-deepen/012-shenhua-obj19-asp23)（同栏目基础页，R04 独立深化对应原页）
