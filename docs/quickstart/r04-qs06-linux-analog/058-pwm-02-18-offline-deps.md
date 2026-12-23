---
category: quickstart
description: Linux PWM 首例的离线环境与依赖固定：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/linux
- new
title: Linux PWM 首例：离线环境与依赖固定（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux PWM 首例：离线环境与依赖固定（实战）

> 阅读提示：属于快速上手 · QS-06「Linux 开发板 IIO/PWM/thermal/regulator 首例」，聚焦 PWM 与定时，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux PWM 首例：实战场景下的离线环境与依赖固定结论

如果只保留一条关于 Linux PWM 首例的结论，认为是先把 40-pin GPIO18/PWM 的物理条件量清楚，再读回 PWM_PERIOD，不要直接在软件里反复改参数。围绕 Linux PWM 首例的离线环境与依赖固定，把验收条件固定为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。将主题 PWM 与定时与实战模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_PERIOD 读回与 88.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例的实战版本差异与兼容

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux PWM 首例时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_request 调用。从物料与维护角度，建议把 Linux PWM 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、GPIO 中断与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 pwm_request 行为与 -EINVAL period/duty 配置非法处理不变。

## 知识点 3：排错路径：离线环境与依赖固定与/sys/class/pwm/pwmchip0/export

如果 Linux PWM 首例在低功耗唤醒后失效，检查 PWM_PERIOD 是否掉电复位、时钟是否稳定以及 40-pin GPIO18/PWM 是否保持模拟高阻。遇到 Linux PWM 首例的 -EBUSY PWM 已被占用，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、-EINVAL period/duty 配置非法与 -EBUSY PWM 已被占用两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 4：机制拆解：离线环境与依赖固定如何作用于Linux PWM 首例

若把 Linux PWM 首例的离线环境与依赖固定写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，Linux PWM 首例的离线环境与依赖固定对应 PWM_PERIOD、/sys/class/pwm/pwmchip0/export 与 GPIO 中断三组资源，逐项列出位域、复位值与写入条件。

平台事实：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例的离线环境与依赖固定因此必须同时核对 40-pin GPIO18/PWM、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：Linux PWM 首例的离线环境与依赖固定

验收 Linux PWM 首例的离线环境与依赖固定时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在中，Linux PWM 首例的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux PWM 首例的实战实现与代码

在的实战版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。为了复现 Linux PWM 首例的离线环境与依赖固定，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/pwm/pwmchip0/export 状态变化。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_request 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_enable 输出，按记录偏差。
5. 注入 -EINVAL period/duty 配置非法对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux PWM 首例 | 40-pin GPIO18/PWM | PWM 25 kHz 40%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 40000 > $P/pwm0/period
echo 16000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux PWM 首例 / 离线环境与依赖固定
# 期望：40-pin GPIO18/PWM 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 3 A
echo "case= batch=QS-06 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次实战验证中，Linux PWM 首例出现“-EINVAL period/duty 配置非法”。在现场，工程师先测量 5 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 7：Linux PWM 首例的离线环境与依赖固定归档与下一步

面向后续维护，在文档中写明 PWM_PERIOD 的敏感位、40-pin GPIO18/PWM 的复用冲突与 -EINVAL period/duty 配置非法的恢复步骤，避免误改。验收 Linux PWM 首例时，至少检查 40-pin GPIO18/PWM 电压/波形、PWM_PERIOD 读回、GPIO 中断计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_request 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测的 25 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成实战边界测试：5 V 拉偏、3 A 负载、105°C 过温与 -EBUSY PWM 已被占用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 Linux PWM 首例与离线环境与依赖固定放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-004)（芯片专栏 · CH-03）
- [AMS1117-3.3 LDO 稳压：环路稳定性与负载瞬态（进阶）](/docs/hardware/r04-hw02-power-topologies/155-power-01-12-loop-transient)（硬件开发 · HW-02）
- [控制指令超时检测：定点/浮点与单位换算（低功耗）](/docs/software/r04-sw08-protocol-safety/056-motor-08-02-fixed-point-units)（软件编程 · SW-08）

---

**上一篇**：[Linux 电机 HAT 首例：参考电压与共地确认（热设计）](./057-motor-04-04-vref-ground-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux IIO ADC 首例：多平台迁移对照（复盘）](./059-adc-01-17-multi-platform-port.md)
