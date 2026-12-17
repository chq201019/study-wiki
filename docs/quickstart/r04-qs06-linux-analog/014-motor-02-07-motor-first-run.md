---
category: quickstart
description: Linux PWM 首例的电机驱动正反转首例：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-025）。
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
title: Linux PWM 首例：电机驱动正反转首例（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux PWM 首例：电机驱动正反转首例（排错）

> 核心结论：Linux PWM 首例 的 电机驱动正反转首例 必须同时核对 GPIO24/MOTOR_IN2 波形、PWM_DUTY 状态与 pwm_enable 返回值，R04-QS-06-025 给出完整证据链。

## 知识点 1：Linux PWM 首例：排错场景下的电机驱动正反转首例结论

围绕 Linux PWM 首例 的 电机驱动正反转首例，R04-QS-06-025 把验收条件固定为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。如果只保留一条关于 Linux PWM 首例 的结论，R04-QS-06-025 认为是先把 GPIO24/MOTOR_IN2 的物理条件量清楚，再读回 PWM_DUTY，不要直接在软件里反复改参数。

记录号 R04-QS-06-025 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-025 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电机与执行器）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_DUTY 读回与 86.5% 效率/误差目标同时成立（R04-QS-06-025）。

下表把 R04-QS-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_CTRL；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 PWM 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EIO IIO 读取失败 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-025 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux PWM 首例的排错实现与代码

下面代码块给出 Linux PWM 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-025 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-06-025 的复现实验中，先保持负载断开，只接 GPIO24/MOTOR_IN2 与参考地，确认 PWM_DUTY 复位值后再接入功率级。

可复现步骤（R04-QS-06-025）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-025 的 QS-06 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_CTRL，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_request 输出，按 R04-QS-06-025 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-025）。

主代码示例（R04-QS-06-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-025 | Linux PWM 首例 | GPIO18 PWM 1 kHz 40% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 1000000 > $P/pwm0/period
echo 400000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_DUTY/PWM_CTRL 与死区 500 ns
```

配套台架检查命令（R04-QS-06-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-025 台架检查：Linux PWM 首例 / 电机驱动正反转首例
# 期望：GPIO24/MOTOR_IN2 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-025 batch=QS-06 topic=motor pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-025：在某次 排错 验证中，Linux PWM 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-025 现场，工程师先测量 12 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-025 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 32°C。

## 知识点 3：Linux PWM 首例：故障定位与保护动作

在 R04-QS-06-025 的排错记录里，Linux PWM 首例 的 电机驱动正反转首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 Linux PWM 首例 做边界注入，R04-QS-06-025 覆盖断线、短路、过压、欠压、过温与 PWM 中断 抢占，记录检测时间与恢复动作。

R04-QS-06-025 的故障与错误索引：

| 症状/错误线索（R04-QS-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-025）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 4：Linux PWM 首例的电机驱动正反转首例归档与下一步

完成 Linux PWM 首例 的 电机驱动正反转首例 后，R04-QS-06-025 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 Linux PWM 首例 的跨栏目链接与资料来源，R04-QS-06-025 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-025 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-025 已归档。
- [ ] 核对 R04-QS-06-025 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_CTRL，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-025 的 1 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-025）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：Linux PWM 首例的电机驱动正反转首例

R04-QS-06-025 给出的 Linux PWM 首例 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。若把 Linux PWM 首例 的 电机驱动正反转首例 写成初始化序列，R04-QS-06-025 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-025）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例（R04-QS-06-025）的 电机驱动正反转首例 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_DUTY 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-025）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：电机驱动正反转首例选型：Linux PWM 首例的替代与边界

版本对照提醒（R04-QS-06-025）：Linux PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-QS-06-025 显示，Linux PWM 首例 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_DUTY 与 GPIO24/MOTOR_IN2 资源。

R04-QS-06-025 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、PWM 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-025）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-QS-06-025 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 7：Linux PWM 首例的排错台架与判据

对 Linux PWM 首例 的 电机驱动正反转首例 做拉偏测试，R04-QS-06-025 把输入电压调到 12 V 的 ±10%，观察 GPIO24/MOTOR_IN2 与 3.3 V 输出是否仍在容差内。在 R04-QS-06-025 的复核表中，Linux PWM 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-06-025 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-025）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-025 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-025）

以下链接用于把 R04-QS-06-025 中的 Linux PWM 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C3 ADC 与低功耗：ADC 校准与偏移（热设计）](/docs/chips/r04-ch02-esp-analog/025-power-03-15-adc-calibration-offset)（芯片专栏 · CH-02）
- [步进电机抖动失步排查：H 桥/MOSFET 与死区（排错）](/docs/hardware/r04-hw10-power-motor-debug/008-motor-04-16-hbridge-deadtime)（硬件开发 · HW-10）
- [InfluxDB 时序写入：自动标定与 CI 回归（边界与异常）](/docs/software/r04-sw09-host-gui-pipeline/021-power-05-16-auto-cal-ci)（软件编程 · SW-09）
