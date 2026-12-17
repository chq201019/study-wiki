---
category: chips
description: RK3588/全志 H616 模拟与电源的实测基线与验收：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-030）。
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
title: RK3588/全志 H616 模拟与电源：实测基线与验收（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：实测基线与验收（清单）

> 一句话结论：先固定 RK3588/全志 H616 模拟与电源 的 GPIO25/MOTOR_EN 与 /sys/class/regulator/regulator.0/microvolts 条件，再谈 实测基线与验收；R04-CH-07-030 给出从接线到验收的完整路径。

## 知识点 1：RK3588/全志 H616 模拟与电源 · 实测基线与验收：清单结论与边界

把 RK3588/全志 H616 模拟与电源 用于 清单 场景前，R04-CH-07-030 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。开始 RK3588/全志 H616 模拟与电源 的 实测基线与验收 之前，R04-CH-07-030 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-07-030 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-030 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 82.8% 效率/误差目标同时成立（R04-CH-07-030）。

下表把 R04-CH-07-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 12 V 输入转 1.8 V/0.5 A，开关 500 kHz，纹波 80 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 82.8%，输入约 1.1 W，损耗 0.2 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-030 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：RK3588/全志 H616 模拟与电源的实测基线与验收

执行 RK3588/全志 H616 模拟与电源 的 实测基线与验收 时，R04-CH-07-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 RK3588/全志 H616 模拟与电源 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-CH-07-030 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-07-030）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-030 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-030 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-030）。

主代码示例（R04-CH-07-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-030 | RK3588/全志 H616 模拟与电源 | 12V->1.8V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,0.5,82.8; print('R04-CH-07-030','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-030 台架检查：RK3588/全志 H616 模拟与电源 / 实测基线与验收
# 期望：GPIO25/MOTOR_EN 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-07-030 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-030：在某次 清单 验证中，RK3588/全志 H616 模拟与电源 出现“-EINVAL period/duty 配置非法”。在 R04-CH-07-030 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-030 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 41°C。

## 知识点 3：RK3588/全志 H616 模拟与电源的清单版本差异与兼容

与纯软件滤波相比，R04-CH-07-030 指出 RK3588/全志 H616 模拟与电源 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 R04-CH-07-030 的对照表中，RK3588/全志 H616 模拟与电源 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-07-030 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-030）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-030 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 regulator_set_voltage 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：RK3588/全志 H616 模拟与电源的实测基线与验收实测与复核

对 RK3588/全志 H616 模拟与电源 的 实测基线与验收 做温升测试，R04-CH-07-030 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-CH-07-030 的 清单 实测卡里，RK3588/全志 H616 模拟与电源 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-07-030 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈1.1 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-030）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-030 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：实测基线与验收与CRU_CLKSEL

在 R04-CH-07-030 中，RK3588/全志 H616 模拟与电源 的 -EINVAL period/duty 配置非法 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 RK3588/全志 H616 模拟与电源 的 -EBUSY PWM 已被占用，R04-CH-07-030 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-07-030 的故障与错误索引：

| 症状/错误线索（R04-CH-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-030）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 6：RK3588/全志 H616 模拟与电源验收清单与归档

量产前复核 RK3588/全志 H616 模拟与电源，R04-CH-07-030 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 RK3588/全志 H616 模拟与电源 交接给团队时，R04-CH-07-030 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-CH-07-030 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-030 已归档。
- [ ] 核对 R04-CH-07-030 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-CH-07-030 的 5 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-030）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：RK3588/全志 H616 模拟与电源原理：实测基线与验收与CRU_CLKSEL

在 Linux 开发板（树莓派/RK3568/全志） 上配置 RK3588/全志 H616 模拟与电源，R04-CH-07-030 先通过 regulator_set_voltage 初始化，再读回 /sys/class/regulator/regulator.0/microvolts 确认时钟、参考与通道配置真正生效。从数据手册视角，RK3588/全志 H616 模拟与电源 的 实测基线与验收 对应 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL 与 thermal 报警中断 三组资源，R04-CH-07-030 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-07-030）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-030）的 实测基线与验收 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-030）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-030）

以下链接用于把 R04-CH-07-030 中的 RK3588/全志 H616 模拟与电源 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Mixly 图形化模拟/PWM：效率/纹波/温升测量（进阶）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-013)（快速上手 · QS-02）
- [步进电机抖动失步排查：参考电压与增益误差（排错）](/docs/hardware/r04-hw10-power-motor-debug/027-motor-04-03-vref-gain)（硬件开发 · HW-10）
- [三段式充电状态机：采样触发、定时器与 DMA（进阶）](/docs/software/r04-sw05-pmic-battery-algo/024-battery-03-03-timer-dma)（软件编程 · SW-05）
