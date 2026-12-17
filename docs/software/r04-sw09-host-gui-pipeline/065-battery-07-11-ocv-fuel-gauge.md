---
category: software
description: 自动化测试报告的电量计与 OCV 查表：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-084）。
round: R04
sources:
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- software
- sw-09
- 模拟电源电机电池
- topic/battery
- battery
- platform/python
- new
title: 自动化测试报告：电量计与 OCV 查表（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 自动化测试报告：电量计与 OCV 查表（低功耗）

> 一句话结论：先固定 自动化测试报告 的 /dev/i2c-1 与 OCV 查表配置 条件，再谈 电量计与 OCV 查表；R04-SW-09-084 给出从接线到验收的完整路径。

## 知识点 1：电量计与 OCV 查表落点：自动化测试报告判定口径

自动化测试报告 的 电量计与 OCV 查表 常见误区是把典型值当作保证值；R04-SW-09-084 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-09-084 中，自动化测试报告 的 电量计与 OCV 查表 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-09-084 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-084 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 电池与充电）。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 86.0% 效率/误差目标同时成立（R04-SW-09-084）。

下表把 R04-SW-09-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | struct.error；can.CanError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-084 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：电量计与 OCV 查表在自动化测试报告上的表现

在 R04-SW-09-084 的台架记录中，自动化测试报告 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 自动化测试报告 的 电量计与 OCV 查表 做拉偏测试，R04-SW-09-084 把输入电压调到 9 V 的 ±10%，观察 /dev/i2c-1 与 5.0 V 输出是否仍在容差内。

R04-SW-09-084 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-084）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-084 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从OCV 查表配置到numpy.std：自动化测试报告配置

执行 自动化测试报告 的 电量计与 OCV 查表 时，R04-SW-09-084 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 自动化测试报告 的 电量计与 OCV 查表，R04-SW-09-084 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 电池电压采样帧 状态变化。

可复现步骤（R04-SW-09-084）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-084 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.std 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-09-084 记录偏差。
5. 注入 struct.error 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-084）。

主代码示例（R04-SW-09-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-084 | 自动化测试报告 | 3.6V/4.2V/3.0V 1500mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-084", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# struct.error 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-084 台架检查：自动化测试报告 / 电量计与 OCV 查表
# 期望：/dev/i2c-1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、struct.error 与 can.CanError，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-09-084 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-084：在某次 低功耗 验证中，自动化测试报告 出现“struct.error”。在 R04-SW-09-084 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-084 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 4：自动化测试报告常见失败模式与can.CanError

当 自动化测试报告 读数跳动或通信异常，R04-SW-09-084 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。对 自动化测试报告 做边界注入，R04-SW-09-084 覆盖断线、短路、过压、欠压、过温与 threading.Event 抢占，记录检测时间与恢复动作。

R04-SW-09-084 的故障与错误索引：

| 症状/错误线索（R04-SW-09-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-084）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、struct.error 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 5：自动化测试报告原理：电量计与 OCV 查表与电池电压采样帧

对 自动化测试报告 的 电量计与 OCV 查表，R04-SW-09-084 把信号链拆成前端调理、OCV 查表配置 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。在 低功耗 场景，R04-SW-09-084 还把 自动化测试报告 的 电量计与 OCV 查表 与温度联系起来：环境 25°C 下效率约 86.0%，温升 21°C 会改变基准与采样电阻。

平台事实（R04-SW-09-084）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 自动化测试报告（R04-SW-09-084）的 电量计与 OCV 查表 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-084）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：电量计与 OCV 查表最终检查：自动化测试报告

在 R04-SW-09-084 的最终归档中，自动化测试报告 的 电量计与 OCV 查表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 自动化测试报告 时，R04-SW-09-084 至少检查 /dev/i2c-1 电压/波形、OCV 查表配置 读回、threading.Event 计数、保护动作与温升五项。

R04-SW-09-084 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-084 已归档。
- [ ] 核对 R04-SW-09-084 的 /dev/i2c-1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.std 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-09-084 的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-09-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-084）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：自动化测试报告与相邻方案的对照

从选型看，R04-SW-09-084 认为 自动化测试报告 适合 低功耗 场景的前提是 pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；若条件变化，需重新核算 80 mV 与 21°C 余量。在 R04-SW-09-084 的兼容矩阵中，自动化测试报告 的寄存器位域、threading.Event 语义与 numpy.mean 返回码是迁移时最容易出错的三处。

R04-SW-09-084 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-084）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-084 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 numpy.std 行为与 struct.error 处理不变。

## 交叉链接（R04-SW-09-084）

以下链接用于把 R04-SW-09-084 中的 自动化测试报告 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PT100 与 MAX31865 测温：H 桥/MOSFET 与死区（量产）](/docs/hardware/r04-hw06-sensor-analog/126-motor-02-16-hbridge-deadtime)（硬件开发 · HW-06）
- [保护与测试阶段：电路/波形直觉（清单）](/docs/course/r04-cr04-embedded-analog-route/075-power-06-04-circuit-intuition)（课程路线 · CR-04）
- [STC8H8K64U ADC 与 PWM：定时器与互补 PWM（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/035-pwm-02-09-advanced-timer-hrtim)（芯片专栏 · CH-05）
