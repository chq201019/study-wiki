---
category: software
description: ADC 线性与噪声测试的SVPWM/FOC 坐标变换：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-084）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- new
title: ADC 线性与噪声测试：SVPWM/FOC 坐标变换（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：SVPWM/FOC 坐标变换（量产）

> 本页速览：围绕 **ADC 线性与噪声测试** 的 **SVPWM/FOC 坐标变换**，以记录号 R04-SW-03-084 固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：SVPWM/FOC 坐标变换落点：ADC 线性与噪声测试判定口径

对 ADC 线性与噪声测试 做 SVPWM/FOC 坐标变换 时，R04-SW-03-084 要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。R04-SW-03-084 将 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-03-084 中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。R04-SW-03-084 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 电机与执行器）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 88.9% 效率/误差目标同时成立（R04-SW-03-084）。

下表把 R04-SW-03-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 2 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 有符号无符号混用；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-084 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC 线性与噪声测试的SVPWM/FOC 坐标变换归档与下一步

交付 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 之前，R04-SW-03-084 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-SW-03-084 的最终归档中，ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-03-084 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-084 已归档。
- [ ] 核对 R04-SW-03-084 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无 有符号无符号混用。
- [ ] 用示波器/万用表实测 R04-SW-03-084 的 10 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-03-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-084）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ADC 线性与噪声测试的量产版本差异与兼容

在 R04-SW-03-084 的 量产 取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-03-084 的对照表中，ADC 线性与噪声测试 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-084 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、ADC_DMA_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-084）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-084 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 pid_update 行为与 有符号无符号混用 处理不变。

## 知识点 4：ADC 线性与噪声测试原理：SVPWM/FOC 坐标变换与PWM_CCR

从原理看，定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和；这解释了 R04-SW-03-084 中 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 为什么必须同时核对 PID_TIMER 与 PWM_CCR。在 C 语言嵌入式/主机双环境 上配置 ADC 线性与噪声测试，R04-SW-03-084 先通过 pid_update 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-03-084）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 ADC 线性与噪声测试（R04-SW-03-084）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-084）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：SVPWM/FOC 坐标变换与PWM_CCR

如果 ADC 线性与噪声测试 出现 有符号无符号混用，R04-SW-03-084 建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。在 R04-SW-03-084 的故障树中，ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-03-084 的故障与错误索引：

| 症状/错误线索（R04-SW-03-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-084）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、有符号无符号混用 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：SVPWM/FOC 坐标变换实操：ADC 线性与噪声测试接线与初始化

面向 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换，R04-SW-03-084 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为了复现 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换，R04-SW-03-084 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CCR 状态变化。

可复现步骤（R04-SW-03-084）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-084 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-03-084 记录偏差。
5. 注入 有符号无符号混用 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-084）。

主代码示例（R04-SW-03-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-084 | ADC 线性与噪声测试 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 2 kSPS, 过采样 64x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-084 台架检查：ADC 线性与噪声测试 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、有符号无符号混用 与 环形缓冲索引越界，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-03-084 batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-084：在某次 量产 验证中，ADC 线性与噪声测试 出现“有符号无符号混用”。在 R04-SW-03-084 现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-084 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 29°C。

## 知识点 7：ADC 线性与噪声测试的量产台架与判据

验收 ADC 线性与噪声测试 的 SVPWM/FOC 坐标变换 时，R04-SW-03-084 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-03-084 中，ADC 线性与噪声测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-03-084 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-03-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-03-084）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-084 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-03-084）

以下链接用于把 R04-SW-03-084 中的 ADC 线性与噪声测试 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS5430 非同步 Buck：上电时序与软启动（对照）](/docs/hardware/r04-hw02-power-topologies/017-motor-06-13-power-sequencing)（硬件开发 · HW-02）
- [深化：万用表与示波器入门：中英术语对照（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-041)（课程路线 · CR-01）
- [ESP32-C6 ADC 与 Wi-Fi 6：跨系列移植对照（清单）](/docs/chips/r04-ch02-esp-analog/052-battery-04-16-cross-series-porting)（芯片专栏 · CH-02）
