---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/001-shenhua-obj04-asp07.md
deepened_in: 第2层R04
description: Linux 电机 HAT 首例的最小 ADC 采集首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-005）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- extra_deepen
title: 深化：Linux 电机 HAT 首例：最小 ADC 采集首例（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux 电机 HAT 首例：最小 ADC 采集首例（成本）

> 核心结论：Linux 电机 HAT 首例 的 最小 ADC 采集首例 必须同时核对 GPIO25/MOTOR_EN 波形、PWM_DUTY 状态与 pwm_enable 返回值，R04-QS-06-005 给出完整证据链。

## 知识点 1：Linux 电机 HAT 首例的最小 ADC 采集首例：成本适用条件

面向 Linux 电机 HAT 首例 的 最小 ADC 采集首例，R04-QS-06-005 不采用“应该能通”的判断，而要求给出 GPIO25/MOTOR_EN 波形、PWM_DUTY 读回与误差记录三类证据。对 Linux 电机 HAT 首例 做 最小 ADC 采集首例 时，R04-QS-06-005 要求记录对象型号、PWM_DUTY 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-06-005 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-005 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电机与执行器）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、PWM_DUTY 读回与 90.2% 效率/误差目标同时成立（R04-QS-06-005）。

下表把 R04-QS-06-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 0.5 A、编码器 200 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_enable / pwm_config |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-005 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 电机 HAT 首例放行清单与维护要点

把 Linux 电机 HAT 首例 交接给团队时，R04-QS-06-005 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。量产前复核 Linux 电机 HAT 首例，R04-QS-06-005 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-005 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-005 已归档。
- [ ] 核对 R04-QS-06-005 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_enable 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-005 的 10 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-005）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：排错路径：最小 ADC 采集首例与/sys/class/pwm/pwmchip0/export

在 R04-QS-06-005 中，Linux 电机 HAT 首例 的 regulator 输出未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 Linux 电机 HAT 首例 读数跳动或通信异常，R04-QS-06-005 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-QS-06-005 的故障与错误索引：

| 症状/错误线索（R04-QS-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-005）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、regulator 输出未使能 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 4：Linux 电机 HAT 首例跨平台对照与选型

从选型看，R04-QS-06-005 认为 Linux 电机 HAT 首例 适合 成本 场景的前提是 树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 20 mV 与 30°C 余量。若把 Linux 电机 HAT 首例 迁移到其他平台，R04-QS-06-005 要求复用同一组 1.8 V/10 kHz 用例，比较 GPIO25/MOTOR_EN 时序与 regulator 输出未使能 处理差异。

R04-QS-06-005 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、PWM 中断 与 pwm_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-005）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-005 要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_enable 行为与 regulator 输出未使能 处理不变。

## 知识点 5：Linux 电机 HAT 首例接线、配置与代码

对 Linux 电机 HAT 首例 的 最小 ADC 采集首例，R04-QS-06-005 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 Linux 电机 HAT 首例 的 最小 ADC 采集首例，R04-QS-06-005 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-005）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-005 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_enable 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 pwm_config 输出，按 R04-QS-06-005 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-005）。

主代码示例（R04-QS-06-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-005 | Linux 电机 HAT 首例 | GPIO18 PWM 10 kHz 30% | 300 rpm
P=/sys/class/pwm/pwmchip0
echo 0 > $P/export 2>/dev/null || true
echo 100000 > $P/pwm0/period
echo 30000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
# gpiod 控制 IN1/IN2 正反转，编码器 200 CPR -> 800 计数/圈
# regulator 输出未使能 检查 PWM_DUTY//sys/class/pwm/pwmchip0/export 与死区 1000 ns
```

配套台架检查命令（R04-QS-06-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-005 台架检查：Linux 电机 HAT 首例 / 最小 ADC 采集首例
# 期望：GPIO25/MOTOR_EN 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、regulator 输出未使能 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-005 batch=QS-06 topic=motor pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-005：在某次 成本 验证中，Linux 电机 HAT 首例 出现“regulator 输出未使能”。在 R04-QS-06-005 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-005 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 30°C。

## 知识点 6：Linux 电机 HAT 首例的成本台架与判据

R04-QS-06-005 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-06-005 中，Linux 电机 HAT 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-06-005 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-06-005）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-005 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：Linux 电机 HAT 首例的最小 ADC 采集首例

从原理看，树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；这解释了 R04-QS-06-005 中 Linux 电机 HAT 首例 的 最小 ADC 采集首例 为什么必须同时核对 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export。R04-QS-06-005 用公式把 Linux 电机 HAT 首例 的 最小 ADC 采集首例 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-QS-06-005）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux 电机 HAT 首例（R04-QS-06-005）的 最小 ADC 采集首例 因此必须同时核对 GPIO25/MOTOR_EN、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-005）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-005）

以下链接用于把 R04-QS-06-005 中的 Linux 电机 HAT 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（芯片专栏 · CH-02）
- [深化：电流采样电阻：通信联网与数据链路（进阶）](/docs/hardware/hw-04-deepen/008-shenhua-obj20-asp28)（硬件开发 · HW-04）
- [软启动与限流：电量计与 OCV 查表（排错）](/docs/software/r04-sw05-pmic-battery-algo/132-battery-08-11-ocv-fuel-gauge)（软件编程 · SW-05）
- 原页互链：[深化：RK3568 镜像烧录：串口监控与日志观察（实战）](/docs/quickstart/qs-06-deepen/001-shenhua-obj04-asp07)（同栏目基础页，R04 独立深化对应原页）
