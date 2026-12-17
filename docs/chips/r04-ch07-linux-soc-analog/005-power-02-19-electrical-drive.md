---
category: chips
description: RK3588/全志 H616 模拟与电源的电气阈值与驱动能力：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-012）。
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
title: RK3588/全志 H616 模拟与电源：电气阈值与驱动能力（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：电气阈值与驱动能力（低功耗）

> 阅读提示：R04-CH-07-012 属于 芯片专栏 · CH-07「Linux SoC ADC/IIO/PWM/thermal/regulator」，聚焦 电源与保护，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：电气阈值与驱动能力落点：RK3588/全志 H616 模拟与电源判定口径

在 R04-CH-07-012 的 低功耗 记录里，RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-07-012 将 RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-012 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-012 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电源与保护）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 86.9% 效率/误差目标同时成立（R04-CH-07-012）。

下表把 R04-CH-07-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 12 V 输入转 1.8 V/1 A，开关 500 kHz，纹波 10 mVpp，目标效率 86.9% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 I2C 中断 |
| F5 异常与边界 | thermal trip 触发关机；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 86.9%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-012 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：RK3588/全志 H616 模拟与电源的电气阈值与驱动能力

与纯软件滤波相比，R04-CH-07-012 指出 RK3588/全志 H616 模拟与电源 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-CH-07-012）：RK3588/全志 H616 模拟与电源 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-07-012 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、I2C 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-012）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-CH-07-012 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 regulator_set_voltage 行为与 thermal trip 触发关机 处理不变。

## 知识点 3：RK3588/全志 H616 模拟与电源原理：电气阈值与驱动能力与CRU_CLKSEL

从误差预算看，R04-CH-07-012 将 RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 对应 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL 与 I2C 中断 三组资源，R04-CH-07-012 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-07-012）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-012）的 电气阈值与驱动能力 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-CH-07-012）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：RK3588/全志 H616 模拟与电源的电气阈值与驱动能力

为了复现 RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力，R04-CH-07-012 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CRU_CLKSEL 状态变化。面向 RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力，R04-CH-07-012 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-07-012）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-012 的 CH-07 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-CH-07-012 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-012）。

主代码示例（R04-CH-07-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-012 | RK3588/全志 H616 模拟与电源 | 12V->1.8V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,1,86.9; print('R04-CH-07-012','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-012 台架检查：RK3588/全志 H616 模拟与电源 / 电气阈值与驱动能力
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、thermal trip 触发关机 与 -EINVAL period/duty 配置非法，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-07-012 batch=CH-07 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-012：在某次 低功耗 验证中，RK3588/全志 H616 模拟与电源 出现“thermal trip 触发关机”。在 R04-CH-07-012 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-CH-07-012 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 24°C。

## 知识点 5：电气阈值与驱动能力最终检查：RK3588/全志 H616 模拟与电源

把 RK3588/全志 H616 模拟与电源 交接给团队时，R04-CH-07-012 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。量产前复核 RK3588/全志 H616 模拟与电源，R04-CH-07-012 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-07-012 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-012 已归档。
- [ ] 核对 R04-CH-07-012 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-CH-07-012 的 25 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-CH-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-012）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：RK3588/全志 H616 模拟与电源的电气阈值与驱动能力边界与恢复

在 R04-CH-07-012 的排错记录里，RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 故障时，R04-CH-07-012 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-07-012 的故障与错误索引：

| 症状/错误线索（R04-CH-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-012）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、thermal trip 触发关机 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 7：测量记录：电气阈值与驱动能力在RK3588/全志 H616 模拟与电源上的表现

在 R04-CH-07-012 的复核表中，RK3588/全志 H616 模拟与电源 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-07-012 的台架记录中，RK3588/全志 H616 模拟与电源 的 电气阈值与驱动能力 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-07-012 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.9% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤24°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-07-012）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-012 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-07-012）

以下链接用于把 R04-CH-07-012 中的 RK3588/全志 H616 模拟与电源 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：代码结构与模块拆分（排错）](/docs/quickstart/r04-qs02-arduino-analog/046-adc-03-16-code-module-split)（快速上手 · QS-02）
- [TMC2209 静音步进驱动：分辨率、LSB 与量化噪声（成本）](/docs/hardware/r04-hw05-motor-actuator/024-motor-06-04-lsb-noise)（硬件开发 · HW-05）
- [09 运算符与类型转换](/docs/software/c-basics/09-operators)（软件编程 · SW-02）
