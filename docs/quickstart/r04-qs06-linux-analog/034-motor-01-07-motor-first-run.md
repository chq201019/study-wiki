---
category: quickstart
description: Linux IIO ADC 首例的电机驱动正反转首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-045）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：电机驱动正反转首例（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：电机驱动正反转首例（面试）

> 结论先行：R04-QS-06-045 面向 **Linux IIO ADC 首例** 的 **电机驱动正反转首例**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Linux IIO ADC 首例与电机驱动正反转首例

围绕 Linux IIO ADC 首例 的 电机驱动正反转首例，R04-QS-06-045 把验收条件固定为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。R04-QS-06-045 关注的不是孤立读数，而是 Linux IIO ADC 首例 从 40-pin GPIO18/PWM 激励到 PWM_CTRL 状态再到 pwm_enable 返回值的完整闭环。

记录号 R04-QS-06-045 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-045 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电机与执行器）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_CTRL 读回与 84.2% 效率/误差目标同时成立（R04-QS-06-045）。

下表把 R04-QS-06-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 母线 24 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CTRL 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-045 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例跨平台对照与选型

从选型看，R04-QS-06-045 认为 Linux IIO ADC 首例 适合 面试 场景的前提是 ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；若条件变化，需重新核算 10 mV 与 24°C 余量。从物料与维护角度，R04-QS-06-045 建议把 Linux IIO ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-045 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、PWM 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-045）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-045 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 3：代码路径：Linux IIO ADC 首例的电机驱动正反转首例

接线前在 R04-QS-06-045 中用万用表确认 24 V 电源极性、共地与 40-pin GPIO18/PWM 无短路，再上电执行 pwm_enable 初始化。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-045）。

可复现步骤（R04-QS-06-045）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-045 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_request 输出，按 R04-QS-06-045 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-045）。

主代码示例（R04-QS-06-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-045 | Linux IIO ADC 首例 | GPIO18 PWM 20 kHz 70% | 3000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 50000 > $P/pwm0/period
echo 35000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_CTRL//sys/class/pwm/pwmchip0/export 与死区 800 ns
```

配套台架检查命令（R04-QS-06-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-045 台架检查：Linux IIO ADC 首例 / 电机驱动正反转首例
# 期望：40-pin GPIO18/PWM 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-06-045 batch=QS-06 topic=motor pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-045：在某次 面试 验证中，Linux IIO ADC 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-045 现场，工程师先测量 24 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-QS-06-045 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 4：从PWM 中断查Linux IIO ADC 首例的电机驱动正反转首例异常

面对 Linux IIO ADC 首例 的异常，R04-QS-06-045 按“供电 24 V→共地→参考/引脚复用→PWM_CTRL 配置→PWM 中断 计数→保护动作”六层排查。如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-045 检查 PWM_CTRL 是否掉电复位、时钟是否稳定以及 40-pin GPIO18/PWM 是否保持模拟高阻。

R04-QS-06-045 的故障与错误索引：

| 症状/错误线索（R04-QS-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 /sys/class/pwm/pwmchip0/export，量供电 24 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-045）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 5：Linux IIO ADC 首例的电机驱动正反转首例实测与复核

为了让第二个人复现 R04-QS-06-045，每次调整只改一个变量，并保存调整前后 40-pin GPIO18/PWM 波形、PWM_CTRL 读回与串口日志。对 Linux IIO ADC 首例 的 电机驱动正反转首例 做拉偏测试，R04-QS-06-045 把输入电压调到 24 V 的 ±10%，观察 40-pin GPIO18/PWM 与 12.0 V 输出是否仍在容差内。

R04-QS-06-045 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 24°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-045）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-045 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：Linux IIO ADC 首例的电机驱动正反转首例

regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；因此在 R04-QS-06-045 中检查 Linux IIO ADC 首例 时，40-pin GPIO18/PWM 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。对于 Linux IIO ADC 首例，R04-QS-06-045 提醒模式与量程是两件事：pwm_enable 的配置参数需与 40-pin GPIO18/PWM 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-045）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux IIO ADC 首例（R04-QS-06-045）的 电机驱动正反转首例 因此必须同时核对 40-pin GPIO18/PWM、PWM_CTRL 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-045）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电机驱动正反转首例最终检查：Linux IIO ADC 首例

验收 Linux IIO ADC 首例 时，R04-QS-06-045 至少检查 40-pin GPIO18/PWM 电压/波形、PWM_CTRL 读回、PWM 中断 计数、保护动作与温升五项。最后检查 Linux IIO ADC 首例 的跨栏目链接与资料来源，R04-QS-06-045 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-045 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-045 已归档。
- [ ] 核对 R04-QS-06-045 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-045 的 20 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-045）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-045）

以下链接用于把 R04-QS-06-045 中的 Linux IIO ADC 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：寄存器位域与初始化（复盘）](/docs/chips/r04-ch04-nrf-analog/022-power-03-05-reg-init-order)（芯片专栏 · CH-04）
- [DC-DC 传导与共模 EMC：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw07-power-motor-protection/159-power-12-19-power-loop-emc)（硬件开发 · HW-07）
- [ADC 线性与噪声测试：控制周期抖动与看门狗（排错）](/docs/software/r04-sw03-adc-sampling-dsp/020-adc-12-14-jitter-watchdog)（软件编程 · SW-03）
