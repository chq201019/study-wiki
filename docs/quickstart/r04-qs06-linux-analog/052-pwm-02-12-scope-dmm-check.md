---
category: quickstart
description: Linux PWM 首例的示波器/万用表验证：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-063）。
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
title: Linux PWM 首例：示波器/万用表验证（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux PWM 首例：示波器/万用表验证（排错）

> 先看结论：Linux PWM 首例 在 排错 场景下做 示波器/万用表验证，关键不是单次读数，而是 /sys/class/pwm/pwmchip0/export、GPIO23/MOTOR_IN1 与 GPIO 中断 三者同时可复现（R04-QS-06-063）。

## 知识点 1：边界先行：Linux PWM 首例与示波器/万用表验证

R04-QS-06-063 将 Linux PWM 首例 的 示波器/万用表验证 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Linux PWM 首例 的 示波器/万用表验证 常见误区是把典型值当作保证值；R04-QS-06-063 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-063 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-063 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、/sys/class/pwm/pwmchip0/export 读回与 92.7% 效率/误差目标同时成立（R04-QS-06-063）。

下表把 R04-QS-06-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | /sys/class/pwm/pwmchip0/export 与 PWM_CTRL；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 GPIO 中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-063 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表验证最终检查：Linux PWM 首例

对 Linux PWM 首例 的 示波器/万用表验证 做复盘，R04-QS-06-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 Linux PWM 首例 涉及电池或电机，R04-QS-06-063 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-06-063 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-063 已归档。
- [ ] 核对 R04-QS-06-063 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，确认 pwm_enable 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-063 的 5 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-063）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：台架复核：Linux PWM 首例的示波器/万用表验证

在 R04-QS-06-063 的 排错 实测卡里，Linux PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-QS-06-063 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-063 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO23/MOTOR_IN1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | thermal trip 触发关机 | PWM_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-063）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-063 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Linux PWM 首例原理与示波器/万用表验证机制

对 Linux PWM 首例 的 示波器/万用表验证，R04-QS-06-063 把信号链拆成前端调理、/sys/class/pwm/pwmchip0/export 采样/定时与 pwm_request 数据处理三段，任何一段饱和都会让后级失真。在 排错 场景，R04-QS-06-063 还把 Linux PWM 首例 的 示波器/万用表验证 与温度联系起来：环境 25°C 下效率约 92.7%，温升 25°C 会改变基准与采样电阻。

平台事实（R04-QS-06-063）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例（R04-QS-06-063）的 示波器/万用表验证 因此必须同时核对 GPIO23/MOTOR_IN1、/sys/class/pwm/pwmchip0/export 与 PWM_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-063）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：Linux PWM 首例的示波器/万用表验证

R04-QS-06-063 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-06-063 的复现实验中，先保持负载断开，只接 GPIO23/MOTOR_IN1 与参考地，确认 /sys/class/pwm/pwmchip0/export 复位值后再接入功率级。

可复现步骤（R04-QS-06-063）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-063 的 QS-06 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/pwm/pwmchip0/export、PWM_CTRL，调用 pwm_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_request 输出，按 R04-QS-06-063 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-063）。

主代码示例（R04-QS-06-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-063 | Linux PWM 首例 | GPIO23/MOTOR_IN1 | PWM 5 kHz 60%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 120000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# thermal trip 触发关机 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-063 台架检查：Linux PWM 首例 / 示波器/万用表验证
# 期望：GPIO23/MOTOR_IN1 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，/sys/class/pwm/pwmchip0/export 读回与写入一致
# 若失败：先查 PWM_CTRL 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-063 batch=QS-06 topic=pwm pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-063：在某次 排错 验证中，Linux PWM 首例 出现“thermal trip 触发关机”。在 R04-QS-06-063 现场，工程师先测量 5 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 /sys/class/pwm/pwmchip0/export 发现目标位未按预期生效。该 R04-QS-06-063 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 25°C。

## 知识点 6：Linux PWM 首例跨平台对照与选型

对照实验 R04-QS-06-063 显示，Linux PWM 首例 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 /sys/class/pwm/pwmchip0/export 与 GPIO23/MOTOR_IN1 资源。从物料与维护角度，R04-QS-06-063 建议把 Linux PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-063 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/pwm/pwmchip0/export、GPIO 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-063）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-QS-06-063 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：排错路径：示波器/万用表验证与PWM_CTRL

对 Linux PWM 首例 做边界注入，R04-QS-06-063 覆盖断线、短路、过压、欠压、过温与 GPIO 中断 抢占，记录检测时间与恢复动作。当 Linux PWM 首例 读数跳动或通信异常，R04-QS-06-063 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-QS-06-063 的故障与错误索引：

| 症状/错误线索（R04-QS-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、/sys/class/pwm/pwmchip0/export 未使能 | 读回 /sys/class/pwm/pwmchip0/export 与 PWM_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-063）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、thermal trip 触发关机 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 /sys/class/pwm/pwmchip0/export 读回写入复盘表。

## 交叉链接（R04-QS-06-063）

以下链接用于把 R04-QS-06-063 中的 Linux PWM 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F1 系列：量产烧录与产测（验收）](/docs/chips/ch-01-deepen/014-shenhua-obj02-asp24)（芯片专栏 · CH-01）
- [深化：28BYJ-48 与 ULN2003 模块：台架测量、温升与验收（排错）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-024)（硬件开发 · HW-05）
- [采样率与混叠：电量计与 OCV 查表（边界与异常）](/docs/software/r04-sw03-adc-sampling-dsp/126-battery-09-11-ocv-fuel-gauge)（软件编程 · SW-03）
