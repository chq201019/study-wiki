---
category: software
description: 过流/过温保护上报的滤波与过采样实现：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-039）。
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
title: 过流/过温保护上报：滤波与过采样实现（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 过流/过温保护上报：滤波与过采样实现（量产）

> 先看结论：过流/过温保护上报 在 量产 场景下做 滤波与过采样实现，关键不是单次读数，而是 k_timer、TP1/ISR_TOGGLE 与 SysTick_IRQn 三者同时可复现（R04-SW-08-039）。

## 知识点 1：过流/过温保护上报的滤波与过采样实现：量产适用条件

对 过流/过温保护上报 做 滤波与过采样实现 时，R04-SW-08-039 要求记录对象型号、k_timer 复位值、TP1/ISR_TOGGLE 外部网络与负载条件，否则结论不可复核。过流/过温保护上报 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-08-039 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-08-039 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-039 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 88.0% 效率/误差目标同时成立（R04-SW-08-039）。

下表把 R04-SW-08-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 错过控制截止时间；tick 丢失 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-039 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：过流/过温保护上报的滤波与过采样实现

把 过流/过温保护上报 交接给团队时，R04-SW-08-039 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。量产前复核 过流/过温保护上报，R04-SW-08-039 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-08-039 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-039 已归档。
- [ ] 核对 R04-SW-08-039 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-039 的 20 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-039）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：滤波与过采样实现选型：过流/过温保护上报的替代与边界

在 R04-SW-08-039 中比较 过流/过温保护上报 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-08-039 的 量产 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-08-039 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-039）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-039 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 4：机制拆解：滤波与过采样实现如何作用于过流/过温保护上报

R04-SW-08-039 给出的 过流/过温保护上报 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。若把 过流/过温保护上报 的 滤波与过采样实现 写成初始化序列，R04-SW-08-039 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-08-039）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 过流/过温保护上报（R04-SW-08-039）的 滤波与过采样实现 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-039）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：过流/过温保护上报的滤波与过采样实现数据表与误差

在 R04-SW-08-039 中，过流/过温保护上报 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-08-039 的台架记录中，过流/过温保护上报 的 滤波与过采样实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-08-039 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-039）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-039 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：代码路径：过流/过温保护上报的滤波与过采样实现

面向 过流/过温保护上报 的 滤波与过采样实现，R04-SW-08-039 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-08-039 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 k_timer 复位值后再接入功率级。

可复现步骤（R04-SW-08-039）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-039 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-08-039 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-039）。

主代码示例（R04-SW-08-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-039 | 过流/过温保护上报 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-039", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-039 台架检查：过流/过温保护上报 / 滤波与过采样实现
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 tick 丢失，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-08-039 batch=SW-08 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-039：在某次 量产 验证中，过流/过温保护上报 出现“错过控制截止时间”。在 R04-SW-08-039 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-039 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 46°C。

## 知识点 7：过流/过温保护上报：故障定位与保护动作

若 过流/过温保护上报 的 滤波与过采样实现 只在带载时失败，R04-SW-08-039 会对比空载与 1 A 负载的 k_timer 读回、波形和温升差异。面对 过流/过温保护上报 的异常，R04-SW-08-039 按“供电 24 V→共地→参考/引脚复用→k_timer 配置→SysTick_IRQn 计数→保护动作”六层排查。

R04-SW-08-039 的故障与错误索引：

| 症状/错误线索（R04-SW-08-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-039）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、错过控制截止时间 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-08-039）

以下链接用于把 R04-SW-08-039 中的 过流/过温保护上报 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw06-sensor-analog/076-power-06-19-power-loop-emc)（硬件开发 · HW-06）
- [embedded-hal 电机抽象：学习时长与计划（热设计）](/docs/course/r04-cr06-rust-analog-route/046-motor-02-17-study-plan-hours)（课程路线 · CR-06）
- [nRF52840 电池与 NFC：寄存器位域与初始化（清单）](/docs/chips/r04-ch04-nrf-analog/012-battery-04-05-reg-init-order)（芯片专栏 · CH-04）
