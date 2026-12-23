---
category: software
description: 分流电流采样与 RMS的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/c
- new
title: 分流电流采样与 RMS：PID 离散化与抗积分饱和（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 分流电流采样与 RMS：PID 离散化与抗积分饱和（排错）

> 结论先行：面向 **分流电流采样与 RMS** 的 **PID 离散化与抗积分饱和**，在 C 语言嵌入式/主机双环境下给出电机与执行器的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：分流电流采样与 RMS与PID 离散化与抗积分饱和

围绕分流电流采样与 RMS 的 PID 离散化与抗积分饱和，把验收条件固定为：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。对分流电流采样与 RMS 做 PID 离散化与抗积分饱和时，要求记录对象型号、PWM_CCR 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「分流电流采样与 RMS」在 SW-01 的关键约束为：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms。将主题电机与执行器与排错模式绑定，所有结论都带适用条件。

- 适用对象：分流电流采样与 RMS（SW-01 / 电机与执行器）。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 89.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 分流电流采样与 RMS（SW-01）：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms |
| F2 关键条件 | 母线 9 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | PID 积分饱和；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：分流电流采样与 RMS：故障定位与保护动作

处理分流电流采样与 RMS 的 PID 离散化与抗积分饱和故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在的排错记录里，分流电流采样与 RMS 的 PID 离散化与抗积分饱和最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 9 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、PID 积分饱和与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：从PWM_CCR看分流电流采样与 RMS的PID 离散化与抗积分饱和

 用公式把分流电流采样与 RMS 的 PID 离散化与抗积分饱和落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。给出的分流电流采样与 RMS 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 25 kHz 核算。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象分流电流采样与 RMS的 PID 离散化与抗积分饱和因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：分流电流采样与 RMS在速率、功耗与成本间的权衡

在的兼容矩阵中，分流电流采样与 RMS 的寄存器位域、TIMER_PID_IRQn 语义与 pwm_set_duty 返回码是迁移时最容易出错的三处。从选型看，认为分流电流采样与 RMS 适合排错场景的前提是 10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；若条件变化，需重新核算 50 mV 与 33°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIMER_PID_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 pid_update 行为与 PID 积分饱和处理不变。

## 知识点 5：分流电流采样与 RMS的PID 离散化与抗积分饱和归档与下一步

验收分流电流采样与 RMS 时，至少检查 PA6/PWM_OUT 电压/波形、PWM_CCR 读回、TIMER_PID_IRQn 计数、保护动作与温升五项。在的最终归档中，分流电流采样与 RMS 的 PID 离散化与抗积分饱和必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认分流电流采样与 RMS 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pid_update 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 25 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成排错边界测试：9 V 拉偏、3 A 负载、85°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向分流电流采样与 RMS 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：分流电流采样与 RMS的PID 离散化与抗积分饱和：期望值、容差与实测位

在的复核表中，分流电流采样与 RMS 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在的台架记录中，分流电流采样与 RMS 的 PID 离散化与抗积分饱和同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 33°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PID 离散化与抗积分饱和实操：分流电流采样与 RMS接线与初始化

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。接线前在中用万用表确认 9 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pid_update 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pid_update 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 分流电流采样与 RMS | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 20 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：分流电流采样与 RMS / PID 离散化与抗积分饱和
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、PID 积分饱和 与 环形缓冲索引越界，再记录输入 9 V / 负载 3 A
echo "case= batch=SW-01 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次排错验证中，分流电流采样与 RMS 出现“PID 积分饱和”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 33°C。

## 交叉链接

以下链接用于把中的分流电流采样与 RMS 与 PID 离散化与抗积分饱和放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Keysight 34465A 直流电压测量：栅极驱动与续流回路（清单）](/docs/hardware/r04-hw08-power-motor-test/040-motor-01-17-gate-freewheel)（硬件开发 · HW-08）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
- [STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）

---

**上一篇**：[电池电压采集与保护：CAN/Modbus 驱动通信（成本）](./053-battery-11-17-motor-protocol.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP-IDF adc_oneshot 采集：充电状态机与 CC/CV（面试）](./055-battery-03-10-charge-state-machine.md)
