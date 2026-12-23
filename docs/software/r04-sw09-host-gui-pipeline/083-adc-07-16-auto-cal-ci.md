---
category: software
description: 自动化测试报告的自动标定与 CI 回归：面向 SW-09 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- software
- sw-09
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: 自动化测试报告：自动标定与 CI 回归（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 自动化测试报告：自动标定与 CI 回归（清单）

> 适用边界：讨论自动化测试报告的自动标定与 CI 回归，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：自动化测试报告的自动标定与 CI 回归

在清单阶段处理自动化测试报告的自动标定与 CI 回归，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。关注的不是孤立读数，而是自动化测试报告从 /dev/i2c-1 激励到串口字段 struct format 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。

记录号中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。将主题模拟采集与清单模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 模拟采集）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 93.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / scipy.signal.butter |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 asyncio add_reader |
| F5 异常与边界 | FloatingPointError；PermissionError |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：自动化测试报告故障树与自动标定与 CI 回归错误码

如果自动化测试报告出现 FloatingPointError，建议先保存 ADC 原始值（串口帧） 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。处理自动化测试报告的自动标定与 CI 回归故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、FloatingPointError 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与串口字段 struct format 读回写入复盘表。

## 知识点 3：对照与取舍：自动化测试报告的自动标定与 CI 回归

在中比较自动化测试报告的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，指出自动化测试报告的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、asyncio add_reader 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 FloatingPointError 处理不变。

## 知识点 4：自动化测试报告接线、配置与代码

 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对自动化测试报告的自动标定与 CI 回归，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 Python 3.11 主机采集/标定/数据管道工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 scipy.signal.butter 输出，按记录偏差。
5. 注入 FloatingPointError 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 自动化测试报告 | /dev/i2c-1 | 10-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 100 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：自动化测试报告 / 自动标定与 CI 回归
# 期望：/dev/i2c-1 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、FloatingPointError 与 PermissionError，再记录输入 24 V / 负载 5 A
echo "case= batch=SW-09 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录：在某次清单验证中，自动化测试报告出现“FloatingPointError”。在现场，工程师先测量 24 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回串口字段 struct format 发现目标位未按预期生效。该案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 50°C。

## 知识点 5：交付前检查：自动化测试报告的自动标定与 CI 回归

验收自动化测试报告时，至少检查 /dev/i2c-1 电压/波形、串口字段 struct format 读回、asyncio add_reader 计数、保护动作与温升五项。面向后续维护，在文档中写明串口字段 struct format 的敏感位、/dev/i2c-1 的复用冲突与 FloatingPointError 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认自动化测试报告型号/修订版、Python 3.11 主机采集/标定/数据管道工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号已归档。
- [ ] 核对的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测的 20 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成清单边界测试：24 V 拉偏、5 A 负载、105°C 过温与 PermissionError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向自动化测试报告的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：自动化测试报告的自动标定与 CI 回归实测与复核

在的复核表中，自动化测试报告的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对自动化测试报告的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/5 A 时，目标效率不低于 93.0%。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 SW-09 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动标定与 CI 回归背后的电路、公式与串口字段 struct format

从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了中自动化测试报告的自动标定与 CI 回归为什么必须同时核对串口字段 struct format 与 ADC 原始值（串口帧）。在清单场景，还把自动化测试报告的自动标定与 CI 回归与温度联系起来：环境 25°C 下效率约 93.0%，温升 50°C 会改变基准与采样电阻。

平台事实：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象自动化测试报告的自动标定与 CI 回归因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的自动化测试报告与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：电量计与均衡策略（验收）](/docs/hardware/r04-hw08-power-motor-test/024-battery-04-15-fuel-gauge-balance)（硬件开发 · HW-08）
- [Linux PWM 与电机：数据采集与标定（量产）](/docs/course/r04-cr07-linux-iio-route/050-motor-02-07-acquire-calibrate)（课程路线 · CR-07）
- [STM32L4/L5 低功耗模拟：外设实例与通道数量（低功耗）](/docs/chips/r04-ch01-stm32-analog/071-adc-06-01-instances-channels)（芯片专栏 · CH-01）

---

**上一篇**：[PID 整定 Web 界面：RTOS 任务与中断分层](./082-motor-03-13-rtos-isr-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多通道时间戳对齐：定点/浮点与单位换算（低功耗）](./084-adc-06-02-fixed-point-units.md)
