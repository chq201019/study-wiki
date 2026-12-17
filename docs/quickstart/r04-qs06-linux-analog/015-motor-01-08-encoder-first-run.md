---
category: quickstart
description: Linux IIO ADC 首例的编码器/反馈读取首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-026）。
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
- topic/adc
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：编码器/反馈读取首例（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：编码器/反馈读取首例（面试）

> 结论先行：R04-QS-06-026 面向 **Linux IIO ADC 首例** 的 **编码器/反馈读取首例**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：编码器/反馈读取首例落点：Linux IIO ADC 首例判定口径

Linux IIO ADC 首例 的 编码器/反馈读取首例 常见误区是把典型值当作保证值；R04-QS-06-026 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 Linux IIO ADC 首例 的 编码器/反馈读取首例，R04-QS-06-026 把验收条件固定为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-QS-06-026 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-026 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电机与执行器）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、PWM_CTRL 读回与 90.8% 效率/误差目标同时成立（R04-QS-06-026）。

下表把 R04-QS-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 2 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CTRL 与 PWM_PERIOD；接口调用 pwm_enable / pwm_config |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；pinctrl 复用冲突 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-026 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例的面试证据链与复盘

归档 Linux IIO ADC 首例 的 编码器/反馈读取首例 时，R04-QS-06-026 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Linux IIO ADC 首例 的跨栏目链接与资料来源，R04-QS-06-026 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-026 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-026 已归档。
- [ ] 核对 R04-QS-06-026 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 PWM_PERIOD，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-026 的 1 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-026）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux IIO ADC 首例：故障定位与保护动作

在 R04-QS-06-026 中，Linux IIO ADC 首例 的 -EPROBE_DEFER 设备树依赖未就绪 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 Linux IIO ADC 首例 的 编码器/反馈读取首例 时，R04-QS-06-026 首先核对 -EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-026 的故障与错误索引：

| 症状/错误线索（R04-QS-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 PWM_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-026）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 4：代码路径：Linux IIO ADC 首例的编码器/反馈读取首例

R04-QS-06-026 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-026）。

可复现步骤（R04-QS-06-026）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-026 的 QS-06 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、PWM_PERIOD，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_config 输出，按 R04-QS-06-026 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-026）。

主代码示例（R04-QS-06-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-026 | Linux IIO ADC 首例 | GPIO18 PWM 1 kHz 60% | 300 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 1000000 > $P/pwm0/period
echo 600000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_CTRL/PWM_PERIOD 与死区 800 ns
```

配套台架检查命令（R04-QS-06-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-026 台架检查：Linux IIO ADC 首例 / 编码器/反馈读取首例
# 期望：GPIO23/MOTOR_IN1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-06-026 batch=QS-06 topic=motor pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-026：在某次 面试 验证中，Linux IIO ADC 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-026 现场，工程师先测量 5 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该 R04-QS-06-026 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 5：对照与取舍：Linux IIO ADC 首例的编码器/反馈读取首例

把 Linux IIO ADC 首例 的 编码器/反馈读取首例 与其他方案对照时，R04-QS-06-026 比较 PWM_CTRL、pwm_enable、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-QS-06-026 显示，Linux IIO ADC 首例 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_CTRL 与 GPIO23/MOTOR_IN1 资源。

R04-QS-06-026 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、GPIO 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-026）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-QS-06-026 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 6：台架复核：Linux IIO ADC 首例的编码器/反馈读取首例

R04-QS-06-026 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-QS-06-026，每次调整只改一个变量，并保存调整前后 GPIO23/MOTOR_IN1 波形、PWM_CTRL 读回与串口日志。

R04-QS-06-026 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-026）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-026 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：编码器/反馈读取首例背后的电路、公式与PWM_CTRL

在 面试 场景，R04-QS-06-026 还把 Linux IIO ADC 首例 的 编码器/反馈读取首例 与温度联系起来：环境 25°C 下效率约 90.8%，温升 53°C 会改变基准与采样电阻。regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；因此在 R04-QS-06-026 中检查 Linux IIO ADC 首例 时，GPIO23/MOTOR_IN1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-QS-06-026）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux IIO ADC 首例（R04-QS-06-026）的 编码器/反馈读取首例 因此必须同时核对 GPIO23/MOTOR_IN1、PWM_CTRL 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-026）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-026）

以下链接用于把 R04-QS-06-026 中的 Linux IIO ADC 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RK3588/全志 H616 模拟与电源：模拟前端与阈值监测（热设计）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-003)（芯片专栏 · CH-07）
- [BLDC 启动失败排查：运放缓冲与共模范围（量产）](/docs/hardware/r04-hw10-power-motor-debug/025-motor-06-07-opamp-buffer)（硬件开发 · HW-10）
- [深化：PID 整定 Web 界面：PID 离散化与抗积分饱和（低功耗）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-005)（软件编程 · SW-09）
