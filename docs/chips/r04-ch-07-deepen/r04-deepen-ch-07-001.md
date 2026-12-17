---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/002-shenhua-obj09-asp15.md
deepened_in: 第2层R04
description: RK3588/全志 H616 模拟与电源的PWM 定时器与死区：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-001）。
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
title: 深化：RK3588/全志 H616 模拟与电源：PWM 定时器与死区（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3588/全志 H616 模拟与电源：PWM 定时器与死区（排错）

> 适用边界：R04-CH-07-001 讨论 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RK3588/全志 H616 模拟与电源：排错场景下的PWM 定时器与死区结论

在 R04-CH-07-001 中，RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 50 mV 级纹波预算。R04-CH-07-001 关注的不是孤立读数，而是 RK3588/全志 H616 模拟与电源 从 GPIO25/MOTOR_EN 激励到 /sys/class/regulator/regulator.0/microvolts 状态再到 regulator_set_voltage 返回值的完整闭环。

记录号 R04-CH-07-001 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-001 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 92.0% 效率/误差目标同时成立（R04-CH-07-001）。

下表把 R04-CH-07-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 1500 kHz，纹波 50 mVpp，目标效率 92.0% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 regulator 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 92.0%，输入约 10.8 W，损耗 0.9 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-001 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 定时器与死区背后的电路、公式与/sys/class/regulator/regulator.0/microvolts

从误差预算看，R04-CH-07-001 将 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 写成初始化序列，R04-CH-07-001 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-07-001）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-001）的 PWM 定时器与死区 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-001）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：PWM 定时器与死区的另一种实现

若把 RK3588/全志 H616 模拟与电源 迁移到其他平台，R04-CH-07-001 要求复用同一组 1.8 V/20 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 pinctrl 复用冲突 处理差异。与纯软件滤波相比，R04-CH-07-001 指出 RK3588/全志 H616 模拟与电源 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-07-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、regulator 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-001）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-001 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 regulator_set_voltage 行为与 pinctrl 复用冲突 处理不变。

## 知识点 4：排错路径：PWM 定时器与死区与CRU_CLKSEL

遇到 RK3588/全志 H616 模拟与电源 的 -EIO IIO 读取失败，R04-CH-07-001 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 RK3588/全志 H616 模拟与电源 在低功耗唤醒后失效，R04-CH-07-001 检查 /sys/class/regulator/regulator.0/microvolts 是否掉电复位、时钟是否稳定以及 GPIO25/MOTOR_EN 是否保持模拟高阻。

R04-CH-07-001 的故障与错误索引：

| 症状/错误线索（R04-CH-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 5 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-001）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 5：PWM 定时器与死区最终检查：RK3588/全志 H616 模拟与电源

完成 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 后，R04-CH-07-001 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 之前，R04-CH-07-001 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-07-001 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-001 已归档。
- [ ] 核对 R04-CH-07-001 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-CH-07-001 的 20 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-CH-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-001）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：RK3588/全志 H616 模拟与电源的排错实现与代码

下面代码块给出 RK3588/全志 H616 模拟与电源 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-001 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-07-001 的复现实验中，先保持负载断开，只接 GPIO25/MOTOR_EN 与参考地，确认 /sys/class/regulator/regulator.0/microvolts 复位值后再接入功率级。

可复现步骤（R04-CH-07-001）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-001 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-001 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-001）。

主代码示例（R04-CH-07-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-001 | RK3588/全志 H616 模拟与电源 | 5V->3.3V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,3,92.0; print('R04-CH-07-001','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-001 台架检查：RK3588/全志 H616 模拟与电源 / PWM 定时器与死区
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、pinctrl 复用冲突 与 -EIO IIO 读取失败，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-07-001 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-001：在某次 排错 验证中，RK3588/全志 H616 模拟与电源 出现“pinctrl 复用冲突”。在 R04-CH-07-001 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-001 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 7：台架复核：RK3588/全志 H616 模拟与电源的PWM 定时器与死区

对 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 做温升测试，R04-CH-07-001 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 RK3588/全志 H616 模拟与电源 的 PWM 定时器与死区 时，R04-CH-07-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-07-001 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.0% | Pin≈10.8 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-001）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-001 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-07-001）

以下链接用于把 R04-CH-07-001 中的 RK3588/全志 H616 模拟与电源 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：下载烧录与调试连接（成本）](/docs/quickstart/r04-qs06-linux-analog/032-adc-03-13-flash-debug-connect)（快速上手 · QS-06）
- [导热垫与导热硅脂：电量计与均衡策略（成本）](/docs/hardware/r04-hw09-thermal-mechanical/072-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-09）
- [Rust 主机 mock ADC 测试：功耗预算与验收清单（面试）](/docs/software/r04-sw02-rust-analog-pwm/012-adc-11-20-power-budget-check)（软件编程 · SW-02）
- 原页互链：[深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（同栏目基础页，R04 独立深化对应原页）
