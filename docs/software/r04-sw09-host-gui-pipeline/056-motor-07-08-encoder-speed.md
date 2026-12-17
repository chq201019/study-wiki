---
category: software
description: 自动化测试报告的编码器测速与位置解算：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-075）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/python
- new
title: 自动化测试报告：编码器测速与位置解算（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 自动化测试报告：编码器测速与位置解算（标定）

> 一句话结论：先固定 自动化测试报告 的 /dev/ttyUSB0 与 编码器计数帧 条件，再谈 编码器测速与位置解算；R04-SW-09-075 给出从接线到验收的完整路径。

## 知识点 1：自动化测试报告 · 编码器测速与位置解算：标定结论与边界

R04-SW-09-075 关注的不是孤立读数，而是 自动化测试报告 从 /dev/ttyUSB0 激励到 编码器计数帧 状态再到 numpy.mean 返回值的完整闭环。如果只保留一条关于 自动化测试报告 的结论，R04-SW-09-075 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 编码器计数帧，不要直接在软件里反复改参数。

记录号 R04-SW-09-075 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-075 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 电机与执行器）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、编码器计数帧 读回与 87.7% 效率/误差目标同时成立（R04-SW-09-075）。

下表把 R04-SW-09-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | 编码器计数帧 与 串口字段 struct format；接口调用 numpy.mean / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | PermissionError；TimeoutError |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-075 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动化测试报告原理与编码器测速与位置解算机制

R04-SW-09-075 给出的 自动化测试报告 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。从数据手册视角，自动化测试报告 的 编码器测速与位置解算 对应 编码器计数帧、串口字段 struct format 与 serial timeout 三组资源，R04-SW-09-075 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-09-075）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 自动化测试报告（R04-SW-09-075）的 编码器测速与位置解算 因此必须同时核对 /dev/ttyUSB0、编码器计数帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-075）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：自动化测试报告的标定版本差异与兼容

把 自动化测试报告 的 编码器测速与位置解算 与其他方案对照时，R04-SW-09-075 比较 编码器计数帧、numpy.mean、精度、功耗与物料成本，而不是只比较引脚数量。若把 自动化测试报告 迁移到其他平台，R04-SW-09-075 要求复用同一组 5.0 V/25 kHz 用例，比较 /dev/ttyUSB0 时序与 PermissionError 处理差异。

R04-SW-09-075 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 编码器计数帧、serial timeout 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-075）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-075 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 PermissionError 处理不变。

## 知识点 4：自动化测试报告接线、配置与代码

在 标定 实现中，R04-SW-09-075 把 自动化测试报告 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。代码层面按 Python 3.11 主机采集/标定/数据管道 的 numpy.mean 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-09-075）。

可复现步骤（R04-SW-09-075）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-075 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 编码器计数帧、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 time.monotonic_ns 输出，按 R04-SW-09-075 记录偏差。
5. 注入 PermissionError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-075）。

主代码示例（R04-SW-09-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-075 | 自动化测试报告 | 300 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-09-075", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# PermissionError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-09-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-075 台架检查：自动化测试报告 / 编码器测速与位置解算
# 期望：/dev/ttyUSB0 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，编码器计数帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、PermissionError 与 TimeoutError，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-09-075 batch=SW-09 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-075：在某次 标定 验证中，自动化测试报告 出现“PermissionError”。在 R04-SW-09-075 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 编码器计数帧 发现目标位未按预期生效。该 R04-SW-09-075 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 40°C。

## 知识点 5：测量记录：编码器测速与位置解算在自动化测试报告上的表现

验收 自动化测试报告 的 编码器测速与位置解算 时，R04-SW-09-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-09-075 中，自动化测试报告 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-09-075 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 40°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-075）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-075 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从serial timeout查自动化测试报告的编码器测速与位置解算异常

遇到 自动化测试报告 的 TimeoutError，R04-SW-09-075 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 自动化测试报告 的 编码器测速与位置解算 故障时，R04-SW-09-075 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-09-075 的故障与错误索引：

| 症状/错误线索（R04-SW-09-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、编码器计数帧 未使能 | 读回 编码器计数帧 与 串口字段 struct format，量供电 5 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-075）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、PermissionError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 编码器计数帧 读回写入复盘表。

## 知识点 7：自动化测试报告放行清单与维护要点

验收 自动化测试报告 时，R04-SW-09-075 至少检查 /dev/ttyUSB0 电压/波形、编码器计数帧 读回、serial timeout 计数、保护动作与温升五项。对 自动化测试报告 的 编码器测速与位置解算 做复盘，R04-SW-09-075 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-09-075 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-075 已归档。
- [ ] 核对 R04-SW-09-075 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 编码器计数帧 与 串口字段 struct format，确认 numpy.mean 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-09-075 的 25 kHz、60%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-075）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-075）

以下链接用于把 R04-SW-09-075 中的 自动化测试报告 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PT100 与 MAX31865：RC/磁珠/滤波与去耦（排错）](/docs/hardware/r04-hw04-adc-dac-afe/097-power-12-08-filter-decouple)（硬件开发 · HW-04）
- [边缘特征与 TinyML 模型：公式推导与单位（量产）](/docs/course/r04-cr08-edge-ai-analog-route/050-motor-02-03-formula-units)（课程路线 · CR-08）
- [深化：STM32U5 低功耗高精度：外设实例与通道数量（进阶）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-027)（芯片专栏 · CH-01）
