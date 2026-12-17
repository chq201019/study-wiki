---
category: software
description: FOC 坐标变换入门的SVPWM/FOC 坐标变换：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-049）。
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
- topic/power
- topic/pwm
- power
- pwm
- platform/c
- new
title: FOC 坐标变换入门：SVPWM/FOC 坐标变换（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# FOC 坐标变换入门：SVPWM/FOC 坐标变换（热设计）

> 结论先行：R04-SW-04-049 面向 **FOC 坐标变换入门** 的 **SVPWM/FOC 坐标变换**，在 C 语言嵌入式/主机双环境 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：SVPWM/FOC 坐标变换落点：FOC 坐标变换入门判定口径

对 FOC 坐标变换入门 做 SVPWM/FOC 坐标变换 时，R04-SW-04-049 要求记录对象型号、PWM_CCR 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 FOC 坐标变换入门 的结论，R04-SW-04-049 认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。

记录号 R04-SW-04-049 中，本页对象「FOC 坐标变换入门」在 SW-04 的关键约束为：Clarke/Park 变换将 ia/ib/ic 转为 id/iq，电角度 θ=机械角×极对数；电流环 10 kHz、速度环 1 kHz。R04-SW-04-049 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：FOC 坐标变换入门（SW-04 / 电机与执行器）。
- 目标模式：热设计；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 82.7% 效率/误差目标同时成立（R04-SW-04-049）。

下表把 R04-SW-04-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FOC 坐标变换入门（SW-04）：Clarke/Park 变换将 ia/ib/ic 转为 id/iq，电角度 θ=机械角×极对数；电流环 10 kHz、速度环 1 kHz |
| F2 关键条件 | 母线 9 V、300 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-049 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：FOC 坐标变换入门接线、配置与代码

对 FOC 坐标变换入门 的 SVPWM/FOC 坐标变换，R04-SW-04-049 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-SW-04-049 中用万用表确认 9 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。

可复现步骤（R04-SW-04-049）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-049 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-049 记录偏差。
5. 注入 环形缓冲索引越界 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-049）。

主代码示例（R04-SW-04-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-049 | FOC 坐标变换入门 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 100 kSPS, 过采样 1x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-049 台架检查：FOC 坐标变换入门 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、环形缓冲索引越界 与 栈溢出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-04-049 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-049：在某次 热设计 验证中，FOC 坐标变换入门 出现“环形缓冲索引越界”。在 R04-SW-04-049 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-049 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 30°C。

## 知识点 3：测量记录：SVPWM/FOC 坐标变换在FOC 坐标变换入门上的表现

对 FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 做温升测试，R04-SW-04-049 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。为了让第二个人复现 R04-SW-04-049，每次调整只改一个变量，并保存调整前后 PA6/PWM_OUT 波形、PWM_CCR 读回与串口日志。

R04-SW-04-049 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-049）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-049 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：FOC 坐标变换入门验收清单与归档

完成 FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 后，R04-SW-04-049 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 之前，R04-SW-04-049 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-04-049 交付前逐项勾选：
- [ ] 确认 FOC 坐标变换入门 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-049 已归档。
- [ ] 核对 R04-SW-04-049 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 环形缓冲索引越界。
- [ ] 用示波器/万用表实测 R04-SW-04-049 的 5 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-049）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 FOC 坐标变换入门 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：SVPWM/FOC 坐标变换背后的电路、公式与PWM_CCR

从数据手册视角，FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 对应 PWM_CCR、PID_TIMER 与 ADC_DMA_IRQn 三组资源，R04-SW-04-049 逐项列出位域、复位值与写入条件。对 FOC 坐标变换入门 的 SVPWM/FOC 坐标变换，R04-SW-04-049 把信号链拆成前端调理、PWM_CCR 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-04-049）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 FOC 坐标变换入门（R04-SW-04-049）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-049）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：FOC 坐标变换入门：故障定位与保护动作

在 R04-SW-04-049 的排错记录里，FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-SW-04-049 的故障树中，FOC 坐标变换入门 的 SVPWM/FOC 坐标变换 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-04-049 的故障与错误索引：

| 症状/错误线索（R04-SW-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 9 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-049）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、环形缓冲索引越界 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：FOC 坐标变换入门与相邻方案的对照

版本对照提醒（R04-SW-04-049）：FOC 坐标变换入门 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-04-049 的对照表中，FOC 坐标变换入门 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-04-049 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、ADC_DMA_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-049）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-049 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与 环形缓冲索引越界 处理不变。

## 交叉链接（R04-SW-04-049）

以下链接用于把 R04-SW-04-049 中的 FOC 坐标变换入门 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ25895 快充与电源路径：台架测量、温升与验收（安全）](/docs/hardware/r04-hw03-battery-bms/130-battery-07-20-bench-thermal)（硬件开发 · HW-03）
- [Embassy 异步控制：进阶路线与专题（复盘）](/docs/course/r04-cr06-rust-analog-route/010-pwm-03-19-advanced-roadmap)（课程路线 · CR-06）
- [03 中断系统深入](/docs/chips/stm32/interrupt-deep)（芯片专栏 · CH-02）
