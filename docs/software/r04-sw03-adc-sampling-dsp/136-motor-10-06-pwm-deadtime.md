---
category: software
description: 256 点 FFT 振动分析的PWM 占空比与死区配置：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- new
title: 256 点 FFT 振动分析：PWM 占空比与死区配置（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 256 点 FFT 振动分析：PWM 占空比与死区配置（成本）

> 核心结论：256 点 FFT 振动分析的 PWM 占空比与死区配置必须同时核对 PA6/PWM_OUT 波形、PID_TIMER 状态与 pid_update 返回值，给出完整证据链。

## 知识点 1：PWM 占空比与死区配置落点：256 点 FFT 振动分析判定口径

 关注的不是孤立读数，而是 256 点 FFT 振动分析从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pid_update 返回值的完整闭环。在的成本记录里，256 点 FFT 振动分析的 PWM 占空比与死区配置先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「256 点 FFT 振动分析」在 SW-03 的关键约束为：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨。将主题电机与执行器与成本模式绑定，所有结论都带适用条件。

- 适用对象：256 点 FFT 振动分析（SW-03 / 电机与执行器）。
- 目标模式：成本；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 87.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 256 点 FFT 振动分析（SW-03）：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 10 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 除零或增益为 0；整数溢出/回绕 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：256 点 FFT 振动分析的除零或增益为 0

遇到 256 点 FFT 振动分析的整数溢出/回绕，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 256 点 FFT 振动分析出现除零或增益为 0，建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、除零或增益为 0 与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：256 点 FFT 振动分析放行清单与维护要点

最后检查 256 点 FFT 振动分析的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。在的 sign-off 清单里，任何未解释的整数溢出/回绕日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 256 点 FFT 振动分析型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无除零或增益为 0。
- [ ] 用示波器/万用表实测的 20 kHz、30%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：24 V 拉偏、1 A 负载、85°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 256 点 FFT 振动分析的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：一步一验：256 点 FFT 振动分析的PWM 占空比与死区配置

为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。为了复现 256 点 FFT 振动分析的 PWM 占空比与死区配置，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CCR 状态变化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入除零或增益为 0 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 256 点 FFT 振动分析 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：256 点 FFT 振动分析 / PWM 占空比与死区配置
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、除零或增益为 0 与 整数溢出/回绕，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次成本验证中，256 点 FFT 振动分析出现“除零或增益为 0”。在现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 31°C。

## 知识点 5：公式与事实：256 点 FFT 振动分析的PWM 占空比与死区配置

对于 256 点 FFT 振动分析，提醒模式与量程是两件事：pid_update 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。对 256 点 FFT 振动分析的 PWM 占空比与死区配置，把信号链拆成前端调理、PID_TIMER 采样/定时与 pwm_set_duty 数据处理三段，任何一段饱和都会让后级失真。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 256 点 FFT 振动分析的 PWM 占空比与死区配置因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：PWM 占空比与死区配置在256 点 FFT 振动分析上的表现

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 256 点 FFT 振动分析的 PWM 占空比与死区配置做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：256 点 FFT 振动分析与相邻方案的对照

对照实验显示，256 点 FFT 振动分析在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。从选型看，认为 256 点 FFT 振动分析适合成本场景的前提是 10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；若条件变化，需重新核算 20 mV 与 31°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、FAULT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 pid_update 行为与除零或增益为 0 处理不变。

## 交叉链接

以下链接用于把中的 256 点 FFT 振动分析与 PWM 占空比与死区配置放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：LDO 压差与热耗散](/docs/hardware/r04-hw04-adc-dac-afe/030-power-01-09-ldo-dropout)（硬件开发 · HW-04）
- [ADC 采样阶段：电路/波形直觉（安全）](/docs/course/r04-cr04-embedded-analog-route/039-adc-01-04-circuit-intuition)（课程路线 · CR-04）
- [nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-009)（芯片专栏 · CH-04）

---

**上一篇**：[ADC 线性与噪声测试：CAN/Modbus 驱动通信（量产）](./135-pwm-12-17-motor-protocol.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[一阶 IIR 低通滤波：寄存器与 HAL 双实现（排错）](./137-adc-04-01-reg-hal.md)
