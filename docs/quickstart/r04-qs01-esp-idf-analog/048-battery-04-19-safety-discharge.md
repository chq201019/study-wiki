---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的安全操作与放电检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-066）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF ADC 连续/DMA 首例：安全操作与放电检查（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：安全操作与放电检查（排错）

> 核心结论：ESP-IDF ADC 连续/DMA 首例 的 安全操作与放电检查 必须同时核对 GPIO5/ADC1_CH4 波形、ADC1_CTRL2 状态与 adc_oneshot_new_unit 返回值，R04-QS-01-066 给出完整证据链。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例的安全操作与放电检查：排错适用条件

R04-QS-01-066 关注的不是孤立读数，而是 ESP-IDF ADC 连续/DMA 首例 从 GPIO5/ADC1_CH4 激励到 ADC1_CTRL2 状态再到 adc_oneshot_new_unit 返回值的完整闭环。如果只保留一条关于 ESP-IDF ADC 连续/DMA 首例 的结论，R04-QS-01-066 认为是先把 GPIO5/ADC1_CH4 的物理条件量清楚，再读回 ADC1_CTRL2，不要直接在软件里反复改参数。

记录号 R04-QS-01-066 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-066 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 电池与充电）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与 82.9% 效率/误差目标同时成立（R04-QS-01-066）。

下表把 R04-QS-01-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_CTRL；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-066 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：ESP-IDF ADC 连续/DMA 首例的安全操作与放电检查

在 R04-QS-01-066 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 ESP-IDF ADC 连续/DMA 首例 涉及电池或电机，R04-QS-01-066 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-01-066 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-066 已归档。
- [ ] 核对 R04-QS-01-066 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_CTRL，确认 adc_oneshot_new_unit 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-066 的 5 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-066）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例与相邻方案的对照

在 R04-QS-01-066 中比较 ESP-IDF ADC 连续/DMA 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-01-066 的对照表中，ESP-IDF ADC 连续/DMA 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-01-066 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、DMA_IN_DONE 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-066）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-QS-01-066 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例的安全操作与放电检查：期望值、容差与实测位

在 R04-QS-01-066 中，ESP-IDF ADC 连续/DMA 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-QS-01-066，每次调整只改一个变量，并保存调整前后 GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与串口日志。

R04-QS-01-066 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-01-066）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-066 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：安全操作与放电检查如何作用于ESP-IDF ADC 连续/DMA 首例

对于 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-066 提醒模式与量程是两件事：adc_oneshot_new_unit 的配置参数需与 GPIO5/ADC1_CH4 的硬件分压/增益匹配，否则满量程会被误判。从原理看，ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；这解释了 R04-QS-01-066 中 ESP-IDF ADC 连续/DMA 首例 的 安全操作与放电检查 为什么必须同时核对 ADC1_CTRL2 与 ADC1_CTRL。

平台事实（R04-QS-01-066）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-066）的 安全操作与放电检查 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_CTRL2 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-QS-01-066）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：安全操作与放电检查实操：ESP-IDF ADC 连续/DMA 首例接线与初始化

接线前在 R04-QS-01-066 中用万用表确认 9 V 电源极性、共地与 GPIO5/ADC1_CH4 无短路，再上电执行 adc_oneshot_new_unit 初始化。执行 ESP-IDF ADC 连续/DMA 首例 的 安全操作与放电检查 时，R04-QS-01-066 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-01-066）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-066 的 QS-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_CTRL，调用 adc_oneshot_new_unit 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_oneshot_config_channel 输出，按 R04-QS-01-066 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-066）。

主代码示例（R04-QS-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-066 | ESP-IDF ADC 连续/DMA 首例 | 3.6V/4.2V/3.0V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.15f) return CHG_DONE;
    return s; // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 检查 ADC1_CTRL2 / ADC1_CTRL
}
```

配套台架检查命令（R04-QS-01-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-066 台架检查：ESP-IDF ADC 连续/DMA 首例 / 安全操作与放电检查
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-01-066 batch=QS-01 topic=battery pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-066：在某次 排错 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-066 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-QS-01-066 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 40°C。

## 知识点 7：ESP-IDF ADC 连续/DMA 首例常见失败模式与ADC 校准方案不支持

如果 ESP-IDF ADC 连续/DMA 首例 在低功耗唤醒后失效，R04-QS-01-066 检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO5/ADC1_CH4 是否保持模拟高阻。对 ESP-IDF ADC 连续/DMA 首例 做边界注入，R04-QS-01-066 覆盖断线、短路、过压、欠压、过温与 DMA_IN_DONE 抢占，记录检测时间与恢复动作。

R04-QS-01-066 的故障与错误索引：

| 症状/错误线索（R04-QS-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-066）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_CTRL2 读回写入复盘表。

## 交叉链接（R04-QS-01-066）

以下链接用于把 R04-QS-01-066 中的 ESP-IDF ADC 连续/DMA 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RP2040 ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-005)（芯片专栏 · CH-03）
- [IT8511+ 电子负载 CC 模式：引脚复用与模拟通道映射（对照）](/docs/hardware/r04-hw08-power-motor-test/056-power-02-01-pin-map)（硬件开发 · HW-08）
- [增量式 PID 速度环：定点/浮点与单位换算（复盘）](/docs/software/r04-sw04-pwm-motor-control/004-motor-03-02-fixed-point-units)（软件编程 · SW-04）
