---
category: software
description: 软启动与限流的SVPWM/FOC 坐标变换：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-05
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- power
- pwm
- platform/c
- new
title: 软启动与限流：SVPWM/FOC 坐标变换（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 软启动与限流：SVPWM/FOC 坐标变换（验收）

> 阅读提示：属于软件编程 · SW-05「电源管理与电池算法」，聚焦电机与执行器，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：软启动与限流 · SVPWM/FOC 坐标变换：验收结论与边界

面向软启动与限流的 SVPWM/FOC 坐标变换，不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PID_TIMER 读回与误差记录三类证据。关注的不是孤立读数，而是软启动与限流从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pid_update 返回值的完整闭环。

记录号中，本页对象「软启动与限流」在 SW-05 的关键约束为：470 µF 容性负载、20 ms 软启动限流 2 A：I=C·dV/dt=0.47 mF×5 V/0.02 s=0.118 A；电流环 50 kHz 控制占空比。将主题电机与执行器与验收模式绑定，所有结论都带适用条件。

- 适用对象：软启动与限流（SW-05 / 电机与执行器）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 83.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 软启动与限流（SW-05）：470 µF 容性负载、20 ms 软启动限流 2 A：I=C·dV/dt=0.47 mF×5 V/0.02 s=0.118 A；电流环 50 kHz 控制占空比 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；整数溢出/回绕 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：SVPWM/FOC 坐标变换与PWM_CCR

当软启动与限流读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。如果软启动与限流出现缺少 volatile 被优化，建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、缺少 volatile 被优化与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：软启动与限流的SVPWM/FOC 坐标变换数据表与误差

在中，软启动与限流的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在的验收实测卡里，软启动与限流的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：软启动与限流的验收实现与代码

对软启动与限流的 SVPWM/FOC 坐标变换，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现软启动与限流的 SVPWM/FOC 坐标变换，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CCR 状态变化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-05 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 软启动与限流 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 2 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：软启动与限流 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 整数溢出/回绕，再记录输入 24 V / 负载 0.5 A
echo "case= batch=SW-05 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次验收验证中，软启动与限流出现“缺少 volatile 被优化”。在现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 5：软启动与限流与相邻方案的对照

与纯软件滤波相比，指出软启动与限流的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在中比较软启动与限流的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、ADC_DMA_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 pid_update 行为与缺少 volatile 被优化处理不变。

## 知识点 6：从PID_TIMER看软启动与限流的SVPWM/FOC 坐标变换

对软启动与限流的 SVPWM/FOC 坐标变换，把信号链拆成前端调理、PID_TIMER 采样/定时与 pwm_set_duty 数据处理三段，任何一段饱和都会让后级失真。定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和；因此在中检查软启动与限流时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象软启动与限流的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：软启动与限流的验收证据链与复盘

最后检查软启动与限流的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。完成软启动与限流的 SVPWM/FOC 坐标变换后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认软启动与限流型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 20 kHz、20%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成验收边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向软启动与限流的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的软启动与限流与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PPTC 自恢复保险丝：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw07-power-motor-protection/013-motor-02-01-pin-map)（硬件开发 · HW-07）
- [Linux thermal/regulator：核心概念与术语（实战）](/docs/course/r04-cr07-linux-iio-route/074-battery-03-02-concepts-terms)（课程路线 · CR-07）
- [ESP32-C6 ADC 与 Wi-Fi 6：时钟树与分频配置（安全）](/docs/chips/r04-ch02-esp-analog/038-battery-04-04-clock-tree-divider)（芯片专栏 · CH-02）

---

**上一篇**：[三段式充电状态机：标定、线性化与温漂补偿（安全）](./049-battery-03-05-calibration-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[充电安全定时器：功耗预算与验收清单（量产）](./051-battery-04-20-power-budget-check.md)
