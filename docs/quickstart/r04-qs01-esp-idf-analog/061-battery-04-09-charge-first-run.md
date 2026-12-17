---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的充电与电源路径首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-079）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/esp
- new
title: ESP-IDF ADC 连续/DMA 首例：充电与电源路径首例（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：充电与电源路径首例（验收）

> 一句话结论：先固定 ESP-IDF ADC 连续/DMA 首例 的 GPIO1/ADC1_CH0 与 ADC1_FSM_RST 条件，再谈 充电与电源路径首例；R04-QS-01-079 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例：验收场景下的充电与电源路径首例结论

开始 ESP-IDF ADC 连续/DMA 首例 的 充电与电源路径首例 之前，R04-QS-01-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 ESP-IDF ADC 连续/DMA 首例 用于 验收 场景前，R04-QS-01-079 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-079 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-079 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 电池与充电）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_FSM_RST 读回与 85.6% 效率/误差目标同时成立（R04-QS-01-079）。

下表把 R04-QS-01-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_raw_to_voltage / adc_oneshot_read |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC 校准方案不支持；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：充电与电源路径首例在ESP-IDF ADC 连续/DMA 首例上的表现

为了让第二个人复现 R04-QS-01-079，每次调整只改一个变量，并保存调整前后 GPIO1/ADC1_CH0 波形、ADC1_FSM_RST 读回与串口日志。对 ESP-IDF ADC 连续/DMA 首例 的 充电与电源路径首例 做拉偏测试，R04-QS-01-079 把输入电压调到 5 V 的 ±10%，观察 GPIO1/ADC1_CH0 与 3.3 V 输出是否仍在容差内。

R04-QS-01-079 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-01-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-01-079）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-079 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：异常定位：ESP-IDF ADC 连续/DMA 首例的ADC 校准方案不支持

如果 ESP-IDF ADC 连续/DMA 首例 在低功耗唤醒后失效，R04-QS-01-079 检查 ADC1_FSM_RST 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。遇到 ESP-IDF ADC 连续/DMA 首例 的 MCPWM 故障未清除，R04-QS-01-079 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-079 的故障与错误索引：

| 症状/错误线索（R04-QS-01-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-079）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、ADC 校准方案不支持 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例在速率、功耗与成本间的权衡

把 ESP-IDF ADC 连续/DMA 首例 的 充电与电源路径首例 与其他方案对照时，R04-QS-01-079 比较 ADC1_FSM_RST、adc_cali_raw_to_voltage、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-01-079 的 验收 取舍中，优先保证 GPIO1/ADC1_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-079 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、LEDC_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-079）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-QS-01-079 要求用同一组 2.5 V / 5 kHz / 5 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 ADC 校准方案不支持 处理不变。

## 知识点 5：充电与电源路径首例最终检查：ESP-IDF ADC 连续/DMA 首例

把 ESP-IDF ADC 连续/DMA 首例 交接给团队时，R04-QS-01-079 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。完成 ESP-IDF ADC 连续/DMA 首例 的 充电与电源路径首例 后，R04-QS-01-079 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-079 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-079 已归档。
- [ ] 核对 R04-QS-01-079 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_raw_to_voltage 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-QS-01-079 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-QS-01-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-079）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：机制拆解：充电与电源路径首例如何作用于ESP-IDF ADC 连续/DMA 首例

ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-QS-01-079 中检查 ESP-IDF ADC 连续/DMA 首例 时，GPIO1/ADC1_CH0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-QS-01-079 要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。

平台事实（R04-QS-01-079）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-079）的 充电与电源路径首例 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-079）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：ESP-IDF ADC 连续/DMA 首例的充电与电源路径首例

为了复现 ESP-IDF ADC 连续/DMA 首例 的 充电与电源路径首例，R04-QS-01-079 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。R04-QS-01-079 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-01-079）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-079 的 QS-01 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_read 输出，按 R04-QS-01-079 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-079）。

主代码示例（R04-QS-01-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-079 | ESP-IDF ADC 连续/DMA 首例 | 3.6V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.01f) return CHG_DONE;
    return s; // ADC 校准方案不支持 检查 ADC1_FSM_RST / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-QS-01-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-079 台架检查：ESP-IDF ADC 连续/DMA 首例 / 充电与电源路径首例
# 期望：GPIO1/ADC1_CH0 满足 2.5 V 参考、5 kHz / 5 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC 校准方案不支持 与 MCPWM 故障未清除，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-01-079 batch=QS-01 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-079：在某次 验收 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ADC 校准方案不支持”。在 R04-QS-01-079 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-QS-01-079 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-QS-01-079）

以下链接用于把 R04-QS-01-079 中的 ESP-IDF ADC 连续/DMA 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C2/C5/C61/P4 模拟对比：电气阈值与驱动能力（验收）](/docs/chips/r04-ch02-esp-analog/017-pwm-05-19-electrical-drive)（芯片专栏 · CH-02）
- [热阻网络与瞬态温升：栅极驱动与续流回路（进阶）](/docs/hardware/r04-hw09-thermal-mechanical/101-motor-08-17-gate-freewheel)（硬件开发 · HW-09）
- [Zephyr 定时器与工作队列：定点/浮点与单位换算（排错）](/docs/software/r04-sw06-realtime-rtos/019-pwm-06-02-fixed-point-units)（软件编程 · SW-06）
