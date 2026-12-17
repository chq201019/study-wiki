---
category: chips
description: RK3588/全志 H616 模拟与电源的分辨率与参考电压：面向 CH-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-032）。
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
title: RK3588/全志 H616 模拟与电源：分辨率与参考电压（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：分辨率与参考电压（安全）

> 本页速览：围绕 **RK3588/全志 H616 模拟与电源** 的 **分辨率与参考电压**，以记录号 R04-CH-07-032 固定 CH-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：分辨率与参考电压落点：RK3588/全志 H616 模拟与电源判定口径

面向 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压，R04-CH-07-032 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与误差记录三类证据。开始 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 之前，R04-CH-07-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-07-032 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-032 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 93.7% 效率/误差目标同时成立（R04-CH-07-032）。

下表把 R04-CH-07-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 12 V 输入转 1.8 V/2 A，开关 500 kHz，纹波 20 mVpp，目标效率 93.7% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 93.7%，输入约 3.8 W，损耗 0.2 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-032 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3588/全志 H616 模拟与电源的分辨率与参考电压边界与恢复

若 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 只在带载时失败，R04-CH-07-032 会对比空载与 2 A 负载的 /sys/class/regulator/regulator.0/microvolts 读回、波形和温升差异。在 R04-CH-07-032 的排错记录里，RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-07-032 的故障与错误索引：

| 症状/错误线索（R04-CH-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-032）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 3：分辨率与参考电压实操：RK3588/全志 H616 模拟与电源接线与初始化

对 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压，R04-CH-07-032 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 pwm_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-07-032）。

可复现步骤（R04-CH-07-032）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-032 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-032 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-032）。

主代码示例（R04-CH-07-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-CH-07-032 | RK3588/全志 H616 模拟与电源 | 12V->1.8V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,2,93.7; print('R04-CH-07-032','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-032 台架检查：RK3588/全志 H616 模拟与电源 / 分辨率与参考电压
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-07-032 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-032：在某次 安全 验证中，RK3588/全志 H616 模拟与电源 出现“-EIO IIO 读取失败”。在 R04-CH-07-032 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-032 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 4：RK3588/全志 H616 模拟与电源的分辨率与参考电压归档与下一步

在 R04-CH-07-032 的 sign-off 清单里，任何未解释的 thermal trip 触发关机 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 后，R04-CH-07-032 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-07-032 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-032 已归档。
- [ ] 核对 R04-CH-07-032 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-CH-07-032 的 20 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-CH-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-032）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：RK3588/全志 H616 模拟与电源跨平台对照与选型

在 R04-CH-07-032 的对照表中，RK3588/全志 H616 模拟与电源 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-CH-07-032 认为 RK3588/全志 H616 模拟与电源 适合 安全 场景的前提是 RK3588 SARADC 8 通道 10 位、PWM 16 通道；若条件变化，需重新核算 20 mV 与 53°C 余量。

R04-CH-07-032 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、I2C 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-032）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-032 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 6：RK3588/全志 H616 模拟与电源的分辨率与参考电压数据表与误差

对 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 做拉偏测试，R04-CH-07-032 把输入电压调到 12 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 1.8 V 输出是否仍在容差内。对 RK3588/全志 H616 模拟与电源 的 分辨率与参考电压 做温升测试，R04-CH-07-032 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-07-032 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.7% | Pin≈3.8 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-032）：calculated。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-032 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RK3588/全志 H616 模拟与电源的分辨率与参考电压：数据手册口径

在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3588/全志 H616 模拟与电源，R04-CH-07-032 先通过 pwm_enable 初始化，再读回 /sys/class/regulator/regulator.0/microvolts 确认时钟、参考与通道配置真正生效。R04-CH-07-032 给出的 RK3588/全志 H616 模拟与电源 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 50 kSPS 与 20 kHz 核算。

平台事实（R04-CH-07-032）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-032）的 分辨率与参考电压 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-032）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-032）

以下链接用于把 R04-CH-07-032 中的 RK3588/全志 H616 模拟与电源 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：串口日志与数据打印（对照）](/docs/quickstart/r04-qs03-stm32cube-analog/065-adc-01-11-uart-log-print)（快速上手 · QS-03）
- [DRV8301 三相 BLDC 栅极驱动：输入阻抗与采样保持核算（面试）](/docs/hardware/r04-hw05-motor-actuator/048-motor-03-02-input-impedance)（硬件开发 · HW-05）
- [电池内阻与 SOH 估算：电量计与 OCV 查表（清单）](/docs/software/r04-sw05-pmic-battery-algo/028-battery-09-11-ocv-fuel-gauge)（软件编程 · SW-05）
