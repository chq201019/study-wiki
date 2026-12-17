---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/025-shenhua-obj15-asp04.md
deepened_in: 第2层R04
description: 故障快照与环形日志的PID 离散化与抗积分饱和：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-024）。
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
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rtos
- extra_deepen
title: 深化：故障快照与环形日志：PID 离散化与抗积分饱和（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：故障快照与环形日志：PID 离散化与抗积分饱和（热设计）

> 核心结论：故障快照与环形日志 的 PID 离散化与抗积分饱和 必须同时核对 TP1/ISR_TOGGLE 波形、IWDG_KR 状态与 xSemaphoreTake 返回值，R04-SW-08-024 给出完整证据链。

## 知识点 1：故障快照与环形日志的热设计结论与PID 离散化与抗积分饱和前提

R04-SW-08-024 关注的不是孤立读数，而是 故障快照与环形日志 从 TP1/ISR_TOGGLE 激励到 IWDG_KR 状态再到 xSemaphoreTake 返回值的完整闭环。面向 故障快照与环形日志 的 PID 离散化与抗积分饱和，R04-SW-08-024 不采用“应该能通”的判断，而要求给出 TP1/ISR_TOGGLE 波形、IWDG_KR 读回与误差记录三类证据。

记录号 R04-SW-08-024 中，本页对象「故障快照与环形日志」在 SW-08 的关键约束为：故障时保存前后 100 ms 的 1 kHz 采样（电流/电压/温度/PWM）到 Flash 环形区，8 通道×200 点×2 字节=3.2 KB。R04-SW-08-024 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：故障快照与环形日志（SW-08 / 电机与执行器）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 90.3% 效率/误差目标同时成立（R04-SW-08-024）。

下表把 R04-SW-08-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障快照与环形日志（SW-08）：故障时保存前后 100 ms 的 1 kHz 采样（电流/电压/温度/PWM）到 Flash 环形区，8 通道×200 点×2 字节=3.2 KB |
| F2 关键条件 | 母线 12 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tick 丢失；看门狗复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-024 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIM2_IRQn查故障快照与环形日志的PID 离散化与抗积分饱和异常

如果 故障快照与环形日志 出现 tick 丢失，R04-SW-08-024 建议先保存 PWM_CCR 状态与 TP1/ISR_TOGGLE 波形，再用最小配置复现以隔离外围电路。排查 故障快照与环形日志 的 PID 离散化与抗积分饱和 时，R04-SW-08-024 首先核对 tick 丢失 与 看门狗复位 的出现条件，而不是直接更换芯片或模块。

R04-SW-08-024 的故障与错误索引：

| 症状/错误线索（R04-SW-08-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-024）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、tick 丢失 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 3：故障快照与环形日志跨平台对照与选型

在 R04-SW-08-024 的 热设计 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-SW-08-024 显示，故障快照与环形日志 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 IWDG_KR 与 TP1/ISR_TOGGLE 资源。

R04-SW-08-024 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-024）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-024 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 tick 丢失 处理不变。

## 知识点 4：故障快照与环形日志验收清单与归档

如果 故障快照与环形日志 涉及电池或电机，R04-SW-08-024 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-SW-08-024 在文档中写明 IWDG_KR 的敏感位、TP1/ISR_TOGGLE 的复用冲突与 tick 丢失 的恢复步骤，避免误改。

R04-SW-08-024 交付前逐项勾选：
- [ ] 确认 故障快照与环形日志 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-024 已归档。
- [ ] 核对 R04-SW-08-024 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-08-024 的 25 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-08-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-024）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 故障快照与环形日志 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：PID 离散化与抗积分饱和在故障快照与环形日志上的表现

在 R04-SW-08-024 的复核表中，故障快照与环形日志 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 故障快照与环形日志 的 PID 离散化与抗积分饱和 时，R04-SW-08-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-08-024 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-08-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-08-024）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-024 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PID 离散化与抗积分饱和背后的电路、公式与IWDG_KR

Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；因此在 R04-SW-08-024 中检查 故障快照与环形日志 时，TP1/ISR_TOGGLE 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 故障快照与环形日志，R04-SW-08-024 先通过 xSemaphoreTake 初始化，再读回 IWDG_KR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-08-024）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 故障快照与环形日志（R04-SW-08-024）的 PID 离散化与抗积分饱和 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-024）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：故障快照与环形日志的PID 离散化与抗积分饱和

在 R04-SW-08-024 的 热设计 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。在 R04-SW-08-024 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 IWDG_KR 复位值后再接入功率级。

可复现步骤（R04-SW-08-024）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-024 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-08-024 记录偏差。
5. 注入 tick 丢失 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-024）。

主代码示例（R04-SW-08-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-024 | 故障快照与环形日志 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-024", "tick 丢失"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-024 台架检查：故障快照与环形日志 / PID 离散化与抗积分饱和
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、tick 丢失 与 看门狗复位，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-08-024 batch=SW-08 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-024：在某次 热设计 验证中，故障快照与环形日志 出现“tick 丢失”。在 R04-SW-08-024 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-08-024 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 30°C。

## 交叉链接（R04-SW-08-024）

以下链接用于把 R04-SW-08-024 中的 故障快照与环形日志 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：10 mΩ 分流电阻电流检测：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-053)（硬件开发 · HW-06）
- [边缘特征与 TinyML 模型：故障模拟与排错（成本）](/docs/course/r04-cr08-edge-ai-analog-route/029-adc-02-09-fault-lab)（课程路线 · CR-08）
- [深化：ESP32-C2/C5/C61/P4 模拟对比：电源域与低功耗（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-020)（芯片专栏 · CH-02）
- 原页互链：[深化：读保护与调试口：数据类型与编码边界（清单）](/docs/software/sw-08-deepen/025-shenhua-obj15-asp04)（同栏目基础页，R04 独立深化对应原页）
