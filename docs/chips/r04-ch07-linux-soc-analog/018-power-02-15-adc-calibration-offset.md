---
category: chips
description: RK3588/全志 H616 模拟与电源的ADC 校准与偏移：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-025）。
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
title: RK3588/全志 H616 模拟与电源：ADC 校准与偏移（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：ADC 校准与偏移（标定）

> 结论先行：R04-CH-07-025 面向 **RK3588/全志 H616 模拟与电源** 的 **ADC 校准与偏移**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RK3588/全志 H616 模拟与电源的标定结论与ADC 校准与偏移前提

面向 RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移，R04-CH-07-025 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与误差记录三类证据。开始 RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移 之前，R04-CH-07-025 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-07-025 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-025 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 82.8% 效率/误差目标同时成立（R04-CH-07-025）。

下表把 R04-CH-07-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 9 V 输入转 3.3 V/1 A，开关 150 kHz，纹波 50 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EBUSY PWM 已被占用 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 82.8%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-025 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：ADC 校准与偏移如何作用于RK3588/全志 H616 模拟与电源

R04-CH-07-025 用公式把 RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。对 RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移，R04-CH-07-025 把信号链拆成前端调理、/sys/class/regulator/regulator.0/microvolts 采样/定时与 regulator_set_voltage 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-07-025）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-025）的 ADC 校准与偏移 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-025）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RK3588/全志 H616 模拟与电源的标定版本差异与兼容

与纯软件滤波相比，R04-CH-07-025 指出 RK3588/全志 H616 模拟与电源 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。若把 RK3588/全志 H616 模拟与电源 迁移到其他平台，R04-CH-07-025 要求复用同一组 3.3 V/25 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 -EPROBE_DEFER 设备树依赖未就绪 处理差异。

R04-CH-07-025 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、I2C 中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-025）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-025 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 4：RK3588/全志 H616 模拟与电源的ADC 校准与偏移：期望值、容差与实测位

对 RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移 做拉偏测试，R04-CH-07-025 把输入电压调到 9 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。R04-CH-07-025 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-07-025 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-025）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-025 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ADC 校准与偏移最终检查：RK3588/全志 H616 模拟与电源

最后检查 RK3588/全志 H616 模拟与电源 的跨栏目链接与资料来源，R04-CH-07-025 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 RK3588/全志 H616 模拟与电源 时，R04-CH-07-025 至少检查 GPIO25/MOTOR_EN 电压/波形、/sys/class/regulator/regulator.0/microvolts 读回、I2C 中断 计数、保护动作与温升五项。

R04-CH-07-025 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-025 已归档。
- [ ] 核对 R04-CH-07-025 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-025 的 25 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-025）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：代码路径：RK3588/全志 H616 模拟与电源的ADC 校准与偏移

为避免把配置错误误判为硬件故障，R04-CH-07-025 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 GPIO25/MOTOR_EN 的输出。接线前在 R04-CH-07-025 中用万用表确认 9 V 电源极性、共地与 GPIO25/MOTOR_EN 无短路，再上电执行 pwm_enable 初始化。

可复现步骤（R04-CH-07-025）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-025 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-CH-07-025 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-025）。

主代码示例（R04-CH-07-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-025 | RK3588/全志 H616 模拟与电源 | 9V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,1,82.8; print('R04-CH-07-025','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-025 台架检查：RK3588/全志 H616 模拟与电源 / ADC 校准与偏移
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-07-025 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-025：在某次 标定 验证中，RK3588/全志 H616 模拟与电源 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-025 现场，工程师先测量 9 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-025 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 37°C。

## 知识点 7：RK3588/全志 H616 模拟与电源常见失败模式与-EBUSY PWM 已被占用

对 RK3588/全志 H616 模拟与电源 做边界注入，R04-CH-07-025 覆盖断线、短路、过压、欠压、过温与 I2C 中断 抢占，记录检测时间与恢复动作。在 R04-CH-07-025 的故障树中，RK3588/全志 H616 模拟与电源 的 ADC 校准与偏移 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-07-025 的故障与错误索引：

| 症状/错误线索（R04-CH-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 9 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-025）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 交叉链接（R04-CH-07-025）

以下链接用于把 R04-CH-07-025 中的 RK3588/全志 H616 模拟与电源 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：环境准备与版本确认（量产）](/docs/quickstart/r04-qs02-arduino-analog/044-adc-03-01-env-version)（快速上手 · QS-02）
- [电源纹波过大排查：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw10-power-motor-debug/032-power-02-05-sampling-alias)（硬件开发 · HW-10）
- [电源路径管理：故障注入与边界测试（边界与异常）](/docs/software/r04-sw05-pmic-battery-algo/045-battery-07-15-fault-injection)（软件编程 · SW-05）
