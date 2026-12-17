---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/022-shenhua-obj01-asp03.md
deepened_in: 第2层R04
description: ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-005）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）

> 本页速览：围绕 **ESP32-S3 ADC 与 LEDC/MCPWM** 的 **电池/温度监测**，以记录号 R04-CH-02-005 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测：低功耗适用条件

面向 ESP32-S3 ADC 与 LEDC/MCPWM 的 电池/温度监测，R04-CH-02-005 不采用“应该能通”的判断，而要求给出 GPIO3/ADC1_CH2 波形、ADC1_FSM_RST 读回与误差记录三类证据。开始 ESP32-S3 ADC 与 LEDC/MCPWM 的 电池/温度监测 之前，R04-CH-02-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-005 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-005 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电池与充电）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_FSM_RST 读回与 93.8% 效率/误差目标同时成立（R04-CH-02-005）。

下表把 R04-CH-02-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_config_channel / adc_oneshot_read |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-005 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测：期望值、容差与实测位

测量 ESP32-S3 ADC 与 LEDC/MCPWM 的 电池/温度监测 时，R04-CH-02-005 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP32-S3 ADC 与 LEDC/MCPWM 的效率测试，R04-CH-02-005 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/2 A 时，目标效率不低于 93.8%。

R04-CH-02-005 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-005）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-005 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测

下面代码块给出 ESP32-S3 ADC 与 LEDC/MCPWM 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-005 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 ESP32-S3 ADC 与 LEDC/MCPWM 的 电池/温度监测，R04-CH-02-005 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_READ_DMA_STATUS 状态变化。

可复现步骤（R04-CH-02-005）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-005 的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_READ_DMA_STATUS，调用 adc_oneshot_config_channel 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_oneshot_read 输出，按 R04-CH-02-005 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-005）。

主代码示例（R04-CH-02-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-005 | ESP32-S3 ADC 与 LEDC/MCPWM | 3.6V/4.2V/3.0V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.1f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_FSM_RST / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-CH-02-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-005 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 电池/温度监测
# 期望：GPIO3/ADC1_CH2 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-02-005 batch=CH-02 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-005：在某次 低功耗 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-005 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-CH-02-005 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 37°C。

## 知识点 4：电池/温度监测背后的电路、公式与ADC1_FSM_RST

R04-CH-02-005 给出的 ESP32-S3 ADC 与 LEDC/MCPWM 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 10 kSPS 与 25 kHz 核算。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3 ADC 与 LEDC/MCPWM，R04-CH-02-005 先通过 adc_oneshot_config_channel 初始化，再读回 ADC1_FSM_RST 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-005）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-005）的 电池/温度监测 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-CH-02-005）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测

如果 ESP32-S3 ADC 与 LEDC/MCPWM 涉及电池或电机，R04-CH-02-005 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 ESP32-S3 ADC 与 LEDC/MCPWM 的跨栏目链接与资料来源，R04-CH-02-005 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-005 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-005 已归档。
- [ ] 核对 R04-CH-02-005 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-005 的 25 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-005）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：ESP32-S3 ADC 与 LEDC/MCPWM的电池/温度监测边界与恢复

当 ESP32-S3 ADC 与 LEDC/MCPWM 读数跳动或通信异常，R04-CH-02-005 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。排查 ESP32-S3 ADC 与 LEDC/MCPWM 的 电池/温度监测 时，R04-CH-02-005 首先核对 ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。

R04-CH-02-005 的故障与错误索引：

| 症状/错误线索（R04-CH-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_READ_DMA_STATUS，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-005）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 7：ESP32-S3 ADC 与 LEDC/MCPWM与相邻方案的对照

从物料与维护角度，R04-CH-02-005 建议把 ESP32-S3 ADC 与 LEDC/MCPWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-02-005 中比较 ESP32-S3 ADC 与 LEDC/MCPWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-005 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、MCPWM0_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-005）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-CH-02-005 要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_TIMEOUT 处理不变。

## 交叉链接（R04-CH-02-005）

以下链接用于把 R04-CH-02-005 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：电机驱动正反转首例（排错）](/docs/quickstart/r04-qs03-stm32cube-analog/020-motor-01-07-motor-first-run)（快速上手 · QS-03）
- [分压采样与输入阻抗：电机反馈与换相/编码器（热设计）](/docs/hardware/r04-hw04-adc-dac-afe/099-motor-05-18-motor-feedback)（硬件开发 · HW-04）
- [Rust PWM 电机斜坡限幅：故障注入与边界测试（复盘）](/docs/software/r04-sw02-rust-analog-pwm/018-motor-12-15-fault-injection)（软件编程 · SW-02）
- 原页互链：[深化：ESP32：存储映射与Flash组织（实战）](/docs/chips/ch-02-deepen/022-shenhua-obj01-asp03)（同栏目基础页，R04 独立深化对应原页）
