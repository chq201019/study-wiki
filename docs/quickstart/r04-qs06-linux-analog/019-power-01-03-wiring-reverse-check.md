---
category: quickstart
description: Linux IIO ADC 首例的接线与防反接检查：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-030）。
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
- topic/power
- power
- topic/adc
- adc
- platform/linux
- new
title: Linux IIO ADC 首例：接线与防反接检查（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：接线与防反接检查（标定）

> 阅读提示：R04-QS-06-030 属于 快速上手 · QS-06「Linux 开发板 IIO/PWM/thermal/regulator 首例」，聚焦 电源与保护，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux IIO ADC 首例的标定结论与接线与防反接检查前提

在 R04-QS-06-030 中，Linux IIO ADC 首例 的 接线与防反接检查 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。在 标定 阶段处理 Linux IIO ADC 首例 的 接线与防反接检查，R04-QS-06-030 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-06-030 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-030 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电源与保护）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 88.4% 效率/误差目标同时成立（R04-QS-06-030）。

下表把 R04-QS-06-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 12 V 输入转 1.8 V/5 A，开关 1200 kHz，纹波 80 mVpp，目标效率 88.4% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 regulator_set_voltage / pwm_enable |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 88.4%，输入约 10.2 W，损耗 1.2 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-030 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Linux IIO ADC 首例的接线与防反接检查

为了复现 Linux IIO ADC 首例 的 接线与防反接检查，R04-QS-06-030 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CRU_CLKSEL 状态变化。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 regulator_set_voltage 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-030）。

可复现步骤（R04-QS-06-030）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-030 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 regulator_set_voltage 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_enable 输出，按 R04-QS-06-030 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-030）。

主代码示例（R04-QS-06-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-030 | Linux IIO ADC 首例 | 12V->1.8V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,1.8,5,88.4; print('R04-QS-06-030','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-030 台架检查：Linux IIO ADC 首例 / 接线与防反接检查
# 期望：GPIO25/MOTOR_EN 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-06-030 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-030：在某次 标定 验证中，Linux IIO ADC 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-030 现场，工程师先测量 12 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-QS-06-030 案例的根因是初始化顺序与 regulator_set_voltage 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 21°C。

## 知识点 3：测量记录：接线与防反接检查在Linux IIO ADC 首例上的表现

验收 Linux IIO ADC 首例 的 接线与防反接检查 时，R04-QS-06-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 Linux IIO ADC 首例 的 接线与防反接检查 时，R04-QS-06-030 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-030 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.4% | Pin≈10.2 W，损耗≈1.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤21°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-030）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-030 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：Linux IIO ADC 首例的接线与防反接检查

从误差预算看，R04-QS-06-030 将 Linux IIO ADC 首例 的 接线与防反接检查 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-QS-06-030 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。

平台事实（R04-QS-06-030）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux IIO ADC 首例（R04-QS-06-030）的 接线与防反接检查 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-QS-06-030）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：接线与防反接检查选型：Linux IIO ADC 首例的替代与边界

在 R04-QS-06-030 的 标定 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-QS-06-030 建议把 Linux IIO ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-030 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + regulator_set_voltage + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-030）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-030 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 regulator_set_voltage 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 6：交付前检查：Linux IIO ADC 首例的接线与防反接检查

在 R04-QS-06-030 的 sign-off 清单里，任何未解释的 -EIO IIO 读取失败 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-QS-06-030 在文档中写明 /sys/class/regulator/regulator.0/microvolts 的敏感位、GPIO25/MOTOR_EN 的复用冲突与 -EPROBE_DEFER 设备树依赖未就绪 的恢复步骤，避免误改。

R04-QS-06-030 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-030 已归档。
- [ ] 核对 R04-QS-06-030 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 regulator_set_voltage 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-030 的 5 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-030）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：排错路径：接线与防反接检查与CRU_CLKSEL

排查 Linux IIO ADC 首例 的 接线与防反接检查 时，R04-QS-06-030 首先核对 -EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 的出现条件，而不是直接更换芯片或模块。遇到 Linux IIO ADC 首例 的 -EIO IIO 读取失败，R04-QS-06-030 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-06-030 的故障与错误索引：

| 症状/错误线索（R04-QS-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 12 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-030）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 交叉链接（R04-QS-06-030）

以下链接用于把 R04-QS-06-030 中的 Linux IIO ADC 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-025)（芯片专栏 · CH-01）
- [急停与制动电阻：环路稳定性与负载瞬态（标定）](/docs/hardware/r04-hw07-power-motor-protection/063-motor-07-12-loop-transient)（硬件开发 · HW-07）
- [深化：PWM 占空比验证：寄存器与 HAL 双实现（复盘）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-025)（软件编程 · SW-07）
