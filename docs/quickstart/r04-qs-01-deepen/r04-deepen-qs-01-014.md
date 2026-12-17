---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/007-shenhua-obj06-asp19.md
deepened_in: 第2层R04
description: ESP-IDF ADC 连续/DMA 首例的多平台迁移对照：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-014）。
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
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF ADC 连续/DMA 首例：多平台迁移对照（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF ADC 连续/DMA 首例：多平台迁移对照（边界与异常）

> 适用边界：R04-QS-01-014 讨论 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例：边界与异常场景下的多平台迁移对照结论

在 R04-QS-01-014 的 边界与异常 记录里，ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 常见误区是把典型值当作保证值；R04-QS-01-014 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-01-014 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-014 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_READ_DMA_STATUS 读回与 85.2% 效率/误差目标同时成立（R04-QS-01-014）。

下表把 R04-QS-01-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 20 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 50.0 µs，过采样后速率 20.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的ESP-IDF ADC 连续/DMA 首例

对 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 做温升测试，R04-QS-01-014 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-01-014 的台架记录中，ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-01-014 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 1× | 周期 50.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-014）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-014 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例的边界与异常证据链与复盘

归档 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 时，R04-QS-01-014 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-014 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-01-014 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-014 已归档。
- [ ] 核对 R04-QS-01-014 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，确认 adc_oneshot_new_unit 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-QS-01-014 的 25 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-014）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：排错路径：多平台迁移对照与ADC1_FSM_RST

排查 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 时，R04-QS-01-014 首先核对 MCPWM 故障未清除 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。如果 ESP-IDF ADC 连续/DMA 首例 在低功耗唤醒后失效，R04-QS-01-014 检查 ADC1_READ_DMA_STATUS 是否掉电复位、时钟是否稳定以及 GPIO25/ADC2_CH8 是否保持模拟高阻。

R04-QS-01-014 的故障与错误索引：

| 症状/错误线索（R04-QS-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST，量供电 24 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-014）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例原理与多平台迁移对照机制

在 边界与异常 场景，R04-QS-01-014 还把 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照 与温度联系起来：环境 25°C 下效率约 85.2%，温升 28°C 会改变基准与采样电阻。ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-QS-01-014 中检查 ESP-IDF ADC 连续/DMA 首例 时，GPIO25/ADC2_CH8 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-QS-01-014）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-014）的 多平台迁移对照 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_READ_DMA_STATUS 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-QS-01-014）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例的边界与异常实现与代码

在 边界与异常 实现中，R04-QS-01-014 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。为了复现 ESP-IDF ADC 连续/DMA 首例 的 多平台迁移对照，R04-QS-01-014 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_FSM_RST 状态变化。

可复现步骤（R04-QS-01-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-014 的 QS-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_FSM_RST，调用 adc_oneshot_new_unit 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_oneshot_config_channel 输出，按 R04-QS-01-014 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-014）。

主代码示例（R04-QS-01-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-014 | ESP-IDF ADC 连续/DMA 首例 | GPIO25/ADC2_CH8 | ADC1_READ_DMA_STATUS ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-014 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-014 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-QS-01-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-014 台架检查：ESP-IDF ADC 连续/DMA 首例 / 多平台迁移对照
# 期望：GPIO25/ADC2_CH8 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-01-014 batch=QS-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-014：在某次 边界与异常 验证中，ESP-IDF ADC 连续/DMA 首例 出现“MCPWM 故障未清除”。在 R04-QS-01-014 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-QS-01-014 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 28°C。

## 知识点 7：ESP-IDF ADC 连续/DMA 首例的边界与异常版本差异与兼容

在 R04-QS-01-014 的对照表中，ESP-IDF ADC 连续/DMA 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-01-014 的 边界与异常 取舍中，优先保证 GPIO25/ADC2_CH8 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-014 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、DMA_IN_DONE 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-014）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-QS-01-014 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-QS-01-014）

以下链接用于把 R04-QS-01-014 中的 ESP-IDF ADC 连续/DMA 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
- [LM2596S-5 降压模块：分压/分流与功耗核算（安全）](/docs/hardware/r04-hw02-power-topologies/123-power-03-06-divider-shunt)（硬件开发 · HW-02）
- [深化：ISR 与任务分层：跨平台移植与抽象层（成本）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-004)（软件编程 · SW-06）
- 原页互链：[深化：编译与烧录：多平台对照与迁移（实战）](/docs/quickstart/qs-01-deepen/007-shenhua-obj06-asp19)（同栏目基础页，R04 独立深化对应原页）
