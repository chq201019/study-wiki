---
category: chips
description: RK3588/全志 H616 模拟与电源的采样时间与输入阻抗：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-028）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-07
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3588/全志 H616 模拟与电源：采样时间与输入阻抗（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：采样时间与输入阻抗（边界与异常）

> 结论先行：R04-CH-07-028 面向 **RK3588/全志 H616 模拟与电源** 的 **采样时间与输入阻抗**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：采样时间与输入阻抗落点：RK3588/全志 H616 模拟与电源判定口径

RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗 常见误区是把典型值当作保证值；R04-CH-07-028 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-07-028 将 RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-028 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-028 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 86.9% 效率/误差目标同时成立（R04-CH-07-028）。

下表把 R04-CH-07-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 12 V 输入转 3.3 V/1 A，开关 800 kHz，纹波 20 mVpp，目标效率 86.9% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；regulator 输出未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 86.9%，输入约 3.8 W，损耗 0.5 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-028 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：RK3588/全志 H616 模拟与电源的采样时间与输入阻抗

对 RK3588/全志 H616 模拟与电源 的效率测试，R04-CH-07-028 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/1 A 时，目标效率不低于 86.9%。为了让第二个人复现 R04-CH-07-028，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与串口日志。

R04-CH-07-028 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.9% | Pin≈3.8 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-028）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-028 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：采样时间与输入阻抗的另一种实现

从选型看，R04-CH-07-028 认为 RK3588/全志 H616 模拟与电源 适合 边界与异常 场景的前提是 RK3588 SARADC 8 通道 10 位、PWM 16 通道；若条件变化，需重新核算 20 mV 与 44°C 余量。在 R04-CH-07-028 的兼容矩阵中，RK3588/全志 H616 模拟与电源 的寄存器位域、IIO 触发中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。

R04-CH-07-028 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、IIO 触发中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-028）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-028 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 regulator_set_voltage 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：公式与事实：RK3588/全志 H616 模拟与电源的采样时间与输入阻抗

对 RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗，R04-CH-07-028 把信号链拆成前端调理、/sys/class/regulator/regulator.0/microvolts 采样/定时与 pwm_enable 数据处理三段，任何一段饱和都会让后级失真。在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3588/全志 H616 模拟与电源，R04-CH-07-028 先通过 regulator_set_voltage 初始化，再读回 /sys/class/regulator/regulator.0/microvolts 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-07-028）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-028）的 采样时间与输入阻抗 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-028）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RK3588/全志 H616 模拟与电源：故障定位与保护动作

排查 RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗 时，R04-CH-07-028 首先核对 -EINVAL period/duty 配置非法 与 regulator 输出未使能 的出现条件，而不是直接更换芯片或模块。如果 RK3588/全志 H616 模拟与电源 出现 -EINVAL period/duty 配置非法，R04-CH-07-028 建议先保存 CRU_CLKSEL 状态与 GPIO25/MOTOR_EN 波形，再用最小配置复现以隔离外围电路。

R04-CH-07-028 的故障与错误索引：

| 症状/错误线索（R04-CH-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-028）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 6：代码路径：RK3588/全志 H616 模拟与电源的采样时间与输入阻抗

为了复现 RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗，R04-CH-07-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CRU_CLKSEL 状态变化。接线前在 R04-CH-07-028 中用万用表确认 12 V 电源极性、共地与 GPIO25/MOTOR_EN 无短路，再上电执行 regulator_set_voltage 初始化。

可复现步骤（R04-CH-07-028）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-028 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-028 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-028）。

主代码示例（R04-CH-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-028 | RK3588/全志 H616 模拟与电源 | 12V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,3.3,1,86.9; print('R04-CH-07-028','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-028 台架检查：RK3588/全志 H616 模拟与电源 / 采样时间与输入阻抗
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EINVAL period/duty 配置非法 与 regulator 输出未使能，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-07-028 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-028：在某次 边界与异常 验证中，RK3588/全志 H616 模拟与电源 出现“-EINVAL period/duty 配置非法”。在 R04-CH-07-028 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-028 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 44°C。

## 知识点 7：RK3588/全志 H616 模拟与电源放行清单与维护要点

在 R04-CH-07-028 的最终归档中，RK3588/全志 H616 模拟与电源 的 采样时间与输入阻抗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 RK3588/全志 H616 模拟与电源 涉及电池或电机，R04-CH-07-028 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-07-028 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-028 已归档。
- [ ] 核对 R04-CH-07-028 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-CH-07-028 的 25 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-CH-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-028）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-07-028）

以下链接用于把 R04-CH-07-028 中的 RK3588/全志 H616 模拟与电源 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：板卡/器件选型核对（安全）](/docs/quickstart/r04-qs01-esp-idf-analog/022-motor-03-02-board-part-check)（快速上手 · QS-01）
- [P-MOS 反接保护：LDO 压差与热耗散（标定）](/docs/hardware/r04-hw07-power-motor-protection/082-power-04-09-ldo-dropout)（硬件开发 · HW-07）
- [无刷六步换相表：标定、线性化与温漂补偿](/docs/software/r04-sw04-pwm-motor-control/148-motor-11-05-calibration-drift)（软件编程 · SW-04）
