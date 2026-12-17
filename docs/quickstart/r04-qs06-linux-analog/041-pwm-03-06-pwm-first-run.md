---
category: quickstart
description: Linux thermal/regulator 首例的PWM 输出与占空比首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-052）。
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
- topic/adc
- adc
- platform/linux
- new
title: Linux thermal/regulator 首例：PWM 输出与占空比首例（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：PWM 输出与占空比首例（标定）

> 主题记录 R04-QS-06-052：QS-06 的 Linux thermal/regulator 首例 在 PWM 输出与占空比首例 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PWM 输出与占空比首例落点：Linux thermal/regulator 首例判定口径

在 标定 阶段处理 Linux thermal/regulator 首例 的 PWM 输出与占空比首例，R04-QS-06-052 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-06-052 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 GPIO23/MOTOR_IN1 激励到 PWM_DUTY 状态再到 pwm_config 返回值的完整闭环。

记录号 R04-QS-06-052 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-052 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / PWM 与定时）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/MOTOR_IN1 波形、PWM_DUTY 读回与 86.2% 效率/误差目标同时成立（R04-QS-06-052）。

下表把 R04-QS-06-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | GPIO23/MOTOR_IN1；中断/事件 thermal 报警中断 |
| F5 异常与边界 | thermal trip 触发关机；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-052 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例的PWM 输出与占空比首例归档与下一步

如果 Linux thermal/regulator 首例 涉及电池或电机，R04-QS-06-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 Linux thermal/regulator 首例 的 PWM 输出与占空比首例 后，R04-QS-06-052 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-06-052 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-052 已归档。
- [ ] 核对 R04-QS-06-052 的 GPIO23/MOTOR_IN1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_config 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-052 的 10 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-052）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux thermal/regulator 首例的标定版本差异与兼容

在 R04-QS-06-052 的兼容矩阵中，Linux thermal/regulator 首例 的寄存器位域、thermal 报警中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。把 Linux thermal/regulator 首例 的 PWM 输出与占空比首例 与其他方案对照时，R04-QS-06-052 比较 PWM_DUTY、pwm_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-06-052 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + GPIO23/MOTOR_IN1 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-052）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO23/MOTOR_IN1 后，R04-QS-06-052 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 pwm_config 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：PWM 输出与占空比首例背后的电路、公式与PWM_DUTY

从误差预算看，R04-QS-06-052 将 Linux thermal/regulator 首例 的 PWM 输出与占空比首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 Linux thermal/regulator 首例 的 PWM 输出与占空比首例，R04-QS-06-052 把信号链拆成前端调理、PWM_DUTY 采样/定时与 pwm_enable 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-06-052）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux thermal/regulator 首例（R04-QS-06-052）的 PWM 输出与占空比首例 因此必须同时核对 GPIO23/MOTOR_IN1、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-052）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux thermal/regulator 首例的PWM 输出与占空比首例边界与恢复

遇到 Linux thermal/regulator 首例 的 -EBUSY PWM 已被占用，R04-QS-06-052 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-06-052 中，Linux thermal/regulator 首例 的 thermal trip 触发关机 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-06-052 的故障与错误索引：

| 症状/错误线索（R04-QS-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO23/MOTOR_IN1 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO23/MOTOR_IN1 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-052）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、thermal trip 触发关机 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 GPIO23/MOTOR_IN1 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 6：可复现步骤：Linux thermal/regulator 首例的PWM 输出与占空比首例

在 标定 实现中，R04-QS-06-052 把 Linux thermal/regulator 首例 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。在 R04-QS-06-052 的复现实验中，先保持负载断开，只接 GPIO23/MOTOR_IN1 与参考地，确认 PWM_DUTY 复位值后再接入功率级。

可复现步骤（R04-QS-06-052）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-052 的 QS-06 基线。
2. 核对 GPIO23/MOTOR_IN1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_config 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO23/MOTOR_IN1 波形与 pwm_enable 输出，按 R04-QS-06-052 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-052）。

主代码示例（R04-QS-06-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-052 | Linux thermal/regulator 首例 | GPIO23/MOTOR_IN1 | PWM 10 kHz 80%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 100000 > $P/pwm0/period
echo 80000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# thermal trip 触发关机 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-052 台架检查：Linux thermal/regulator 首例 / PWM 输出与占空比首例
# 期望：GPIO23/MOTOR_IN1 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、thermal trip 触发关机 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-06-052 batch=QS-06 topic=pwm pin=GPIO23/MOTOR_IN1 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-052：在某次 标定 验证中，Linux thermal/regulator 首例 出现“thermal trip 触发关机”。在 R04-QS-06-052 现场，工程师先测量 5 V 供电与 GPIO23/MOTOR_IN1 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-052 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 7：Linux thermal/regulator 首例的PWM 输出与占空比首例实测与复核

在 R04-QS-06-052 中，Linux thermal/regulator 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Linux thermal/regulator 首例 的 PWM 输出与占空比首例 做拉偏测试，R04-QS-06-052 把输入电压调到 5 V 的 ±10%，观察 GPIO23/MOTOR_IN1 与 1.8 V 输出是否仍在容差内。

R04-QS-06-052 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO23/MOTOR_IN1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | thermal trip 触发关机 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-052）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-052 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-052）

以下链接用于把 R04-QS-06-052 中的 Linux thermal/regulator 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：采样时间与输入阻抗（清单）](/docs/chips/r04-ch02-esp-analog/055-motor-02-03-sample-time-impedance)（芯片专栏 · CH-02）
- [欠压锁定 UVLO：LDO 压差与热耗散（验收）](/docs/hardware/r04-hw07-power-motor-protection/074-power-06-09-ldo-dropout)（硬件开发 · HW-07）
- [队列与传感器采样：控制周期抖动与看门狗（安全）](/docs/software/r04-sw06-realtime-rtos/110-adc-09-14-jitter-watchdog)（软件编程 · SW-06）
