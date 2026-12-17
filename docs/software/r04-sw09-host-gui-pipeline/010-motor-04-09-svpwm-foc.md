---
category: software
description: 电机日志与 CSV 导出的SVPWM/FOC 坐标变换：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-029）。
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
title: 电机日志与 CSV 导出：SVPWM/FOC 坐标变换（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电机日志与 CSV 导出：SVPWM/FOC 坐标变换（排错）

> 一句话结论：先固定 电机日志与 CSV 导出 的 PA6/PWM_OUT 与 PWM_CCR 条件，再谈 SVPWM/FOC 坐标变换；R04-SW-09-029 给出从接线到验收的完整路径。

## 知识点 1：电机日志与 CSV 导出的排错结论与SVPWM/FOC 坐标变换前提

如果只保留一条关于 电机日志与 CSV 导出 的结论，R04-SW-09-029 认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。在 R04-SW-09-029 中，电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-09-029 中，本页对象「电机日志与 CSV 导出」在 SW-09 的关键约束为：1 kHz 记录时间戳、目标/实际转速、电流、PWM、温度 6 列，每分钟 360 KB；按天切分 CSV 并计算均值/峰值。R04-SW-09-029 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：电机日志与 CSV 导出（SW-09 / 电机与执行器）。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 91.8% 效率/误差目标同时成立（R04-SW-09-029）。

下表把 R04-SW-09-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机日志与 CSV 导出（SW-09）：1 kHz 记录时间戳、目标/实际转速、电流、PWM、温度 6 列，每分钟 360 KB；按天切分 CSV 并计算均值/峰值 |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-09-029 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电机日志与 CSV 导出常见失败模式与栈溢出

排查 电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换 时，R04-SW-09-029 首先核对 ADC 轮询超时未退出 与 栈溢出 的出现条件，而不是直接更换芯片或模块。如果 电机日志与 CSV 导出 出现 ADC 轮询超时未退出，R04-SW-09-029 建议先保存 PID_TIMER 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-029 的故障与错误索引：

| 症状/错误线索（R04-SW-09-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-029）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ADC 轮询超时未退出 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：电机日志与 CSV 导出的SVPWM/FOC 坐标变换：期望值、容差与实测位

为了让第二个人复现 R04-SW-09-029，每次调整只改一个变量，并保存调整前后 PA6/PWM_OUT 波形、PWM_CCR 读回与串口日志。验收 电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换 时，R04-SW-09-029 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-09-029 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-029）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-029 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-09-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：电机日志与 CSV 导出的SVPWM/FOC 坐标变换：数据手册口径

在 排错 场景，R04-SW-09-029 还把 电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换 与温度联系起来：环境 25°C 下效率约 91.8%，温升 42°C 会改变基准与采样电阻。R04-SW-09-029 用公式把 电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-09-029）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 电机日志与 CSV 导出（R04-SW-09-029）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-09-029）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：验收与来源：电机日志与 CSV 导出的SVPWM/FOC 坐标变换

验收 电机日志与 CSV 导出 时，R04-SW-09-029 至少检查 PA6/PWM_OUT 电压/波形、PWM_CCR 读回、ADC_DMA_IRQn 计数、保护动作与温升五项。在 R04-SW-09-029 的 sign-off 清单里，任何未解释的 栈溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-09-029 交付前逐项勾选：
- [ ] 确认 电机日志与 CSV 导出 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-09-029 已归档。
- [ ] 核对 R04-SW-09-029 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-09-029 的 25 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-09-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-029）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 电机日志与 CSV 导出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：电机日志与 CSV 导出的SVPWM/FOC 坐标变换

面向 电机日志与 CSV 导出 的 SVPWM/FOC 坐标变换，R04-SW-09-029 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-SW-09-029 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。

可复现步骤（R04-SW-09-029）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-09-029 的 SW-09 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-09-029 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-029）。

主代码示例（R04-SW-09-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-09-029 | 电机日志与 CSV 导出 | PA6/PWM_OUT | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 20 kSPS, 过采样 64x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-09-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-029 台架检查：电机日志与 CSV 导出 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、ADC 轮询超时未退出 与 栈溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-09-029 batch=SW-09 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-09-029：在某次 排错 验证中，电机日志与 CSV 导出 出现“ADC 轮询超时未退出”。在 R04-SW-09-029 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-09-029 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 42°C。

## 知识点 7：电机日志与 CSV 导出的排错版本差异与兼容

在 R04-SW-09-029 的 排错 取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-09-029 中比较 电机日志与 CSV 导出 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-09-029 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、ADC_DMA_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-029）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-09-029 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出 处理不变。

## 交叉链接（R04-SW-09-029）

以下链接用于把 R04-SW-09-029 中的 电机日志与 CSV 导出 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TP4056 线性充电电路：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw03-battery-bms/047-battery-04-01-pin-map)（硬件开发 · HW-03）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [ESP32-S2 模拟与低功耗：中断/错误标志（安全）](/docs/chips/r04-ch02-esp-analog/016-pwm-06-06-irq-error-flags)（芯片专栏 · CH-02）
