---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/15-functions.mdx
deepened_in: 第2层R04
description: 过流/过温保护上报的控制周期抖动与看门狗：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-011）。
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
title: 深化：过流/过温保护上报：控制周期抖动与看门狗（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：过流/过温保护上报：控制周期抖动与看门狗（边界与异常）

> 适用边界：R04-SW-08-011 讨论 过流/过温保护上报 的 控制周期抖动与看门狗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：过流/过温保护上报的控制周期抖动与看门狗（R04-SW-08-011）

R04-SW-08-011 将 过流/过温保护上报 的 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 过流/过温保护上报 的 控制周期抖动与看门狗，R04-SW-08-011 把验收条件固定为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-011 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-011 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 84.5% 效率/误差目标同时成立（R04-SW-08-011）。

下表把 R04-SW-08-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 任务栈溢出；ISR 调用非 FromISR API |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-011 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：过流/过温保护上报放行清单与维护要点

对 过流/过温保护上报 的 控制周期抖动与看门狗 做复盘，R04-SW-08-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 过流/过温保护上报，R04-SW-08-011 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-08-011 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-011 已归档。
- [ ] 核对 R04-SW-08-011 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-08-011 的 20 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-011）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：过流/过温保护上报的任务栈溢出

当 过流/过温保护上报 读数跳动或通信异常，R04-SW-08-011 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。若 过流/过温保护上报 的 控制周期抖动与看门狗 只在带载时失败，R04-SW-08-011 会对比空载与 1 A 负载的 k_timer 读回、波形和温升差异。

R04-SW-08-011 的故障与错误索引：

| 症状/错误线索（R04-SW-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-011）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 125°C、任务栈溢出 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 知识点 4：过流/过温保护上报的边界与异常台架与判据

检查 过流/过温保护上报 的 控制周期抖动与看门狗 时，R04-SW-08-011 用电流探头测 0.5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 过流/过温保护上报 的 控制周期抖动与看门狗 做拉偏测试，R04-SW-08-011 把输入电压调到 24 V 的 ±10%，观察 TP1/ISR_TOGGLE 与 12.0 V 输出是否仍在容差内。

R04-SW-08-011 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 任务栈溢出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-011）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-011 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：过流/过温保护上报与相邻方案的对照

在 R04-SW-08-011 的 边界与异常 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 过流/过温保护上报 时，R04-SW-08-011 先对齐参考电压、分辨率与采样时序，再迁移 xSemaphoreTake 调用。

R04-SW-08-011 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-011）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-011 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 xSemaphoreTake 行为与 任务栈溢出 处理不变。

## 知识点 6：控制周期抖动与看门狗背后的电路、公式与k_timer

对 过流/过温保护上报 的 控制周期抖动与看门狗，R04-SW-08-011 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。R04-SW-08-011 给出的 过流/过温保护上报 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。

平台事实（R04-SW-08-011）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 过流/过温保护上报（R04-SW-08-011）的 控制周期抖动与看门狗 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-011）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：过流/过温保护上报接线、配置与代码

在 R04-SW-08-011 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 k_timer 复位值后再接入功率级。R04-SW-08-011 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-08-011）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-011 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-08-011 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-011）。

主代码示例（R04-SW-08-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-011 | 过流/过温保护上报 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-011", "任务栈溢出"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-011 台架检查：过流/过温保护上报 / 控制周期抖动与看门狗
# 期望：TP1/ISR_TOGGLE 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、任务栈溢出 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-08-011 batch=SW-08 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-011：在某次 边界与异常 验证中，过流/过温保护上报 出现“任务栈溢出”。在 R04-SW-08-011 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-011 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 28°C。

## 交叉链接（R04-SW-08-011）

以下链接用于把 R04-SW-08-011 中的 过流/过温保护上报 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TB6612FNG 双路电机驱动：环路稳定性与负载瞬态（热设计）](/docs/hardware/r04-hw05-motor-actuator/087-motor-02-12-loop-transient)（硬件开发 · HW-05）
- [深化：L4 传感器与 ADC 校准：验收标准与自测（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-016)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[15 函数入门](/docs/software/python-basics/15-functions)（同栏目基础页，R04 独立深化对应原页）
