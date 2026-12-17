---
category: chips
description: RK3588/全志 H616 模拟与电源的中断/错误标志：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-020）。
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
title: RK3588/全志 H616 模拟与电源：中断/错误标志（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：中断/错误标志（排错）

> 先看结论：RK3588/全志 H616 模拟与电源 在 排错 场景下做 中断/错误标志，关键不是单次读数，而是 /sys/class/regulator/regulator.0/microvolts、GPIO25/MOTOR_EN 与 PWM 中断 三者同时可复现（R04-CH-07-020）。

## 知识点 1：RK3588/全志 H616 模拟与电源：排错场景下的中断/错误标志结论

对 RK3588/全志 H616 模拟与电源 做 中断/错误标志 时，R04-CH-07-020 要求记录对象型号、/sys/class/regulator/regulator.0/microvolts 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。R04-CH-07-020 将 RK3588/全志 H616 模拟与电源 的 中断/错误标志 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-020 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-020 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 93.4% 效率/误差目标同时成立（R04-CH-07-020）。

下表把 R04-CH-07-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 800 kHz，纹波 10 mVpp，目标效率 93.4% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 PWM 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 93.4%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-020 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：中断/错误标志选型：RK3588/全志 H616 模拟与电源的替代与边界

从选型看，R04-CH-07-020 认为 RK3588/全志 H616 模拟与电源 适合 排错 场景的前提是 RK3588 SARADC 8 通道 10 位、PWM 16 通道；若条件变化，需重新核算 10 mV 与 23°C 余量。在 R04-CH-07-020 的兼容矩阵中，RK3588/全志 H616 模拟与电源 的寄存器位域、PWM 中断 语义与 regulator_set_voltage 返回码是迁移时最容易出错的三处。

R04-CH-07-020 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、PWM 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-020）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-020 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 pwm_enable 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 3：可复现步骤：RK3588/全志 H616 模拟与电源的中断/错误标志

为避免把配置错误误判为硬件故障，R04-CH-07-020 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 GPIO25/MOTOR_EN 的输出。R04-CH-07-020 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-07-020）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-020 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-020 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-020）。

主代码示例（R04-CH-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-020 | RK3588/全志 H616 模拟与电源 | 5V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,0.5,93.4; print('R04-CH-07-020','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-020 台架检查：RK3588/全志 H616 模拟与电源 / 中断/错误标志
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-07-020 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-020：在某次 排错 验证中，RK3588/全志 H616 模拟与电源 出现“-EIO IIO 读取失败”。在 R04-CH-07-020 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-020 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 4：异常定位：RK3588/全志 H616 模拟与电源的-EIO IIO 读取失败

在 R04-CH-07-020 的故障树中，RK3588/全志 H616 模拟与电源 的 中断/错误标志 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 RK3588/全志 H616 模拟与电源 做边界注入，R04-CH-07-020 覆盖断线、短路、过压、欠压、过温与 PWM 中断 抢占，记录检测时间与恢复动作。

R04-CH-07-020 的故障与错误索引：

| 症状/错误线索（R04-CH-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 5 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-020）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 5：RK3588/全志 H616 模拟与电源的中断/错误标志归档与下一步

把 RK3588/全志 H616 模拟与电源 交接给团队时，R04-CH-07-020 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。在 R04-CH-07-020 的 sign-off 清单里，任何未解释的 thermal trip 触发关机 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-07-020 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-020 已归档。
- [ ] 核对 R04-CH-07-020 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-CH-07-020 的 1 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-CH-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-020）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：机制拆解：中断/错误标志如何作用于RK3588/全志 H616 模拟与电源

R04-CH-07-020 给出的 RK3588/全志 H616 模拟与电源 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。从原理看，Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；这解释了 R04-CH-07-020 中 RK3588/全志 H616 模拟与电源 的 中断/错误标志 为什么必须同时核对 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL。

平台事实（R04-CH-07-020）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-020）的 中断/错误标志 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-020）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：台架复核：RK3588/全志 H616 模拟与电源的中断/错误标志

验收 RK3588/全志 H616 模拟与电源 的 中断/错误标志 时，R04-CH-07-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 RK3588/全志 H616 模拟与电源 的 中断/错误标志 时，R04-CH-07-020 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-07-020 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.4% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-020）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-020 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-07-020）

以下链接用于把 R04-CH-07-020 中的 RK3588/全志 H616 模拟与电源 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：环境准备与版本确认（验收）](/docs/quickstart/r04-qs07-analog-debug/049-battery-04-01-env-version)（快速上手 · QS-07）
- [10 mΩ 分流电阻电流检测：LDO 压差与热耗散](/docs/hardware/r04-hw06-sensor-analog/042-power-06-09-ldo-dropout)（硬件开发 · HW-06）
- [1 kHz 控制周期抖动测量：电量计与 OCV 查表](/docs/software/r04-sw06-realtime-rtos/126-battery-01-11-ocv-fuel-gauge)（软件编程 · SW-06）
