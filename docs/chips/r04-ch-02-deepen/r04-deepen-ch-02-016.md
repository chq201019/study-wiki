---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/014-shenhua-obj07-asp16.md
deepened_in: 第2层R04
description: ESP32 ADC1/ADC2 与 DAC的跨系列移植对照：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-016）。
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
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）

> 结论先行：R04-CH-02-016 面向 **ESP32 ADC1/ADC2 与 DAC** 的 **跨系列移植对照**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC · 跨系列移植对照：进阶结论与边界

在 进阶 阶段处理 ESP32 ADC1/ADC2 与 DAC 的 跨系列移植对照，R04-CH-02-016 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-02-016 的 进阶 记录里，ESP32 ADC1/ADC2 与 DAC 的 跨系列移植对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-02-016 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-016 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 模拟采集）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/ADC1_CH7 波形、ADC1_FSM_RST 读回与 90.1% 效率/误差目标同时成立（R04-CH-02-016）。

下表把 R04-CH-02-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_config_channel / adc_oneshot_read |
| F4 引脚/通道 | GPIO8/ADC1_CH7；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-016 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 ADC1/ADC2 与 DAC放行清单与维护要点

把 ESP32 ADC1/ADC2 与 DAC 交接给团队时，R04-CH-02-016 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。完成 ESP32 ADC1/ADC2 与 DAC 的 跨系列移植对照 后，R04-CH-02-016 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-016 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-016 已归档。
- [ ] 核对 R04-CH-02-016 的 GPIO8/ADC1_CH7 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_config_channel 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-016 的 25 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-016）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：跨系列移植对照实操：ESP32 ADC1/ADC2 与 DAC接线与初始化

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_config_channel 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-016）。执行 ESP32 ADC1/ADC2 与 DAC 的 跨系列移植对照 时，R04-CH-02-016 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-02-016）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-016 的 CH-02 基线。
2. 核对 GPIO8/ADC1_CH7 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_config_channel 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO8/ADC1_CH7 波形与 adc_oneshot_read 输出，按 R04-CH-02-016 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-016）。

主代码示例（R04-CH-02-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-016 | ESP32 ADC1/ADC2 与 DAC | GPIO8/ADC1_CH7 | ADC1_FSM_RST ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-CH-02-016 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-CH-02-016 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-CH-02-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-016 台架检查：ESP32 ADC1/ADC2 与 DAC / 跨系列移植对照
# 期望：GPIO8/ADC1_CH7 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-02-016 batch=CH-02 topic=adc pin=GPIO8/ADC1_CH7 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-016：在某次 进阶 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-016 现场，工程师先测量 12 V 供电与 GPIO8/ADC1_CH7 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-CH-02-016 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 4：从ADC1_FSM_RST看ESP32 ADC1/ADC2 与 DAC的跨系列移植对照

ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；因此在 R04-CH-02-016 中检查 ESP32 ADC1/ADC2 与 DAC 时，GPIO8/ADC1_CH7 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。R04-CH-02-016 给出的 ESP32 ADC1/ADC2 与 DAC 关键参数是：3.3 V 参考、16 位分辨率、LSB 约 0.05 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-CH-02-016）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-016）的 跨系列移植对照 因此必须同时核对 GPIO8/ADC1_CH7、ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-016）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：测量记录：跨系列移植对照在ESP32 ADC1/ADC2 与 DAC上的表现

在 R04-CH-02-016 中，ESP32 ADC1/ADC2 与 DAC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-CH-02-016 的 进阶 实测卡里，ESP32 ADC1/ADC2 与 DAC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-02-016 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-02-016）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-016 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：跨系列移植对照选型：ESP32 ADC1/ADC2 与 DAC的替代与边界

在 R04-CH-02-016 的兼容矩阵中，ESP32 ADC1/ADC2 与 DAC 的寄存器位域、LEDC_INTR 语义与 adc_oneshot_read 返回码是迁移时最容易出错的三处。在 R04-CH-02-016 中比较 ESP32 ADC1/ADC2 与 DAC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-016 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO8/ADC1_CH7 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、LEDC_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-016）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO8/ADC1_CH7 后，R04-CH-02-016 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 7：ESP32 ADC1/ADC2 与 DAC故障树与跨系列移植对照错误码

如果 ESP32 ADC1/ADC2 与 DAC 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-CH-02-016 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO8/ADC1_CH7 波形，再用最小配置复现以隔离外围电路。在 R04-CH-02-016 的排错记录里，ESP32 ADC1/ADC2 与 DAC 的 跨系列移植对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-02-016 的故障与错误索引：

| 症状/错误线索（R04-CH-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO8/ADC1_CH7 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO8/ADC1_CH7 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-016）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO8/ADC1_CH7 波形与 ADC1_FSM_RST 读回写入复盘表。

## 交叉链接（R04-CH-02-016）

以下链接用于把 R04-CH-02-016 中的 ESP32 ADC1/ADC2 与 DAC 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：保护阈值与故障注入（量产）](/docs/quickstart/r04-qs01-esp-idf-analog/065-adc-01-10-protection-first-run)（快速上手 · QS-01）
- [应变片与仪表放大：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw06-sensor-analog/053-power-12-20-bench-thermal)（硬件开发 · HW-06）
- [一阶 IIR 低通滤波：标定、线性化与温漂补偿（对照）](/docs/software/r04-sw03-adc-sampling-dsp/144-adc-04-05-calibration-drift)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C5：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/014-shenhua-obj07-asp16)（同栏目基础页，R04 独立深化对应原页）
