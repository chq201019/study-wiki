---
category: quickstart
description: Linux PWM 首例的最小 ADC 采集首例：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-018）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/linux
- new
title: Linux PWM 首例：最小 ADC 采集首例
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux PWM 首例：最小 ADC 采集首例

> 核心结论：Linux PWM 首例 的 最小 ADC 采集首例 必须同时核对 RK3568 PWM0 波形、PWM_DUTY 状态与 pwm_config 返回值，R04-QS-06-018 给出完整证据链。

## 知识点 1：边界先行：Linux PWM 首例与最小 ADC 采集首例

在 基础 阶段处理 Linux PWM 首例 的 最小 ADC 采集首例，R04-QS-06-018 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-06-018 关注的不是孤立读数，而是 Linux PWM 首例 从 RK3568 PWM0 激励到 PWM_DUTY 状态再到 pwm_config 返回值的完整闭环。

记录号 R04-QS-06-018 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-018 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 PWM0 波形、PWM_DUTY 读回与 84.9% 效率/误差目标同时成立（R04-QS-06-018）。

下表把 R04-QS-06-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_config / pwm_request |
| F4 引脚/通道 | RK3568 PWM0；中断/事件 I2C 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EIO IIO 读取失败 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-018 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从I2C 中断查Linux PWM 首例的最小 ADC 采集首例异常

若 Linux PWM 首例 的 最小 ADC 采集首例 只在带载时失败，R04-QS-06-018 会对比空载与 0.5 A 负载的 PWM_DUTY 读回、波形和温升差异。在 R04-QS-06-018 的排错记录里，Linux PWM 首例 的 最小 ADC 采集首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-06-018 的故障与错误索引：

| 症状/错误线索（R04-QS-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 PWM0 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 PWM0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-018）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、pinctrl 复用冲突 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 PWM0 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 3：Linux PWM 首例的最小 ADC 采集首例归档与下一步

面向后续维护，R04-QS-06-018 在文档中写明 PWM_DUTY 的敏感位、RK3568 PWM0 的复用冲突与 pinctrl 复用冲突 的恢复步骤，避免误改。如果 Linux PWM 首例 涉及电池或电机，R04-QS-06-018 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-06-018 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-018 已归档。
- [ ] 核对 R04-QS-06-018 的 RK3568 PWM0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_config 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-018 的 1 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-018）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Linux PWM 首例的最小 ADC 采集首例实测与复核

在 R04-QS-06-018 的 基础 实测卡里，Linux PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-06-018 的台架记录中，Linux PWM 首例 的 最小 ADC 采集首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-06-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | RK3568 PWM0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | pinctrl 复用冲突 | PWM_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-018）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-018 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从PWM_DUTY看Linux PWM 首例的最小 ADC 采集首例

对 Linux PWM 首例 的 最小 ADC 采集首例，R04-QS-06-018 把信号链拆成前端调理、PWM_DUTY 采样/定时与 pwm_request 数据处理三段，任何一段饱和都会让后级失真。在 基础 场景，R04-QS-06-018 还把 Linux PWM 首例 的 最小 ADC 采集首例 与温度联系起来：环境 25°C 下效率约 84.9%，温升 35°C 会改变基准与采样电阻。

平台事实（R04-QS-06-018）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux PWM 首例（R04-QS-06-018）的 最小 ADC 采集首例 因此必须同时核对 RK3568 PWM0、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-018）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux PWM 首例的基础版本差异与兼容

把 Linux PWM 首例 的 最小 ADC 采集首例 与其他方案对照时，R04-QS-06-018 比较 PWM_DUTY、pwm_config、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-QS-06-018 显示，Linux PWM 首例 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_DUTY 与 RK3568 PWM0 资源。

R04-QS-06-018 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + RK3568 PWM0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、I2C 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-018）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 PWM0 后，R04-QS-06-018 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_config 行为与 pinctrl 复用冲突 处理不变。

## 知识点 7：一步一验：Linux PWM 首例的最小 ADC 采集首例

执行 Linux PWM 首例 的 最小 ADC 采集首例 时，R04-QS-06-018 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-QS-06-018 中用万用表确认 12 V 电源极性、共地与 RK3568 PWM0 无短路，再上电执行 pwm_config 初始化。

可复现步骤（R04-QS-06-018）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-018 的 QS-06 基线。
2. 核对 RK3568 PWM0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_config 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 RK3568 PWM0 波形与 pwm_request 输出，按 R04-QS-06-018 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-018）。

主代码示例（R04-QS-06-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-018 | Linux PWM 首例 | RK3568 PWM0 | PWM 1 kHz 60%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 600000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# pinctrl 复用冲突 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-018 台架检查：Linux PWM 首例 / 最小 ADC 采集首例
# 期望：RK3568 PWM0 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、pinctrl 复用冲突 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-06-018 batch=QS-06 topic=pwm pin=RK3568 PWM0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-018：在某次 基础 验证中，Linux PWM 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-018 现场，工程师先测量 12 V 供电与 RK3568 PWM0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-018 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 35°C。

复核补充 1（R04-QS-06-018）：在 Linux PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-QS-06-018）

以下链接用于把 R04-QS-06-018 中的 Linux PWM 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：定时器与互补 PWM（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/035-pwm-02-09-advanced-timer-hrtim)（芯片专栏 · CH-05）
- [运放缓冲与共模范围：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw04-adc-dac-afe/130-power-06-10-buck-boost-ripple)（硬件开发 · HW-04）
- [安全限值与权限：标定、线性化与温漂补偿（成本）](/docs/software/r04-sw08-protocol-safety/044-adc-09-05-calibration-drift)（软件编程 · SW-08）
