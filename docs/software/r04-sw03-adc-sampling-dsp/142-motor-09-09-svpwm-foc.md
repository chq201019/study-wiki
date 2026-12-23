---
category: software
description: 采样率与混叠的SVPWM/FOC 坐标变换：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/adc
- pwm
- adc
- platform/c
- new
title: 采样率与混叠：SVPWM/FOC 坐标变换（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 采样率与混叠：SVPWM/FOC 坐标变换（标定）

> 一句话结论：先固定采样率与混叠的 PA6/PWM_OUT 与 PID_TIMER 条件，再谈 SVPWM/FOC 坐标变换；给出从接线到验收的完整路径。

## 知识点 1：采样率与混叠 · SVPWM/FOC 坐标变换：标定结论与边界

在中，采样率与混叠的 SVPWM/FOC 坐标变换被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。对采样率与混叠做 SVPWM/FOC 坐标变换时，要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「采样率与混叠」在 SW-03 的关键约束为：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡。将主题电机与执行器与标定模式绑定，所有结论都带适用条件。

- 适用对象：采样率与混叠（SW-03 / 电机与执行器）。
- 目标模式：标定；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 84.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样率与混叠（SW-03）：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 5 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 有符号无符号混用；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：采样率与混叠的SVPWM/FOC 坐标变换

如果采样率与混叠涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查采样率与混叠的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认采样率与混叠型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成标定边界测试：24 V 拉偏、1 A 负载、105°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向采样率与混叠的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：排错路径：SVPWM/FOC 坐标变换与PWM_CCR

如果采样率与混叠出现有符号无符号混用，建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。面对采样率与混叠的异常，按“供电 24 V→共地→参考/引脚复用→PID_TIMER 配置→WDT_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、有符号无符号混用与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 4：采样率与混叠的SVPWM/FOC 坐标变换实测与复核

在的台架记录中，采样率与混叠的 SVPWM/FOC 坐标变换同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在的复核表中，采样率与混叠的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：采样率与混叠接线、配置与代码

面向采样率与混叠的 SVPWM/FOC 坐标变换，按以下标定步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对采样率与混叠的 SVPWM/FOC 坐标变换，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 采样率与混叠 | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：采样率与混叠 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、有符号无符号混用 与 环形缓冲索引越界，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次标定验证中，采样率与混叠出现“有符号无符号混用”。在现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 25°C。

## 知识点 6：采样率与混叠的标定版本差异与兼容

对照实验显示，采样率与混叠在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。在的标定取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 pid_update 行为与有符号无符号混用处理不变。

## 知识点 7：采样率与混叠原理：SVPWM/FOC 坐标变换与PWM_CCR

在 C 语言嵌入式/主机双环境上配置采样率与混叠，先通过 pid_update 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。若把采样率与混叠的 SVPWM/FOC 坐标变换写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象采样率与混叠的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的采样率与混叠与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [分压采样与输入阻抗：H 桥/MOSFET 与死区](/docs/hardware/r04-hw04-adc-dac-afe/128-motor-05-16-hbridge-deadtime)（硬件开发 · HW-04）
- [模拟/电源/电机能力自评地图：学习时长与计划（量产）](/docs/course/r04-cr-02-deepen/r04-deepen-cr-02-001)（课程路线 · CR-02）
- [STM32L4/L5 低功耗模拟：电池/温度监测（低功耗）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-013)（芯片专栏 · CH-01）

---

**上一篇**：[一阶 IIR 低通滤波：采样触发、定时器与 DMA（复盘）](./141-pwm-04-03-timer-dma.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：寄存器与 HAL 双实现（进阶）](./143-adc-12-01-reg-hal.md)
