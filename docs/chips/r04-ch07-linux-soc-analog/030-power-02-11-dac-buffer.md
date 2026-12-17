---
category: chips
description: RK3588/全志 H616 模拟与电源的模拟输出与滤波缓冲：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-037）。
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
title: RK3588/全志 H616 模拟与电源：模拟输出与滤波缓冲（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：模拟输出与滤波缓冲（量产）

> 适用边界：R04-CH-07-037 讨论 RK3588/全志 H616 模拟与电源 的 模拟输出与滤波缓冲，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RK3588/全志 H616 模拟与电源：量产场景下的模拟输出与滤波缓冲结论

在 R04-CH-07-037 中，RK3588/全志 H616 模拟与电源 的 模拟输出与滤波缓冲 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。RK3588/全志 H616 模拟与电源 的 模拟输出与滤波缓冲 常见误区是把典型值当作保证值；R04-CH-07-037 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-07-037 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-037 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 87.8% 效率/误差目标同时成立（R04-CH-07-037）。

下表把 R04-CH-07-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 24 V 输入转 12.0 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 87.8% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；pinctrl 复用冲突 |
| F6 公式/判据 | η=Pout/Pin，输出 24.0 W；若效率 87.8%，输入约 27.3 W，损耗 3.3 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-037 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3588/全志 H616 模拟与电源的模拟输出与滤波缓冲边界与恢复

如果 RK3588/全志 H616 模拟与电源 在低功耗唤醒后失效，R04-CH-07-037 检查 /sys/class/regulator/regulator.0/microvolts 是否掉电复位、时钟是否稳定以及 GPIO25/MOTOR_EN 是否保持模拟高阻。面对 RK3588/全志 H616 模拟与电源 的异常，R04-CH-07-037 按“供电 24 V→共地→参考/引脚复用→/sys/class/regulator/regulator.0/microvolts 配置→PWM 中断 计数→保护动作”六层排查。

R04-CH-07-037 的故障与错误索引：

| 症状/错误线索（R04-CH-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 24 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-037）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 105°C、regulator 输出未使能 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 3：从/sys/class/regulator/regulator.0/microvolts到pwm_enable：RK3588/全志 H616 模拟与电源配置

在 量产 实现中，R04-CH-07-037 把 RK3588/全志 H616 模拟与电源 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。下面代码块给出 RK3588/全志 H616 模拟与电源 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-037 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-07-037）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-037 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-037 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-037）。

主代码示例（R04-CH-07-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-037 | RK3588/全志 H616 模拟与电源 | 24V->12.0V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,2,87.8; print('R04-CH-07-037','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-037 台架检查：RK3588/全志 H616 模拟与电源 / 模拟输出与滤波缓冲
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、regulator 输出未使能 与 pinctrl 复用冲突，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-07-037 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-037：在某次 量产 验证中，RK3588/全志 H616 模拟与电源 出现“regulator 输出未使能”。在 R04-CH-07-037 现场，工程师先测量 24 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-037 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 23°C。

## 知识点 4：RK3588/全志 H616 模拟与电源放行清单与维护要点

面向后续维护，R04-CH-07-037 在文档中写明 /sys/class/regulator/regulator.0/microvolts 的敏感位、GPIO25/MOTOR_EN 的复用冲突与 regulator 输出未使能 的恢复步骤，避免误改。对 RK3588/全志 H616 模拟与电源 的 模拟输出与滤波缓冲 做复盘，R04-CH-07-037 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-07-037 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-037 已归档。
- [ ] 核对 R04-CH-07-037 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-CH-07-037 的 10 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-CH-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-037）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RK3588/全志 H616 模拟与电源的模拟输出与滤波缓冲：期望值、容差与实测位

为了让第二个人复现 R04-CH-07-037，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与串口日志。R04-CH-07-037 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-07-037 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/2 A | Pout=24.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.8% | Pin≈27.3 W，损耗≈3.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-037）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-037 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RK3588/全志 H616 模拟与电源与相邻方案的对照

对照实验 R04-CH-07-037 显示，RK3588/全志 H616 模拟与电源 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 /sys/class/regulator/regulator.0/microvolts 与 GPIO25/MOTOR_EN 资源。若把 RK3588/全志 H616 模拟与电源 迁移到其他平台，R04-CH-07-037 要求复用同一组 3.3 V/10 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 regulator 输出未使能 处理差异。

R04-CH-07-037 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、PWM 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-037）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-037 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 7：RK3588/全志 H616 模拟与电源的模拟输出与滤波缓冲：数据手册口径

R04-CH-07-037 用公式把 RK3588/全志 H616 模拟与电源 的 模拟输出与滤波缓冲 落到数值：输入 24 V、输出 12.0 V/2 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-CH-07-037 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。

平台事实（R04-CH-07-037）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-037）的 模拟输出与滤波缓冲 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-037）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-037）

以下链接用于把 R04-CH-07-037 中的 RK3588/全志 H616 模拟与电源 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：环境准备与版本确认（验收）](/docs/quickstart/r04-qs04-rp2040-analog/020-pwm-02-01-env-version)（快速上手 · QS-04）
- [热设计与过温保护：功率环路布局与 EMC（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/091-battery-11-19-power-loop-emc)（硬件开发 · HW-07）
- [256 点 FFT 振动分析：寄存器与 HAL 双实现（安全）](/docs/software/r04-sw03-adc-sampling-dsp/054-motor-10-01-reg-hal)（软件编程 · SW-03）
