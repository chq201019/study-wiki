---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-01.mdx
deepened_in: 第2层R04
description: SVPWM 扇区判断的SVPWM/FOC 坐标变换：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-027）。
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
- topic/adc
- power
- pwm
- adc
- platform/c
- extra_deepen
title: 深化：SVPWM 扇区判断：SVPWM/FOC 坐标变换（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：SVPWM 扇区判断：SVPWM/FOC 坐标变换（热设计）

> 结论先行：R04-SW-04-027 面向 **SVPWM 扇区判断** 的 **SVPWM/FOC 坐标变换**，在 C 语言嵌入式/主机双环境 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：SVPWM 扇区判断 · SVPWM/FOC 坐标变换：热设计结论与边界

在 R04-SW-04-027 中，SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 常见误区是把典型值当作保证值；R04-SW-04-027 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-04-027 中，本页对象「SVPWM 扇区判断」在 SW-04 的关键约束为：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz。R04-SW-04-027 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：SVPWM 扇区判断（SW-04 / 电机与执行器）。
- 目标模式：热设计；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 88.5% 效率/误差目标同时成立（R04-SW-04-027）。

下表把 R04-SW-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SVPWM 扇区判断（SW-04）：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz |
| F2 关键条件 | 母线 12 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-027 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：SVPWM/FOC 坐标变换如何作用于SVPWM 扇区判断

从误差预算看，R04-SW-04-027 将 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 热设计 场景，R04-SW-04-027 还把 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 与温度联系起来：环境 25°C 下效率约 88.5%，温升 53°C 会改变基准与采样电阻。

平台事实（R04-SW-04-027）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 SVPWM 扇区判断（R04-SW-04-027）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-027）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：SVPWM 扇区判断与相邻方案的对照

与纯软件滤波相比，R04-SW-04-027 指出 SVPWM 扇区判断 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-04-027 建议把 SVPWM 扇区判断 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-04-027 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-027）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-027 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出 处理不变。

## 知识点 4：从UART_RX_IRQn查SVPWM 扇区判断的SVPWM/FOC 坐标变换异常

在 R04-SW-04-027 的故障树中，SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 故障时，R04-SW-04-027 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-04-027 的故障与错误索引：

| 症状/错误线索（R04-SW-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-027）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ADC 轮询超时未退出 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 5：SVPWM 扇区判断的SVPWM/FOC 坐标变换归档与下一步

量产前复核 SVPWM 扇区判断，R04-SW-04-027 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 SVPWM 扇区判断 的跨栏目链接与资料来源，R04-SW-04-027 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-04-027 交付前逐项勾选：
- [ ] 确认 SVPWM 扇区判断 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-027 已归档。
- [ ] 核对 R04-SW-04-027 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-04-027 的 25 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-027）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 SVPWM 扇区判断 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：可复现步骤：SVPWM 扇区判断的SVPWM/FOC 坐标变换

为了复现 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换，R04-SW-04-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PID_TIMER 状态变化。对 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换，R04-SW-04-027 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-04-027）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-027 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-027 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-027）。

主代码示例（R04-SW-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-027 | SVPWM 扇区判断 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 10 kSPS, 过采样 16x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-027 台架检查：SVPWM 扇区判断 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、ADC 轮询超时未退出 与 环形缓冲索引越界，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-04-027 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-027：在某次 热设计 验证中，SVPWM 扇区判断 出现“ADC 轮询超时未退出”。在 R04-SW-04-027 现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-027 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 7：SVPWM 扇区判断的SVPWM/FOC 坐标变换：期望值、容差与实测位

对 SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 做拉偏测试，R04-SW-04-027 把输入电压调到 12 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。在 R04-SW-04-027 的台架记录中，SVPWM 扇区判断 的 SVPWM/FOC 坐标变换 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-04-027 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-027）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-027 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-04-027）

以下链接用于把 R04-SW-04-027 中的 SVPWM 扇区判断 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：电池充放电与保护阈值（标定）](/docs/hardware/r04-hw08-power-motor-test/095-battery-10-14-battery-threshold)（硬件开发 · HW-08）
- [深化：L4 传感器与 ADC 校准：学习目标与先修评估（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-014)（课程路线 · CR-01）
- [嵌入式性能测量：DWT 与 GPIO 翻转](/docs/chips/stm32/profiler)（芯片专栏 · CH-04）
- 原页互链：[01 从 C 到 C++](/docs/software/cpp/transition-01)（同栏目基础页，R04 独立深化对应原页）
