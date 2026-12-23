---
category: software
description: ADC 线性与噪声测试的PID 离散化与抗积分饱和：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/adc
- adc
- platform/c
- new
title: ADC 线性与噪声测试：PID 离散化与抗积分饱和（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：PID 离散化与抗积分饱和（对照）

> 本页速览：围绕 **ADC 线性与噪声测试** 的 **PID 离散化与抗积分饱和**，以记录号固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ADC 线性与噪声测试 · PID 离散化与抗积分饱和：对照结论与边界

 关注的不是孤立读数，而是 ADC 线性与噪声测试从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。面向 ADC 线性与噪声测试的 PID 离散化与抗积分饱和，不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PID_TIMER 读回与误差记录三类证据。

记录号中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。将主题电机与执行器与对照模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 电机与执行器）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 87.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 母线 12 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：PID 离散化与抗积分饱和与PWM_CCR

排查 ADC 线性与噪声测试的 PID 离散化与抗积分饱和时，首先核对环形缓冲索引越界与栈溢出的出现条件，而不是直接更换芯片或模块。若 ADC 线性与噪声测试的 PID 离散化与抗积分饱和只在带载时失败，会对比空载与 5 A 负载的 PID_TIMER 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、环形缓冲索引越界与栈溢出两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：ADC 线性与噪声测试的PID 离散化与抗积分饱和：数据手册口径

从误差预算看，将 ADC 线性与噪声测试的 PID 离散化与抗积分饱和分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 ADC 线性与噪声测试的 PID 离散化与抗积分饱和，把信号链拆成前端调理、PID_TIMER 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 ADC 线性与噪声测试的 PID 离散化与抗积分饱和因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ADC 线性与噪声测试的对照实现与代码

在对照实现中，把 ADC 线性与噪声测试的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入环形缓冲索引越界对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ADC 线性与噪声测试 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 100 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性与噪声测试 / PID 离散化与抗积分饱和
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、环形缓冲索引越界 与 栈溢出，再记录输入 12 V / 负载 5 A
echo "case= batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次对照验证中，ADC 线性与噪声测试出现“环形缓冲索引越界”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 46°C。

## 知识点 5：对照与取舍：ADC 线性与噪声测试的PID 离散化与抗积分饱和

在的对照表中，ADC 线性与噪声测试的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 C 语言嵌入式/主机双环境与相邻平台之间移植 ADC 线性与噪声测试时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_duty 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与环形缓冲索引越界处理不变。

## 知识点 6：ADC 线性与噪声测试的PID 离散化与抗积分饱和数据表与误差

在的对照实测卡里，ADC 线性与噪声测试的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ADC 线性与噪声测试的 PID 离散化与抗积分饱和做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA6/PWM_OUT 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：ADC 线性与噪声测试的PID 离散化与抗积分饱和

验收 ADC 线性与噪声测试时，至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、UART_RX_IRQn 计数、保护动作与温升五项。对 ADC 线性与噪声测试的 PID 离散化与抗积分饱和做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无环形缓冲索引越界。
- [ ] 用示波器/万用表实测的 10 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成对照边界测试：12 V 拉偏、5 A 负载、100°C 过温与栈溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 ADC 线性与噪声测试与 PID 离散化与抗积分饱和放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DW01A+FS8205A 保护板：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw03-battery-bms/101-battery-05-19-power-loop-emc)（硬件开发 · HW-03）
- [预测维护数据管道：寄存器/库函数配置（标定）](/docs/course/r04-cr08-edge-ai-analog-route/057-adc-03-06-reg-lib-config)（课程路线 · CR-08）
- [STC8H8K64U ADC 与 PWM：模拟输出与滤波缓冲（实战）](/docs/chips/r04-ch05-avr-8051-msp-analog/044-pwm-02-11-dac-buffer)（芯片专栏 · CH-05）

---

**上一篇**：[校准参数存储与 CRC：自动标定与 CI 回归（进阶）](./146-power-11-16-auto-cal-ci.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[两点线性校准：控制周期抖动与看门狗（边界与异常）](./148-adc-05-14-jitter-watchdog.md)
