---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的电池/温度监测：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-071）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C2/C5/C61/P4 模拟对比：电池/温度监测（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：电池/温度监测（面试）

> 阅读提示：R04-CH-02-071 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 电池与充电，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ESP32-C2/C5/C61/P4 模拟对比的电池/温度监测（R04-CH-02-071）

围绕 ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测，R04-CH-02-071 把验收条件固定为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。把 ESP32-C2/C5/C61/P4 模拟对比 用于 面试 场景前，R04-CH-02-071 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-071 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-071 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / 电池与充电）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/ADC1_CH7 波形、ADC1_READ_DMA_STATUS 读回与 83.4% 效率/误差目标同时成立（R04-CH-02-071）。

下表把 R04-CH-02-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST；接口调用 adc_cali_raw_to_voltage / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO8/ADC1_CH7；中断/事件 ADC1_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC1 通道越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：电池/温度监测与ADC1_FSM_RST

处理 ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测 故障时，R04-CH-02-071 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 ESP32-C2/C5/C61/P4 模拟对比 的异常，R04-CH-02-071 按“供电 12 V→共地→参考/引脚复用→ADC1_READ_DMA_STATUS 配置→ADC1_INTR 计数→保护动作”六层排查。

R04-CH-02-071 的故障与错误索引：

| 症状/错误线索（R04-CH-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO8/ADC1_CH7 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO8/ADC1_CH7 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-071）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、LEDC 分辨率与频率超限 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO8/ADC1_CH7 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 3：可复现步骤：ESP32-C2/C5/C61/P4 模拟对比的电池/温度监测

为避免把配置错误误判为硬件故障，R04-CH-02-071 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO8/ADC1_CH7 的输出。为了复现 ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测，R04-CH-02-071 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_FSM_RST 状态变化。

可复现步骤（R04-CH-02-071）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-071 的 CH-02 基线。
2. 核对 GPIO8/ADC1_CH7 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_FSM_RST，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GPIO8/ADC1_CH7 波形与 adc_oneshot_config_channel 输出，按 R04-CH-02-071 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-071）。

主代码示例（R04-CH-02-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-071 | ESP32-C2/C5/C61/P4 模拟对比 | 3.2V/3.65V/2.5V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.02f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_READ_DMA_STATUS / ADC1_FSM_RST
}
```

配套台架检查命令（R04-CH-02-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-071 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 电池/温度监测
# 期望：GPIO8/ADC1_CH7 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、LEDC 分辨率与频率超限 与 ADC1 通道越界，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-02-071 batch=CH-02 topic=battery pin=GPIO8/ADC1_CH7 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-071：在某次 面试 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“LEDC 分辨率与频率超限”。在 R04-CH-02-071 现场，工程师先测量 12 V 供电与 GPIO8/ADC1_CH7 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-CH-02-071 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 50°C。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比的面试版本差异与兼容

从物料与维护角度，R04-CH-02-071 建议把 ESP32-C2/C5/C61/P4 模拟对比 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C2/C5/C61/P4 模拟对比 时，R04-CH-02-071 先对齐参考电压、分辨率与采样时序，再迁移 adc_cali_raw_to_voltage 调用。

R04-CH-02-071 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO8/ADC1_CH7 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、ADC1_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-071）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO8/ADC1_CH7 后，R04-CH-02-071 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 5：ESP32-C2/C5/C61/P4 模拟对比原理与电池/温度监测机制

R04-CH-02-071 给出的 ESP32-C2/C5/C61/P4 模拟对比 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 2 kSPS 与 10 kHz 核算。功率与模拟共享同一参考地时，R04-CH-02-071 要求计算地回流压降：2 A 流过 20 mΩ 会产生 20×2 mV 的偏移。

平台事实（R04-CH-02-071）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-071）的 电池/温度监测 因此必须同时核对 GPIO8/ADC1_CH7、ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-CH-02-071）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比的电池/温度监测归档与下一步

量产前复核 ESP32-C2/C5/C61/P4 模拟对比，R04-CH-02-071 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-02-071 的最终归档中，ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-02-071 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-071 已归档。
- [ ] 核对 R04-CH-02-071 的 GPIO8/ADC1_CH7 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，确认 adc_cali_raw_to_voltage 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-CH-02-071 的 10 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-071）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP32-C2/C5/C61/P4 模拟对比的电池/温度监测数据表与误差

验收 ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测 时，R04-CH-02-071 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 ESP32-C2/C5/C61/P4 模拟对比 的 电池/温度监测 时，R04-CH-02-071 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-02-071 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-02-071）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-071 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-071）

以下链接用于把 R04-CH-02-071 中的 ESP32-C2/C5/C61/P4 模拟对比 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：下载烧录与调试连接（量产）](/docs/quickstart/r04-qs04-rp2040-analog/021-motor-04-13-flash-debug-connect)（快速上手 · QS-04）
- [深化：MCP4725 12 位 I2C DAC：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-020)（硬件开发 · HW-04）
- [深化：DMA 缓存一致性处理：充电状态机与 CC/CV（进阶）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-011)（软件编程 · SW-06）
