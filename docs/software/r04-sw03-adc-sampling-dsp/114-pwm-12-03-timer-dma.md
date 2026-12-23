---
category: software
description: ADC 线性与噪声测试的采样触发、定时器与 DMA：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: ADC 线性与噪声测试：采样触发、定时器与 DMA（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：采样触发、定时器与 DMA（安全）

> 适用边界：讨论 ADC 线性与噪声测试的采样触发、定时器与 DMA，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ADC 线性与噪声测试的安全结论与采样触发、定时器与 DMA前提

面向 ADC 线性与噪声测试的采样触发、定时器与 DMA，不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PWM_CCR 读回与误差记录三类证据。把 ADC 线性与噪声测试用于安全场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。将主题 PWM 与定时与安全模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / PWM 与定时）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 93.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | PID 积分饱和；环形缓冲索引越界 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC 线性与噪声测试的安全实现与代码

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。接线前在中用万用表确认 12 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ADC 线性与噪声测试 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 10 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性与噪声测试 / 采样触发、定时器与 DMA
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、PID 积分饱和 与 环形缓冲索引越界，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次安全验证中，ADC 线性与噪声测试出现“PID 积分饱和”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 3：从FAULT_IRQn查ADC 线性与噪声测试的采样触发、定时器与 DMA异常

在的故障树中，ADC 线性与噪声测试的采样触发、定时器与 DMA 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 ADC 线性与噪声测试的异常，按“供电 12 V→共地→参考/引脚复用→PWM_CCR 配置→FAULT_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 12 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PID 积分饱和与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 4：ADC 线性与噪声测试的安全台架与判据

测量 ADC 线性与噪声测试的采样触发、定时器与 DMA 时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ADC 线性与噪声测试的采样触发、定时器与 DMA 做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PID 积分饱和 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：采样触发、定时器与 DMA选型：ADC 线性与噪声测试的替代与边界

与纯软件滤波相比，指出 ADC 线性与噪声测试的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。若把 ADC 线性与噪声测试迁移到其他平台，要求复用同一组 5.0 V/25 kHz 用例，比较 PA6/PWM_OUT 时序与 PID 积分饱和处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、FAULT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 pwm_set_duty 行为与 PID 积分饱和处理不变。

## 知识点 6：公式与事实：ADC 线性与噪声测试的采样触发、定时器与 DMA

 用公式把 ADC 线性与噪声测试的采样触发、定时器与 DMA 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。在安全场景，还把 ADC 线性与噪声测试的采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 93.9%，温升 17°C 会改变基准与采样电阻。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 ADC 线性与噪声测试的采样触发、定时器与 DMA 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ADC 线性与噪声测试验收清单与归档

完成 ADC 线性与噪声测试的采样触发、定时器与 DMA 后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 ADC 线性与噪声测试涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 25 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成安全边界测试：12 V 拉偏、1 A 负载、105°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 ADC 线性与噪声测试与采样触发、定时器与 DMA 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护与理想二极管：H 桥/MOSFET 与死区（面试）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-043)（硬件开发 · HW-02）
- [锂电安全与充电实验：案例拆解与对照（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-160)（课程路线 · CR-01）
- [ESP32 ADC1/ADC2 与 DAC：定时器与互补 PWM（进阶）](/docs/chips/r04-ch02-esp-analog/048-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-02）

---

**上一篇**：[ADC 线性与噪声测试：编码器测速与位置解算（量产）](./113-motor-12-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[校准参数存储与 CRC：PID 离散化与抗积分饱和（验收）](./115-motor-11-07-pid-antiwindup.md)
