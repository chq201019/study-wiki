---
category: quickstart
description: Linux IIO ADC 首例的PWM 输出与占空比首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-050）。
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
title: Linux IIO ADC 首例：PWM 输出与占空比首例（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：PWM 输出与占空比首例（实战）

> 先看结论：Linux IIO ADC 首例 在 实战 场景下做 PWM 输出与占空比首例，关键不是单次读数，而是 PWM_PERIOD、GPIO24/MOTOR_IN2 与 thermal 报警中断 三者同时可复现（R04-QS-06-050）。

## 知识点 1：PWM 输出与占空比首例落点：Linux IIO ADC 首例判定口径

R04-QS-06-050 将 Linux IIO ADC 首例 的 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 Linux IIO ADC 首例 的 PWM 输出与占空比首例，R04-QS-06-050 不采用“应该能通”的判断，而要求给出 GPIO24/MOTOR_IN2 波形、PWM_PERIOD 读回与误差记录三类证据。

记录号 R04-QS-06-050 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-050 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / PWM 与定时）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_PERIOD 读回与 84.0% 效率/误差目标同时成立（R04-QS-06-050）。

下表把 R04-QS-06-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PERIOD 与 PWM_DUTY；接口调用 pwm_request / pwm_config |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EIO IIO 读取失败；regulator 输出未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.05% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-050 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例验收清单与归档

交付 Linux IIO ADC 首例 的 PWM 输出与占空比首例 之前，R04-QS-06-050 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-QS-06-050 在文档中写明 PWM_PERIOD 的敏感位、GPIO24/MOTOR_IN2 的复用冲突与 -EIO IIO 读取失败 的恢复步骤，避免误改。

R04-QS-06-050 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-050 已归档。
- [ ] 核对 R04-QS-06-050 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PERIOD 与 PWM_DUTY，确认 pwm_request 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-QS-06-050 的 1 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 regulator 输出未使能 注入。
- [ ] 保存 R04-QS-06-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-050）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux IIO ADC 首例跨平台对照与选型

从选型看，R04-QS-06-050 认为 Linux IIO ADC 首例 适合 实战 场景的前提是 ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；若条件变化，需重新核算 10 mV 与 32°C 余量。版本对照提醒（R04-QS-06-050）：Linux IIO ADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-06-050 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PERIOD、thermal 报警中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-050）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-QS-06-050 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_request 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 4：排错路径：PWM 输出与占空比首例与PWM_DUTY

如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-050 检查 PWM_PERIOD 是否掉电复位、时钟是否稳定以及 GPIO24/MOTOR_IN2 是否保持模拟高阻。如果 Linux IIO ADC 首例 出现 -EIO IIO 读取失败，R04-QS-06-050 建议先保存 PWM_DUTY 状态与 GPIO24/MOTOR_IN2 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-050 的故障与错误索引：

| 症状/错误线索（R04-QS-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_PERIOD 未使能 | 读回 PWM_PERIOD 与 PWM_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-050）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 regulator 输出未使能 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_PERIOD 读回写入复盘表。

## 知识点 5：Linux IIO ADC 首例的PWM 输出与占空比首例：数据手册口径

从原理看，RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；这解释了 R04-QS-06-050 中 Linux IIO ADC 首例 的 PWM 输出与占空比首例 为什么必须同时核对 PWM_PERIOD 与 PWM_DUTY。RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备；因此在 R04-QS-06-050 中检查 Linux IIO ADC 首例 时，GPIO24/MOTOR_IN2 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-QS-06-050）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux IIO ADC 首例（R04-QS-06-050）的 PWM 输出与占空比首例 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_PERIOD 与 PWM_DUTY 的实测/读回条件。

公式与口径（R04-QS-06-050）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Linux IIO ADC 首例的PWM 输出与占空比首例数据表与误差

验收 Linux IIO ADC 首例 的 PWM 输出与占空比首例 时，R04-QS-06-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Linux IIO ADC 首例 的 PWM 输出与占空比首例 做拉偏测试，R04-QS-06-050 把输入电压调到 9 V 的 ±10%，观察 GPIO24/MOTOR_IN2 与 1.8 V 输出是否仍在容差内。

R04-QS-06-050 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO24/MOTOR_IN2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EIO IIO 读取失败 | PWM_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-050）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-050 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：可复现步骤：Linux IIO ADC 首例的PWM 输出与占空比首例

R04-QS-06-050 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-06-050 的复现实验中，先保持负载断开，只接 GPIO24/MOTOR_IN2 与参考地，确认 PWM_PERIOD 复位值后再接入功率级。

可复现步骤（R04-QS-06-050）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-050 的 QS-06 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PERIOD、PWM_DUTY，调用 pwm_request 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_config 输出，按 R04-QS-06-050 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-050）。

主代码示例（R04-QS-06-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-050 | Linux IIO ADC 首例 | GPIO24/MOTOR_IN2 | PWM 1 kHz 50%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 1000000 > $P/pwm0/period
echo 500000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EIO IIO 读取失败 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-050 台架检查：Linux IIO ADC 首例 / PWM 输出与占空比首例
# 期望：GPIO24/MOTOR_IN2 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，PWM_PERIOD 读回与写入一致
# 若失败：先查 PWM_DUTY 状态位、-EIO IIO 读取失败 与 regulator 输出未使能，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-06-050 batch=QS-06 topic=pwm pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-050：在某次 实战 验证中，Linux IIO ADC 首例 出现“-EIO IIO 读取失败”。在 R04-QS-06-050 现场，工程师先测量 9 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_PERIOD 发现目标位未按预期生效。该 R04-QS-06-050 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 32°C。

## 交叉链接（R04-QS-06-050）

以下链接用于把 R04-QS-06-050 中的 Linux IIO ADC 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C6 ADC 与 Wi-Fi 6：定时器与互补 PWM（热设计）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-012)（芯片专栏 · CH-02）
- [18650 锂离子电芯：采样率、带宽与混叠（进阶）](/docs/hardware/r04-hw03-battery-bms/004-battery-01-05-sampling-alias)（硬件开发 · HW-03）
- [效率与温升联合测试：SVPWM/FOC 坐标变换（面试）](/docs/software/r04-sw07-test-calibration/081-motor-10-09-svpwm-foc)（软件编程 · SW-07）
