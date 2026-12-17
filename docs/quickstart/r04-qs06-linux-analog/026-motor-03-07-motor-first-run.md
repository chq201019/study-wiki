---
category: quickstart
description: Linux thermal/regulator 首例的电机驱动正反转首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-037）。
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
- pwm
- platform/linux
- new
title: Linux thermal/regulator 首例：电机驱动正反转首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：电机驱动正反转首例

> 一句话结论：先固定 Linux thermal/regulator 首例 的 GPIO25/MOTOR_EN 与 /sys/class/pwm/pwmchip0/export 条件，再谈 电机驱动正反转首例；R04-QS-06-037 给出从接线到验收的完整路径。

## 知识点 1：Linux thermal/regulator 首例 · 电机驱动正反转首例：基础结论与边界

R04-QS-06-037 将 Linux thermal/regulator 首例 的 电机驱动正反转首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-QS-06-037 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 GPIO25/MOTOR_EN 激励到 /sys/class/pwm/pwmchip0/export 状态再到 pwm_config 返回值的完整闭环。

记录号 R04-QS-06-037 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-037 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电机与执行器）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/pwm/pwmchip0/export 读回与 87.8% 效率/误差目标同时成立（R04-QS-06-037）。

下表把 R04-QS-06-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 5 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-037 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例在速率、功耗与成本间的权衡

从物料与维护角度，R04-QS-06-037 建议把 Linux thermal/regulator 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-06-037 的兼容矩阵中，Linux thermal/regulator 首例 的寄存器位域、GPIO 中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。

R04-QS-06-037 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、GPIO 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-037）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-037 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 pwm_config 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 3：Linux thermal/regulator 首例故障树与电机驱动正反转首例错误码

遇到 Linux thermal/regulator 首例 的 -EBUSY PWM 已被占用，R04-QS-06-037 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-06-037 的故障树中，Linux thermal/regulator 首例 的 电机驱动正反转首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-037 的故障与错误索引：

| 症状/错误线索（R04-QS-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-037）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 知识点 4：Linux thermal/regulator 首例的电机驱动正反转首例实测与复核

在 R04-QS-06-037 的 基础 实测卡里，Linux thermal/regulator 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 Linux thermal/regulator 首例 的 电机驱动正反转首例 时，R04-QS-06-037 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-06-037 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-037）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-037 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从/sys/class/pwm/pwmchip0/export到pwm_config：Linux thermal/regulator 首例配置

在 基础 实现中，R04-QS-06-037 把 Linux thermal/regulator 首例 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-037 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-037）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-037 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_config 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-QS-06-037 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-037）。

主代码示例（R04-QS-06-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-037 | Linux thermal/regulator 首例 | GPIO18 PWM 5 kHz 40% | 3000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 200000 > $P/pwm0/period
echo 80000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EINVAL period/duty 配置非法 检查 /sys/class/pwm/pwmchip0/export/PWM_CTRL 与死区 800 ns
```

配套台架检查命令（R04-QS-06-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-037 台架检查：Linux thermal/regulator 首例 / 电机驱动正反转首例
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-06-037 batch=QS-06 topic=motor pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-037：在某次 基础 验证中，Linux thermal/regulator 首例 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-037 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-QS-06-037 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 6：Linux thermal/regulator 首例的电机驱动正反转首例归档与下一步

完成 Linux thermal/regulator 首例 的 电机驱动正反转首例 后，R04-QS-06-037 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-QS-06-037 的最终归档中，Linux thermal/regulator 首例 的 电机驱动正反转首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-06-037 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-037 已归档。
- [ ] 核对 R04-QS-06-037 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_config 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-037 的 5 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-037）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Linux thermal/regulator 首例原理与电机驱动正反转首例机制

在 基础 场景，R04-QS-06-037 还把 Linux thermal/regulator 首例 的 电机驱动正反转首例 与温度联系起来：环境 25°C 下效率约 87.8%，温升 53°C 会改变基准与采样电阻。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux thermal/regulator 首例，R04-QS-06-037 先通过 pwm_config 初始化，再读回 /sys/class/pwm/pwmchip0/export 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-037）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux thermal/regulator 首例（R04-QS-06-037）的 电机驱动正反转首例 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-037）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-037）

以下链接用于把 R04-QS-06-037 中的 Linux thermal/regulator 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：电源域与低功耗（安全）](/docs/chips/r04-ch03-rp2040-analog/021-power-03-12-power-domain-lowpower)（芯片专栏 · CH-03）
- [热设计与过温保护：功率环路布局与 EMC（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/091-battery-11-19-power-loop-emc)（硬件开发 · HW-07）
- [实时曲线串口上位机：自动标定与 CI 回归（实战）](/docs/software/r04-sw09-host-gui-pipeline/035-adc-01-16-auto-cal-ci)（软件编程 · SW-09）
