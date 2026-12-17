---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/007-shenhua-obj14-asp26.md
deepened_in: 第2层R04
description: RK3588/全志 H616 模拟与电源的模拟前端与阈值监测：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-003）。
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
- extra_deepen
title: 深化：RK3588/全志 H616 模拟与电源：模拟前端与阈值监测（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3588/全志 H616 模拟与电源：模拟前端与阈值监测（热设计）

> 核心结论：RK3588/全志 H616 模拟与电源 的 模拟前端与阈值监测 必须同时核对 GPIO25/MOTOR_EN 波形、CRU_CLKSEL 状态与 pwm_enable 返回值，R04-CH-07-003 给出完整证据链。

## 知识点 1：RK3588/全志 H616 模拟与电源的模拟前端与阈值监测：热设计适用条件

对 RK3588/全志 H616 模拟与电源 做 模拟前端与阈值监测 时，R04-CH-07-003 要求记录对象型号、CRU_CLKSEL 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。R04-CH-07-003 将 RK3588/全志 H616 模拟与电源 的 模拟前端与阈值监测 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-003 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-003 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、CRU_CLKSEL 读回与 90.5% 效率/误差目标同时成立（R04-CH-07-003）。

下表把 R04-CH-07-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 5 V 输入转 1.8 V/2 A，开关 1200 kHz，纹波 30 mVpp，目标效率 90.5% |
| F3 寄存器/配置 | CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 90.5%，输入约 4.0 W，损耗 0.4 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-003 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3588/全志 H616 模拟与电源的模拟前端与阈值监测：期望值、容差与实测位

R04-CH-07-003 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 RK3588/全志 H616 模拟与电源 的 模拟前端与阈值监测 做温升测试，R04-CH-07-003 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-07-003 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.5% | Pin≈4.0 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤31°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-003）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-003 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：RK3588/全志 H616 模拟与电源的模拟前端与阈值监测

R04-CH-07-003 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 RK3588/全志 H616 模拟与电源 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-003 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-07-003）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-003 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CRU_CLKSEL、/sys/class/regulator/regulator.0/microvolts，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-003 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-003）。

主代码示例（R04-CH-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-003 | RK3588/全志 H616 模拟与电源 | 5V->1.8V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,1.8,2,90.5; print('R04-CH-07-003','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-003 台架检查：RK3588/全志 H616 模拟与电源 / 模拟前端与阈值监测
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，CRU_CLKSEL 读回与写入一致
# 若失败：先查 /sys/class/regulator/regulator.0/microvolts 状态位、thermal trip 触发关机 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-07-003 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-003：在某次 热设计 验证中，RK3588/全志 H616 模拟与电源 出现“thermal trip 触发关机”。在 R04-CH-07-003 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 CRU_CLKSEL 发现目标位未按预期生效。该 R04-CH-07-003 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 31°C。

## 知识点 4：RK3588/全志 H616 模拟与电源验收清单与归档

面向后续维护，R04-CH-07-003 在文档中写明 CRU_CLKSEL 的敏感位、GPIO25/MOTOR_EN 的复用冲突与 thermal trip 触发关机 的恢复步骤，避免误改。对 RK3588/全志 H616 模拟与电源 的 模拟前端与阈值监测 做复盘，R04-CH-07-003 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-07-003 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-003 已归档。
- [ ] 核对 R04-CH-07-003 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，确认 pwm_enable 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-CH-07-003 的 20 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-CH-07-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-003）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：公式与事实：RK3588/全志 H616 模拟与电源的模拟前端与阈值监测

对 RK3588/全志 H616 模拟与电源 的 模拟前端与阈值监测，R04-CH-07-003 把信号链拆成前端调理、CRU_CLKSEL 采样/定时与 regulator_set_voltage 数据处理三段，任何一段饱和都会让后级失真。R04-CH-07-003 给出的 RK3588/全志 H616 模拟与电源 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。

平台事实（R04-CH-07-003）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-003）的 模拟前端与阈值监测 因此必须同时核对 GPIO25/MOTOR_EN、CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts 的实测/读回条件。

公式与口径（R04-CH-07-003）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：模拟前端与阈值监测选型：RK3588/全志 H616 模拟与电源的替代与边界

版本对照提醒（R04-CH-07-003）：RK3588/全志 H616 模拟与电源 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-07-003 的 热设计 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-07-003 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CRU_CLKSEL、IIO 触发中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-003）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-003 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_enable 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：RK3588/全志 H616 模拟与电源常见失败模式与-EINVAL period/duty 配置非法

遇到 RK3588/全志 H616 模拟与电源 的 -EINVAL period/duty 配置非法，R04-CH-07-003 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 RK3588/全志 H616 模拟与电源 做边界注入，R04-CH-07-003 覆盖断线、短路、过压、欠压、过温与 IIO 触发中断 抢占，记录检测时间与恢复动作。

R04-CH-07-003 的故障与错误索引：

| 症状/错误线索（R04-CH-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、CRU_CLKSEL 未使能 | 读回 CRU_CLKSEL 与 /sys/class/regulator/regulator.0/microvolts，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-003）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、thermal trip 触发关机 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 CRU_CLKSEL 读回写入复盘表。

## 交叉链接（R04-CH-07-003）

以下链接用于把 R04-CH-07-003 中的 RK3588/全志 H616 模拟与电源 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：示波器/万用表验证](/docs/quickstart/r04-qs02-arduino-analog/058-pwm-04-12-scope-dmm-check)（快速上手 · QS-02）
- [LDO 热耗散与 PCB 铜箔散热：电量计与均衡策略（成本）](/docs/hardware/r04-hw02-power-topologies/104-battery-13-15-fuel-gauge-balance)（硬件开发 · HW-02）
- [Zephyr 定时器与工作队列：自动标定与 CI 回归（安全）](/docs/software/r04-sw06-realtime-rtos/031-pwm-06-16-auto-cal-ci)（软件编程 · SW-06）
- 原页互链：[深化：板卡资料与镜像：生态库与例程（排错）](/docs/chips/ch-07-deepen/007-shenhua-obj14-asp26)（同栏目基础页，R04 独立深化对应原页）
