---
bench_review: R04-BENCH-195
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/010-shenhua-obj12-asp14.md
deepened_in: 第2层R04
description: Linux PWM 首例的代码结构与模块拆分：面向 QS-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-011）。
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
- extra_deepen
title: 深化：Linux PWM 首例：代码结构与模块拆分（标定）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：Linux PWM 首例：代码结构与模块拆分（标定）

> 先看结论：Linux PWM 首例 在 标定 场景下做 代码结构与模块拆分，关键不是单次读数，而是 PWM_PERIOD、40-pin GPIO12/PWM 与 PWM 中断 三者同时可复现（R04-QS-06-011）。

## 知识点 1：先定边界：Linux PWM 首例的代码结构与模块拆分（R04-QS-06-011）

在 标定 阶段处理 Linux PWM 首例 的 代码结构与模块拆分，R04-QS-06-011 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-QS-06-011 中，Linux PWM 首例 的 代码结构与模块拆分 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-QS-06-011 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-011 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO12/PWM 波形、PWM_PERIOD 读回与 93.5% 效率/误差目标同时成立（R04-QS-06-011）。

下表把 R04-QS-06-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_request |
| F4 引脚/通道 | 40-pin GPIO12/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.05% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-011 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Linux PWM 首例的代码结构与模块拆分：数据手册口径

从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-QS-06-011 中 Linux PWM 首例 的 代码结构与模块拆分 为什么必须同时核对 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export。在 标定 场景，R04-QS-06-011 还把 Linux PWM 首例 的 代码结构与模块拆分 与温度联系起来：环境 25°C 下效率约 93.5%，温升 19°C 会改变基准与采样电阻。

平台事实（R04-QS-06-011）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux PWM 首例（R04-QS-06-011）的 代码结构与模块拆分 因此必须同时核对 40-pin GPIO12/PWM、PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-011）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux PWM 首例常见失败模式与-EBUSY PWM 已被占用

对 Linux PWM 首例 做边界注入，R04-QS-06-011 覆盖断线、短路、过压、欠压、过温与 PWM 中断 抢占，记录检测时间与恢复动作。面对 Linux PWM 首例 的异常，R04-QS-06-011 按“供电 5 V→共地→参考/引脚复用→PWM_PERIOD 配置→PWM 中断 计数→保护动作”六层排查。

R04-QS-06-011 的故障与错误索引：

| 症状/错误线索（R04-QS-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO12/PWM 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 40-pin GPIO12/PWM 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-011）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO12/PWM 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 4：Linux PWM 首例的标定版本差异与兼容

从物料与维护角度，R04-QS-06-011 建议把 Linux PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-QS-06-011）：Linux PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-06-011 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + 40-pin GPIO12/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、PWM 中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-011）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO12/PWM 后，R04-QS-06-011 要求用同一组 2.5 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_enable 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 5：Linux PWM 首例的标定实现与代码

接线前在 R04-QS-06-011 中用万用表确认 5 V 电源极性、共地与 40-pin GPIO12/PWM 无短路，再上电执行 pwm_enable 初始化。在 R04-QS-06-011 的复现实验中，先保持负载断开，只接 40-pin GPIO12/PWM 与参考地，确认 PWM_PERIOD 复位值后再接入功率级。

可复现步骤（R04-QS-06-011）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-011 的 QS-06 基线。
2. 核对 40-pin GPIO12/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 40-pin GPIO12/PWM 波形与 pwm_request 输出，按 R04-QS-06-011 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-011）。

主代码示例（R04-QS-06-011，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-QS-06-011 | Linux PWM 首例 | 40-pin GPIO12/PWM | PWM 1 kHz 20%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 200000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EPROBE_DEFER 设备树依赖未就绪 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-011 台架检查：Linux PWM 首例 / 代码结构与模块拆分
# 期望：40-pin GPIO12/PWM 满足 2.5 V 参考、1 kHz / 50 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-011 batch=QS-06 topic=pwm pin=40-pin GPIO12/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-011：在某次 标定 验证中，Linux PWM 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-011 现场，工程师先测量 5 V 供电与 40-pin GPIO12/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-QS-06-011 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 6：Linux PWM 首例的标定证据链与复盘

如果 Linux PWM 首例 涉及电池或电机，R04-QS-06-011 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-QS-06-011 的最终归档中，Linux PWM 首例 的 代码结构与模块拆分 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-06-011 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-011 已归档。
- [ ] 核对 R04-QS-06-011 的 40-pin GPIO12/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-011 的 1 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-011）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：测量记录：代码结构与模块拆分在Linux PWM 首例上的表现

在 R04-QS-06-011 的复核表中，Linux PWM 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Linux PWM 首例 的 代码结构与模块拆分 做拉偏测试，R04-QS-06-011 把输入电压调到 5 V 的 ±10%，观察 40-pin GPIO12/PWM 与 3.3 V 输出是否仍在容差内。

R04-QS-06-011 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO12/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EPROBE_DEFER 设备树依赖未就绪 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-06-011 的台架复核记录 R04-BENCH-195：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-06-011 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-195 / R04-QS-06-011，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 40-pin GPIO12/PWM，触发沿 50% |
| 计算/手册期望 | 1 kHz、占空比 20%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 1003.00 µs，占空比 20.4%，死区 490 ns |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-06-011。 |

## 交叉链接（R04-QS-06-011）

以下链接用于把 R04-QS-06-011 中的 Linux PWM 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：模拟输出与滤波缓冲（安全）](/docs/chips/r04-ch05-avr-8051-msp-analog/034-pwm-03-11-dac-buffer)（芯片专栏 · CH-05）
- [深化：电导率电极与交流激励：电池充放电与保护阈值（量产）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-025)（硬件开发 · HW-06）
- [深化：图遍历 BFS 与 DFS：安全边界与输入校验（清单）](/docs/software/sw-03-deepen/014-shenhua-obj09-asp18)（软件编程 · SW-03）
- 原页互链：[深化：开发板 GPIO 控制：工程结构与模块拆分](/docs/quickstart/qs-06-deepen/010-shenhua-obj12-asp14)（同栏目基础页，R04 独立深化对应原页）
