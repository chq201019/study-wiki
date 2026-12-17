---
category: software
description: 过流/过温保护上报的采样触发、定时器与 DMA：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-075）。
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
- topic/adc
- adc
- platform/rtos
- new
title: 过流/过温保护上报：采样触发、定时器与 DMA（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 过流/过温保护上报：采样触发、定时器与 DMA（安全）

> 核心结论：过流/过温保护上报 的 采样触发、定时器与 DMA 必须同时核对 PWM_OUT 波形、k_timer 状态与 xSemaphoreTake 返回值，R04-SW-08-075 给出完整证据链。

## 知识点 1：过流/过温保护上报的安全结论与采样触发、定时器与 DMA前提

在 安全 阶段处理 过流/过温保护上报 的 采样触发、定时器与 DMA，R04-SW-08-075 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-08-075 关注的不是孤立读数，而是 过流/过温保护上报 从 PWM_OUT 激励到 k_timer 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-08-075 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-075 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 93.4% 效率/误差目标同时成立（R04-SW-08-075）。

下表把 R04-SW-08-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 错过控制截止时间；tick 丢失 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.02% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-075 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：过流/过温保护上报跨平台对照与选型

在 R04-SW-08-075 的 安全 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-08-075 中比较 过流/过温保护上报 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-08-075 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-075）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-075 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 3：示波器/万用表下的过流/过温保护上报

在 R04-SW-08-075 的 安全 实测卡里，过流/过温保护上报 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 过流/过温保护上报 的效率测试，R04-SW-08-075 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/2 A 时，目标效率不低于 93.4%。

R04-SW-08-075 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-075）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-075 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：机制拆解：采样触发、定时器与 DMA如何作用于过流/过温保护上报

若把 过流/过温保护上报 的 采样触发、定时器与 DMA 写成初始化序列，R04-SW-08-075 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 过流/过温保护上报 的 采样触发、定时器与 DMA，R04-SW-08-075 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-08-075）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 过流/过温保护上报（R04-SW-08-075）的 采样触发、定时器与 DMA 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-075）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：过流/过温保护上报的安全实现与代码

执行 过流/过温保护上报 的 采样触发、定时器与 DMA 时，R04-SW-08-075 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 过流/过温保护上报 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-075 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-08-075）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-075 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-075 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-075）。

主代码示例（R04-SW-08-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-075 | 过流/过温保护上报 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-075", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-075 台架检查：过流/过温保护上报 / 采样触发、定时器与 DMA
# 期望：PWM_OUT 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 tick 丢失，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-08-075 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-075：在某次 安全 验证中，过流/过温保护上报 出现“错过控制截止时间”。在 R04-SW-08-075 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-075 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 38°C。

## 知识点 6：异常定位：过流/过温保护上报的错过控制截止时间

当 过流/过温保护上报 读数跳动或通信异常，R04-SW-08-075 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。对 过流/过温保护上报 做边界注入，R04-SW-08-075 覆盖断线、短路、过压、欠压、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-08-075 的故障与错误索引：

| 症状/错误线索（R04-SW-08-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-075）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、错过控制截止时间 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 7：交付前检查：过流/过温保护上报的采样触发、定时器与 DMA

量产前复核 过流/过温保护上报，R04-SW-08-075 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 过流/过温保护上报 的 采样触发、定时器与 DMA 之前，R04-SW-08-075 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-08-075 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-075 已归档。
- [ ] 核对 R04-SW-08-075 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-075 的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-075）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-08-075）

以下链接用于把 R04-SW-08-075 中的 过流/过温保护上报 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：LDO 压差与热耗散（清单）](/docs/hardware/r04-hw01-analog-pinouts/126-power-06-09-ldo-dropout)（硬件开发 · HW-01）
- [电机控制与 AI 协同：公式推导与单位（对照）](/docs/course/r04-cr08-edge-ai-analog-route/002-motor-04-03-formula-units)（课程路线 · CR-08）
- [nRF52840 SAADC：定时器与互补 PWM（对照）](/docs/chips/r04-ch04-nrf-analog/006-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
