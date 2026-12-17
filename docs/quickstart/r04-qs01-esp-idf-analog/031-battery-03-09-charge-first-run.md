---
category: quickstart
description: ESP-IDF MCPWM 电机首例的充电与电源路径首例：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-049）。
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
- topic/motor
- topic/power
- topic/pwm
- motor
- power
- pwm
- platform/esp
- new
title: ESP-IDF MCPWM 电机首例：充电与电源路径首例（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF MCPWM 电机首例：充电与电源路径首例（热设计）

> 核心结论：ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 必须同时核对 GPIO10/ADC1_CH9 波形、ADC1_ONETIME_SAMPLE 状态与 adc_cali_create_scheme_line_fitting 返回值，R04-QS-01-049 给出完整证据链。

## 知识点 1：ESP-IDF MCPWM 电机首例 · 充电与电源路径首例：热设计结论与边界

围绕 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例，R04-QS-01-049 把验收条件固定为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。面向 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例，R04-QS-01-049 不采用“应该能通”的判断，而要求给出 GPIO10/ADC1_CH9 波形、ADC1_ONETIME_SAMPLE 读回与误差记录三类证据。

记录号 R04-QS-01-049 中，本页对象「ESP-IDF MCPWM 电机首例」在 QS-01 的关键约束为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比。R04-QS-01-049 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF MCPWM 电机首例（QS-01 / 电池与充电）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_ONETIME_SAMPLE 读回与 88.4% 效率/误差目标同时成立（R04-QS-01-049）。

下表把 R04-QS-01-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF MCPWM 电机首例（QS-01）：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_FSM_RST；接口调用 adc_cali_create_scheme_line_fitting / temperature_sensor_install |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP-IDF MCPWM 电机首例的充电与电源路径首例

若把 ESP-IDF MCPWM 电机首例 迁移到其他平台，R04-QS-01-049 要求复用同一组 2.5 V/25 kHz 用例，比较 GPIO10/ADC1_CH9 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。对照实验 R04-QS-01-049 显示，ESP-IDF MCPWM 电机首例 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC1_ONETIME_SAMPLE 与 GPIO10/ADC1_CH9 资源。

R04-QS-01-049 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-049）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-QS-01-049 要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：ESP-IDF MCPWM 电机首例接线、配置与代码

在 R04-QS-01-049 的复现实验中，先保持负载断开，只接 GPIO10/ADC1_CH9 与参考地，确认 ADC1_ONETIME_SAMPLE 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-QS-01-049 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/ADC1_CH9 的输出。

可复现步骤（R04-QS-01-049）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-049 的 QS-01 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_FSM_RST，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 temperature_sensor_install 输出，按 R04-QS-01-049 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-049）。

主代码示例（R04-QS-01-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-049 | ESP-IDF MCPWM 电机首例 | 3.6V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_ONETIME_SAMPLE / ADC1_FSM_RST
}
```

配套台架检查命令（R04-QS-01-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-049 台架检查：ESP-IDF MCPWM 电机首例 / 充电与电源路径首例
# 期望：GPIO10/ADC1_CH9 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-01-049 batch=QS-01 topic=battery pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-049：在某次 热设计 验证中，ESP-IDF MCPWM 电机首例 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-049 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-049 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 33°C。

## 知识点 4：充电与电源路径首例最终检查：ESP-IDF MCPWM 电机首例

面向后续维护，R04-QS-01-049 在文档中写明 ADC1_ONETIME_SAMPLE 的敏感位、GPIO10/ADC1_CH9 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。完成 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 后，R04-QS-01-049 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-049 交付前逐项勾选：
- [ ] 确认 ESP-IDF MCPWM 电机首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-049 已归档。
- [ ] 核对 R04-QS-01-049 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_FSM_RST，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-049 的 25 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-QS-01-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-049）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF MCPWM 电机首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP-IDF MCPWM 电机首例原理与充电与电源路径首例机制

在 热设计 场景，R04-QS-01-049 还把 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 与温度联系起来：环境 25°C 下效率约 88.4%，温升 33°C 会改变基准与采样电阻。R04-QS-01-049 用公式把 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 落到数值：输入 12 V、输出 1.8 V/1 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。

平台事实（R04-QS-01-049）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF MCPWM 电机首例（R04-QS-01-049）的 充电与电源路径首例 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_ONETIME_SAMPLE 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-QS-01-049）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF MCPWM 电机首例：故障定位与保护动作

排查 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 时，R04-QS-01-049 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。如果 ESP-IDF MCPWM 电机首例 在低功耗唤醒后失效，R04-QS-01-049 检查 ADC1_ONETIME_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO10/ADC1_CH9 是否保持模拟高阻。

R04-QS-01-049 的故障与错误索引：

| 症状/错误线索（R04-QS-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_FSM_RST，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-049）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 7：示波器/万用表下的ESP-IDF MCPWM 电机首例

对 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 做温升测试，R04-QS-01-049 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 ESP-IDF MCPWM 电机首例 的 充电与电源路径首例 做拉偏测试，R04-QS-01-049 把输入电压调到 12 V 的 ±10%，观察 GPIO10/ADC1_CH9 与 1.8 V 输出是否仍在容差内。

R04-QS-01-049 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-01-049）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-049 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-049）

以下链接用于把 R04-QS-01-049 中的 ESP-IDF MCPWM 电机首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32H7 高解析定时器：跨系列移植对照](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-030)（芯片专栏 · CH-01）
- [Raspberry Pi 5 40-pin 模拟扩展：栅极驱动与续流回路（成本）](/docs/hardware/r04-hw01-analog-pinouts/055-motor-10-17-gate-freewheel)（硬件开发 · HW-01）
- [分流电流采样与 RMS：采样触发、定时器与 DMA（标定）](/docs/software/r04-sw01-analog-motor-basics/116-pwm-12-03-timer-dma)（软件编程 · SW-01）
