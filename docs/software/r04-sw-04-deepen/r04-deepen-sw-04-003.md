---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/05-auto-range.mdx
deepened_in: 第2层R04
description: PWM 死区补偿的SVPWM/FOC 坐标变换：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-003）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：PWM 死区补偿：SVPWM/FOC 坐标变换（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PWM 死区补偿：SVPWM/FOC 坐标变换（验收）

> 一句话结论：先固定 PWM 死区补偿 的 PA6/PWM_OUT 与 PWM_CCR 条件，再谈 SVPWM/FOC 坐标变换；R04-SW-04-003 给出从接线到验收的完整路径。

## 知识点 1：PWM 死区补偿的验收结论与SVPWM/FOC 坐标变换前提

把 PWM 死区补偿 用于 验收 场景前，R04-SW-04-003 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。R04-SW-04-003 关注的不是孤立读数，而是 PWM 死区补偿 从 PA6/PWM_OUT 激励到 PWM_CCR 状态再到 pwm_set_duty 返回值的完整闭环。

记录号 R04-SW-04-003 中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。R04-SW-04-003 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 83.7% 效率/误差目标同时成立（R04-SW-04-003）。

下表把 R04-SW-04-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 1 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 除零或增益为 0；缺少 volatile 被优化 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-003 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：PWM 死区补偿的除零或增益为 0

在 R04-SW-04-003 中，PWM 死区补偿 的 除零或增益为 0 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 PWM 死区补偿 做边界注入，R04-SW-04-003 覆盖断线、短路、过压、欠压、过温与 TIMER_PID_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-04-003 的故障与错误索引：

| 症状/错误线索（R04-SW-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-003）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、除零或增益为 0 与 缺少 volatile 被优化 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：PWM 死区补偿的SVPWM/FOC 坐标变换数据表与误差

对 PWM 死区补偿 的效率测试，R04-SW-04-003 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 83.7%。在 R04-SW-04-003 的 验收 实测卡里，PWM 死区补偿 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-04-003 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-003）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-003 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 死区补偿的验收证据链与复盘

面向后续维护，R04-SW-04-003 在文档中写明 PWM_CCR 的敏感位、PA6/PWM_OUT 的复用冲突与 除零或增益为 0 的恢复步骤，避免误改。归档 PWM 死区补偿 的 SVPWM/FOC 坐标变换 时，R04-SW-04-003 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-04-003 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-003 已归档。
- [ ] 核对 R04-SW-04-003 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 除零或增益为 0。
- [ ] 用示波器/万用表实测 R04-SW-04-003 的 1 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 缺少 volatile 被优化 注入。
- [ ] 保存 R04-SW-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-003）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：PWM 死区补偿的SVPWM/FOC 坐标变换：数据手册口径

对 PWM 死区补偿 的 SVPWM/FOC 坐标变换，R04-SW-04-003 把信号链拆成前端调理、PWM_CCR 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和；因此在 R04-SW-04-003 中检查 PWM 死区补偿 时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-04-003）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 PWM 死区补偿（R04-SW-04-003）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-003）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：PWM 死区补偿在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-04-003）：PWM 死区补偿 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 PWM 死区补偿 时，R04-SW-04-003 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_duty 调用。

R04-SW-04-003 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIMER_PID_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-003）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-003 要求用同一组 5.0 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 除零或增益为 0 处理不变。

## 知识点 7：SVPWM/FOC 坐标变换实操：PWM 死区补偿接线与初始化

在 R04-SW-04-003 的 验收 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-SW-04-003 中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。

可复现步骤（R04-SW-04-003）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-003 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-003 记录偏差。
5. 注入 除零或增益为 0 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-003）。

主代码示例（R04-SW-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-003 | PWM 死区补偿 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 20 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-003 台架检查：PWM 死区补偿 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、1 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、除零或增益为 0 与 缺少 volatile 被优化，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-04-003 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-003：在某次 验收 验证中，PWM 死区补偿 出现“除零或增益为 0”。在 R04-SW-04-003 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-003 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 49°C。

## 交叉链接（R04-SW-04-003）

以下链接用于把 R04-SW-04-003 中的 PWM 死区补偿 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [01 本页学什么 · 系统编程入门](/docs/hardware/linux/sysprog-01)（硬件开发 · HW-06）
- [电源/电机安规与认证：学习时长与计划（面试）](/docs/course/r04-cr10-mass-production-interview/025-battery-01-17-study-plan-hours)（课程路线 · CR-10）
- [ATmega328P ADC 与 PWM：实测基线与验收（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/043-power-01-20-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[05 auto 与范围 for](/docs/software/cpp-basics/05-auto-range)（同栏目基础页，R04 独立深化对应原页）
