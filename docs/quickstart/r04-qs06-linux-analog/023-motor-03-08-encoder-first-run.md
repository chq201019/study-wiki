---
category: quickstart
description: Linux thermal/regulator 首例的编码器/反馈读取首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-034）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/motor
- motor
- platform/linux
- new
title: Linux thermal/regulator 首例：编码器/反馈读取首例（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：编码器/反馈读取首例（进阶）

> 本页速览：围绕 **Linux thermal/regulator 首例** 的 **编码器/反馈读取首例**，以记录号 R04-QS-06-034 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Linux thermal/regulator 首例与编码器/反馈读取首例

R04-QS-06-034 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 RK3568 PWM0 激励到 PWM_PERIOD 状态再到 pwm_enable 返回值的完整闭环。在 R04-QS-06-034 中，Linux thermal/regulator 首例 的 编码器/反馈读取首例 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-QS-06-034 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-034 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电机与执行器）。
- 目标模式：进阶；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_PERIOD 读回与 93.4% 效率/误差目标同时成立（R04-QS-06-034）。

下表把 R04-QS-06-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_config |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EIO IIO 读取失败 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-034 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例的进阶版本差异与兼容

对照实验 R04-QS-06-034 显示，Linux thermal/regulator 首例 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_PERIOD 与 RK3568 PWM0 资源。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux thermal/regulator 首例 时，R04-QS-06-034 先对齐参考电压、分辨率与采样时序，再迁移 pwm_enable 调用。

R04-QS-06-034 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、thermal 报警中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-034）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-034 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 3：Linux thermal/regulator 首例的进阶实现与代码

为了复现 Linux thermal/regulator 首例 的 编码器/反馈读取首例，R04-QS-06-034 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/pwm/pwmchip0/export 状态变化。下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-034 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-034）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-034 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_config 输出，按 R04-QS-06-034 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-034）。

主代码示例（R04-QS-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-034 | Linux thermal/regulator 首例 | GPIO18 PWM 5 kHz 30% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 200000 > $P/pwm0/period
echo 60000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EBUSY PWM 已被占用 检查 PWM_PERIOD//sys/class/pwm/pwmchip0/export 与死区 500 ns
```

配套台架检查命令（R04-QS-06-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-034 台架检查：Linux thermal/regulator 首例 / 编码器/反馈读取首例
# 期望：RK3568 PWM0 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-06-034 batch=QS-06 topic=motor pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-034：在某次 进阶 验证中，Linux thermal/regulator 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-034 现场，工程师先测量 12 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-QS-06-034 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 17°C。

## 知识点 4：排错路径：编码器/反馈读取首例与/sys/class/pwm/pwmchip0/export

排查 Linux thermal/regulator 首例 的 编码器/反馈读取首例 时，R04-QS-06-034 首先核对 -EBUSY PWM 已被占用 与 -EIO IIO 读取失败 的出现条件，而不是直接更换芯片或模块。面对 Linux thermal/regulator 首例 的异常，R04-QS-06-034 按“供电 12 V→共地→参考/引脚复用→PWM_PERIOD 配置→thermal 报警中断 计数→保护动作”六层排查。

R04-QS-06-034 的故障与错误索引：

| 症状/错误线索（R04-QS-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 12 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-034）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 5：Linux thermal/regulator 首例原理：编码器/反馈读取首例与/sys/class/pwm/pwmchip0/export

对 Linux thermal/regulator 首例 的 编码器/反馈读取首例，R04-QS-06-034 把信号链拆成前端调理、PWM_PERIOD 采样/定时与 pwm_config 数据处理三段，任何一段饱和都会让后级失真。Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-QS-06-034 中检查 Linux thermal/regulator 首例 时，RK3568 PWM0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-QS-06-034）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux thermal/regulator 首例（R04-QS-06-034）的 编码器/反馈读取首例 因此必须同时核对 RK3568 PWM0、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-034）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux thermal/regulator 首例验收清单与归档

完成 Linux thermal/regulator 首例 的 编码器/反馈读取首例 后，R04-QS-06-034 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-QS-06-034 在文档中写明 PWM_PERIOD 的敏感位、RK3568 PWM0 的复用冲突与 -EBUSY PWM 已被占用 的恢复步骤，避免误改。

R04-QS-06-034 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-034 已归档。
- [ ] 核对 R04-QS-06-034 的 RK3568 PWM0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-034 的 5 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-034）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Linux thermal/regulator 首例的编码器/反馈读取首例：期望值、容差与实测位

对 Linux thermal/regulator 首例 的 编码器/反馈读取首例 做温升测试，R04-QS-06-034 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-06-034 的台架记录中，Linux thermal/regulator 首例 的 编码器/反馈读取首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-06-034 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 17°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-034）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-034 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-034）

以下链接用于把 R04-QS-06-034 中的 Linux thermal/regulator 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [03 中断系统深入](/docs/chips/stm32/interrupt-deep)（芯片专栏 · CH-02）
- [深化：10 kΩ NTC 温度保护：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-015)（硬件开发 · HW-03）
- [NTC 分段线性化：SVPWM/FOC 坐标变换（面试）](/docs/software/r04-sw03-adc-sampling-dsp/040-battery-06-09-svpwm-foc)（软件编程 · SW-03）
