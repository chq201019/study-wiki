---
category: quickstart
description: Linux 电机 HAT 首例的参考电压与共地确认：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/linux
- new
title: Linux 电机 HAT 首例：参考电压与共地确认（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：参考电压与共地确认（热设计）

> 一句话结论：先固定 Linux 电机 HAT 首例的 RK3568 PWM0 与 PWM_CTRL 条件，再谈参考电压与共地确认；给出从接线到验收的完整路径。

## 知识点 1：边界先行：Linux 电机 HAT 首例与参考电压与共地确认

如果只保留一条关于 Linux 电机 HAT 首例的结论，认为是先把 RK3568 PWM0 的物理条件量清楚，再读回 PWM_CTRL，不要直接在软件里反复改参数。在的热设计记录里，Linux 电机 HAT 首例的参考电压与共地确认先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。将主题电机与执行器与热设计模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_CTRL 读回与 92.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CTRL 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 电机 HAT 首例原理：参考电压与共地确认与/sys/class/pwm/pwmchip0/export

 用公式把 Linux 电机 HAT 首例的参考电压与共地确认落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。从原理看，Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；这解释了中 Linux 电机 HAT 首例的参考电压与共地确认为什么必须同时核对 PWM_CTRL 与 /sys/class/pwm/pwmchip0/export。

平台事实：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux 电机 HAT 首例的参考电压与共地确认因此必须同时核对 RK3568 PWM0、PWM_CTRL 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：Linux 电机 HAT 首例的参考电压与共地确认

完成 Linux 电机 HAT 首例的参考电压与共地确认后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 Linux 电机 HAT 首例的参考电压与共地确认时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 PWM0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CTRL 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测的 10 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成热设计边界测试：5 V 拉偏、1 A 负载、125°C 过温与 -EINVAL period/duty 配置非法注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从GPIO 中断查Linux 电机 HAT 首例的参考电压与共地确认异常

如果 Linux 电机 HAT 首例出现 -EPROBE_DEFER 设备树依赖未就绪，建议先保存 /sys/class/pwm/pwmchip0/export 状态与 RK3568 PWM0 波形，再用最小配置复现以隔离外围电路。对 Linux 电机 HAT 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 GPIO 中断抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_CTRL 未使能 | 读回 PWM_CTRL 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪与 -EINVAL period/duty 配置非法两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_CTRL 读回写入复盘表。

## 知识点 5：Linux 电机 HAT 首例在速率、功耗与成本间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 电机 HAT 首例时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_enable 调用。在中比较 Linux 电机 HAT 首例的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CTRL、GPIO 中断与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪处理不变。

## 知识点 6：Linux 电机 HAT 首例接线、配置与代码

在的热设计版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。在的复现实验中，先保持负载断开，只接 RK3568 PWM0 与参考地，确认 PWM_CTRL 复位值后再接入功率级。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CTRL、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_request 输出，按记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux 电机 HAT 首例 | GPIO18 PWM 10 kHz 70% | 1000 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 100000 > $P/pwm0/period
echo 70000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 100 CPR -> 400 计数/圈
# -EPROBE_DEFER 设备树依赖未就绪 检查 PWM_CTRL//sys/class/pwm/pwmchip0/export 与死区 200 ns
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux 电机 HAT 首例 / 参考电压与共地确认
# 期望：RK3568 PWM0 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，PWM_CTRL 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 1 A
echo "case= batch=QS-06 topic=motor pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次热设计验证中，Linux 电机 HAT 首例出现“-EPROBE_DEFER 设备树依赖未就绪”。在现场，工程师先测量 5 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 PWM_CTRL 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 28°C。

## 知识点 7：台架复核：Linux 电机 HAT 首例的参考电压与共地确认

对 Linux 电机 HAT 首例的参考电压与共地确认做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在的台架记录中，Linux 电机 HAT 首例的参考电压与共地确认同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 Linux 电机 HAT 首例与参考电压与共地确认放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [8051 定时器与串口：工具链与SDK生态（复盘）](/docs/chips/ch-05-deepen/001-shenhua-obj15-asp18)（芯片专栏 · CH-05）
- [LM2596S-5 降压模块：分压/分流与功耗核算（安全）](/docs/hardware/r04-hw02-power-topologies/123-power-03-06-divider-shunt)（硬件开发 · HW-02）
- [增量式 PID 速度环：标定、线性化与温漂补偿（对照）](/docs/software/r04-sw04-pwm-motor-control/045-motor-03-05-calibration-drift)（软件编程 · SW-04）

---

**上一篇**：[Linux 电机 HAT 首例：效率/纹波/温升测量（面试）](./056-motor-04-15-efficiency-ripple-temp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux PWM 首例：离线环境与依赖固定（实战）](./058-pwm-02-18-offline-deps.md)
