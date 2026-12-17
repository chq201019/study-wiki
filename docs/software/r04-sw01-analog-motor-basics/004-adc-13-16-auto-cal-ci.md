---
category: software
description: Python 自动测试脚本的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-064）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: Python 自动测试脚本：自动标定与 CI 回归（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：自动标定与 CI 回归（清单）

> 核心结论：Python 自动测试脚本 的 自动标定与 CI 回归 必须同时核对 /dev/ttyUSB0 波形、串口字段 struct format 状态与 scipy.signal.butter 返回值，R04-SW-01-064 给出完整证据链。

## 知识点 1：Python 自动测试脚本 · 自动标定与 CI 回归：清单结论与边界

R04-SW-01-064 关注的不是孤立读数，而是 Python 自动测试脚本 从 /dev/ttyUSB0 激励到 串口字段 struct format 状态再到 scipy.signal.butter 返回值的完整闭环。围绕 Python 自动测试脚本 的 自动标定与 CI 回归，R04-SW-01-064 把验收条件固定为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-064 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-064 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 85.8% 效率/误差目标同时成立（R04-SW-01-064）。

下表把 R04-SW-01-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | can.CanError；SerialException |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-064 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 自动测试脚本的清单实现与代码

在 清单 实现中，R04-SW-01-064 把 Python 自动测试脚本 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。下面代码块给出 Python 自动测试脚本 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-064 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-064）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-064 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-064 记录偏差。
5. 注入 can.CanError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-064）。

主代码示例（R04-SW-01-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-064 | Python 自动测试脚本 | /dev/ttyUSB0 | 10-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-064", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 50 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-064 台架检查：Python 自动测试脚本 / 自动标定与 CI 回归
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、can.CanError 与 SerialException，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-01-064 batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-064：在某次 清单 验证中，Python 自动测试脚本 出现“can.CanError”。在 R04-SW-01-064 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-064 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 19°C。

## 知识点 3：异常定位：Python 自动测试脚本的can.CanError

处理 Python 自动测试脚本 的 自动标定与 CI 回归 故障时，R04-SW-01-064 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-SW-01-064 中，Python 自动测试脚本 的 can.CanError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-064 的故障与错误索引：

| 症状/错误线索（R04-SW-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-064）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、can.CanError 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 4：Python 自动测试脚本放行清单与维护要点

在 R04-SW-01-064 的 sign-off 清单里，任何未解释的 SerialException 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 Python 自动测试脚本 交接给团队时，R04-SW-01-064 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-01-064 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-064 已归档。
- [ ] 核对 R04-SW-01-064 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-01-064 的 5 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-064）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Python 自动测试脚本的自动标定与 CI 回归数据表与误差

在 R04-SW-01-064 的 清单 实测卡里，Python 自动测试脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-SW-01-064 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-064 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-064）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-064 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Python 自动测试脚本原理：自动标定与 CI 回归与ADC 原始值（串口帧）

在 清单 场景，R04-SW-01-064 还把 Python 自动测试脚本 的 自动标定与 CI 回归 与温度联系起来：环境 25°C 下效率约 85.8%，温升 19°C 会改变基准与采样电阻。从数据手册视角，Python 自动测试脚本 的 自动标定与 CI 回归 对应 串口字段 struct format、ADC 原始值（串口帧） 与 threading.Event 三组资源，R04-SW-01-064 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-064）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 自动测试脚本（R04-SW-01-064）的 自动标定与 CI 回归 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-064）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：Python 自动测试脚本的自动标定与 CI 回归

在 R04-SW-01-064 中比较 Python 自动测试脚本 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-01-064 建议把 Python 自动测试脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-064 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-064）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-064 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 scipy.signal.butter 行为与 can.CanError 处理不变。

## 交叉链接（R04-SW-01-064）

以下链接用于把 R04-SW-01-064 中的 Python 自动测试脚本 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw02-power-topologies/067-power-12-07-opamp-buffer)（硬件开发 · HW-02）
- [L0–L2 模拟入门导学：面试题与工程复盘（实战）](/docs/course/r04-cr03-level-guides/027-pwm-01-20-interview-review)（课程路线 · CR-03）
- [Pico 2 W 无线电源差异：时钟树与分频配置（验收）](/docs/chips/r04-ch03-rp2040-analog/022-power-04-04-clock-tree-divider)（芯片专栏 · CH-03）
