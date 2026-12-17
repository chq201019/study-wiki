---
category: software
description: 电机日志与 CSV 导出的CAN/Modbus 驱动通信：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-067）。
round: R04
sources:
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- software
- sw-09
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- new
title: 电机日志与 CSV 导出：CAN/Modbus 驱动通信（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电机日志与 CSV 导出：CAN/Modbus 驱动通信（验收）

> 一句话结论：先固定 电机日志与 CSV 导出 的 PA6/PWM_OUT 与 PID_TIMER 条件，再谈 CAN/Modbus 驱动通信；R04-SW-09-067 给出从接线到验收的完整路径。

## 知识点 1：电机日志与 CSV 导出：验收场景下的CAN/Modbus 驱动通信结论

围绕 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信，R04-SW-09-067 把验收条件固定为：1 kHz 记录时间戳、目标/实际转速、电流、PWM、温度 6 列，每分钟 360 KB；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。在 R04-SW-09-067 中，电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-09-067 中，本页对象「电机日志与 CSV 导出」在 SW-09 的关键约束为：1 kHz 记录时间戳、目标/实际转速、电流、PWM、温度 6 列，每分钟 360 KB；按天切分 CSV 并计算均值/峰值。R04-SW-09-067 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：电机日志与 CSV 导出（SW-09 / 电机与执行器）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 84.7% 效率/误差目标同时成立（R04-SW-09-067）。

下表把 R04-SW-09-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机日志与 CSV 导出（SW-09）：1 kHz 记录时间戳、目标/实际转速、电流、PWM、温度 6 列，每分钟 360 KB；按天切分 CSV 并计算均值/峰值 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 有符号无符号混用；除零或增益为 0 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-09-067 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电机日志与 CSV 导出的CAN/Modbus 驱动通信边界与恢复

如果 电机日志与 CSV 导出 出现 有符号无符号混用，R04-SW-09-067 建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。若 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 只在带载时失败，R04-SW-09-067 会对比空载与 3 A 负载的 PID_TIMER 读回、波形和温升差异。

R04-SW-09-067 的故障与错误索引：

| 症状/错误线索（R04-SW-09-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-067）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、有符号无符号混用 与 除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：从PID_TIMER到pwm_set_duty：电机日志与 CSV 导出配置

为了复现 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信，R04-SW-09-067 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CCR 状态变化。代码层面按 C 语言嵌入式/主机双环境 的 pwm_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-09-067）。

可复现步骤（R04-SW-09-067）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-09-067 的 SW-09 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-09-067 记录偏差。
5. 注入 有符号无符号混用 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-067）。

主代码示例（R04-SW-09-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-09-067 | 电机日志与 CSV 导出 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 100 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-09-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-067 台架检查：电机日志与 CSV 导出 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、有符号无符号混用 与 除零或增益为 0，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-09-067 batch=SW-09 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-09-067：在某次 验收 验证中，电机日志与 CSV 导出 出现“有符号无符号混用”。在 R04-SW-09-067 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-09-067 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 32°C。

## 知识点 4：对照与取舍：电机日志与 CSV 导出的CAN/Modbus 驱动通信

版本对照提醒（R04-SW-09-067）：电机日志与 CSV 导出 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-09-067 比较 PID_TIMER、pwm_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-09-067 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、TIMER_PID_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-067）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-09-067 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与 有符号无符号混用 处理不变。

## 知识点 5：交付前检查：电机日志与 CSV 导出的CAN/Modbus 驱动通信

在 R04-SW-09-067 的 sign-off 清单里，任何未解释的 除零或增益为 0 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 后，R04-SW-09-067 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-09-067 交付前逐项勾选：
- [ ] 确认 电机日志与 CSV 导出 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-09-067 已归档。
- [ ] 核对 R04-SW-09-067 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 有符号无符号混用。
- [ ] 用示波器/万用表实测 R04-SW-09-067 的 5 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 除零或增益为 0 注入。
- [ ] 保存 R04-SW-09-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-067）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 电机日志与 CSV 导出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：电机日志与 CSV 导出原理：CAN/Modbus 驱动通信与PWM_CCR

对 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信，R04-SW-09-067 把信号链拆成前端调理、PID_TIMER 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 对应 PID_TIMER、PWM_CCR 与 TIMER_PID_IRQn 三组资源，R04-SW-09-067 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-09-067）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 电机日志与 CSV 导出（R04-SW-09-067）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-09-067）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电机日志与 CSV 导出的CAN/Modbus 驱动通信数据表与误差

对 电机日志与 CSV 导出 的效率测试，R04-SW-09-067 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/3 A 时，目标效率不低于 84.7%。对 电机日志与 CSV 导出 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-09-067 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-09-067 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-067）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-067 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-09-067 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-09-067）

以下链接用于把 R04-SW-09-067 中的 电机日志与 CSV 导出 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TMC2209 静音步进驱动：台架测量、温升与验收（面试）](/docs/hardware/r04-hw05-motor-actuator/067-motor-06-20-bench-thermal)（硬件开发 · HW-05）
- [PWM 与电机驱动阶段：分步实验与接线（低功耗）](/docs/course/r04-cr04-embedded-analog-route/076-motor-03-05-lab-wiring)（课程路线 · CR-04）
- [ESP32-S3 ADC 与 LEDC/MCPWM：稳压器/PMIC 配置（安全）](/docs/chips/r04-ch02-esp-analog/035-motor-02-13-regulator-pmic)（芯片专栏 · CH-02）
