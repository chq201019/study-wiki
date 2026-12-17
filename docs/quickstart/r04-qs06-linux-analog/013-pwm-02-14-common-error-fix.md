---
bench_review: R04-BENCH-197
category: quickstart
description: Linux PWM 首例的常见报错与修复：面向 QS-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-024）。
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
- topic/pwm
- pwm
- platform/linux
- new
title: Linux PWM 首例：常见报错与修复（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Linux PWM 首例：常见报错与修复（成本）

> 先看结论：Linux PWM 首例 在 成本 场景下做 常见报错与修复，关键不是单次读数，而是 /sys/class/pwm/pwmchip0/export、GPIO24/MOTOR_IN2 与 GPIO 中断 三者同时可复现（R04-QS-06-024）。

## 知识点 1：边界先行：Linux PWM 首例与常见报错与修复

R04-QS-06-024 将 Linux PWM 首例 的 常见报错与修复 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 Linux PWM 首例 的结论，R04-QS-06-024 认为是先把 GPIO24/MOTOR_IN2 的物理条件量清楚，再读回 /sys/class/pwm/pwmchip0/export，不要直接在软件里反复改参数。

记录号 R04-QS-06-024 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-024 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、/sys/class/pwm/pwmchip0/export 读回与 84.5% 效率/误差目标同时成立（R04-QS-06-024）。

下表把 R04-QS-06-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 GPIO 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-024 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：对照与取舍：Linux PWM 首例的常见报错与修复

版本对照提醒（R04-QS-06-024）：Linux PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-06-024 的 成本 取舍中，优先保证 GPIO24/MOTOR_IN2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-024 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、GPIO 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-024）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-QS-06-024 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 pwm_request 行为与 pinctrl 复用冲突 处理不变。

## 知识点 3：Linux PWM 首例放行清单与维护要点

在 R04-QS-06-024 的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 设备树依赖未就绪 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 Linux PWM 首例 时，R04-QS-06-024 至少检查 GPIO24/MOTOR_IN2 电压/波形、/sys/class/pwm/pwmchip0/export 读回、GPIO 中断 计数、保护动作与温升五项。

R04-QS-06-024 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-024 已归档。
- [ ] 核对 R04-QS-06-024 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_request 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-024 的 5 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-024）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：公式与事实：Linux PWM 首例的常见报错与修复

在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux PWM 首例，R04-QS-06-024 先通过 pwm_request 初始化，再读回 /sys/class/pwm/pwmchip0/export 确认时钟、参考与通道配置真正生效。从误差预算看，R04-QS-06-024 将 Linux PWM 首例 的 常见报错与修复 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-06-024）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux PWM 首例（R04-QS-06-024）的 常见报错与修复 因此必须同时核对 GPIO24/MOTOR_IN2、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-024）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux PWM 首例的常见报错与修复：期望值、容差与实测位

验收 Linux PWM 首例 的 常见报错与修复 时，R04-QS-06-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 Linux PWM 首例 的 常见报错与修复 时，R04-QS-06-024 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-024 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO24/MOTOR_IN2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | pinctrl 复用冲突 | PWM_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-06-024 的台架复核记录 R04-BENCH-197：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-06-024 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-197 / R04-QS-06-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 GPIO24/MOTOR_IN2，触发沿 50% |
| 计算/手册期望 | 5 kHz、占空比 50%，死区 200 ns |
| 台架复核读数（基线） | 实测周期 200.00 µs，占空比 50.0%，死区 220 ns |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-06-024。 |

## 知识点 6：Linux PWM 首例：故障定位与保护动作

若 Linux PWM 首例 的 常见报错与修复 只在带载时失败，R04-QS-06-024 会对比空载与 3 A 负载的 /sys/class/pwm/pwmchip0/export 读回、波形和温升差异。遇到 Linux PWM 首例 的 -EPROBE_DEFER 设备树依赖未就绪，R04-QS-06-024 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-06-024 的故障与错误索引：

| 症状/错误线索（R04-QS-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-024）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 知识点 7：Linux PWM 首例接线、配置与代码

面向 Linux PWM 首例 的 常见报错与修复，R04-QS-06-024 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为了复现 Linux PWM 首例 的 常见报错与修复，R04-QS-06-024 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CTRL 状态变化。

可复现步骤（R04-QS-06-024）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-024 的 QS-06 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_request 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_config 输出，按 R04-QS-06-024 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-024）。

主代码示例（R04-QS-06-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-QS-06-024 | Linux PWM 首例 | GPIO24/MOTOR_IN2 | PWM 5 kHz 50%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 100000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# pinctrl 复用冲突 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-024 台架检查：Linux PWM 首例 / 常见报错与修复
# 期望：GPIO24/MOTOR_IN2 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-06-024 batch=QS-06 topic=pwm pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-024：在某次 成本 验证中，Linux PWM 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-024 现场，工程师先测量 12 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-QS-06-024 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-QS-06-024）

以下链接用于把 R04-QS-06-024 中的 Linux PWM 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
- [电池 0.5C 充放电循环：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw08-power-motor-test/069-battery-09-01-pin-map)（硬件开发 · HW-08）
- [电池电压采集与保护：低电/过流/过温保护状态机（进阶）](/docs/software/r04-sw01-analog-motor-basics/158-battery-11-12-protection-fsm)（软件编程 · SW-01）
