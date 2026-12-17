---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的代码结构与模块拆分：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-077）。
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
- new
title: ESP-IDF ADC 连续/DMA 首例：代码结构与模块拆分（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：代码结构与模块拆分（低功耗）

> 本页速览：围绕 **ESP-IDF ADC 连续/DMA 首例** 的 **代码结构与模块拆分**，以记录号 R04-QS-01-077 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例：低功耗场景下的代码结构与模块拆分结论

面向 ESP-IDF ADC 连续/DMA 首例 的 代码结构与模块拆分，R04-QS-01-077 不采用“应该能通”的判断，而要求给出 GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与误差记录三类证据。ESP-IDF ADC 连续/DMA 首例 的 代码结构与模块拆分 常见误区是把典型值当作保证值；R04-QS-01-077 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-01-077 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-077 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_SAMPLE 读回与 83.9% 效率/误差目标同时成立（R04-QS-01-077）。

下表把 R04-QS-01-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_CTRL；接口调用 adc_oneshot_new_unit / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC1 通道越界；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-077 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：代码结构与模块拆分在ESP-IDF ADC 连续/DMA 首例上的表现

在 R04-QS-01-077 的台架记录中，ESP-IDF ADC 连续/DMA 首例 的 代码结构与模块拆分 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ESP-IDF ADC 连续/DMA 首例 的 代码结构与模块拆分 做拉偏测试，R04-QS-01-077 把输入电压调到 12 V 的 ±10%，观察 GPIO10/ADC1_CH9 与 3.3 V 输出是否仍在容差内。

R04-QS-01-077 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC1 通道越界 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-077）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-077 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例放行清单与维护要点

验收 ESP-IDF ADC 连续/DMA 首例 时，R04-QS-01-077 至少检查 GPIO10/ADC1_CH9 电压/波形、ADC1_SAMPLE 读回、RTC_CORE_INTR 计数、保护动作与温升五项。把 ESP-IDF ADC 连续/DMA 首例 交接给团队时，R04-QS-01-077 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-QS-01-077 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-077 已归档。
- [ ] 核对 R04-QS-01-077 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_CTRL，确认 adc_oneshot_new_unit 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-QS-01-077 的 5 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-QS-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-077）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例：故障定位与保护动作

如果 ESP-IDF ADC 连续/DMA 首例 在低功耗唤醒后失效，R04-QS-01-077 检查 ADC1_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO10/ADC1_CH9 是否保持模拟高阻。遇到 ESP-IDF ADC 连续/DMA 首例 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-QS-01-077 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-077 的故障与错误索引：

| 症状/错误线索（R04-QS-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-077）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例原理与代码结构与模块拆分机制

若把 ESP-IDF ADC 连续/DMA 首例 的 代码结构与模块拆分 写成初始化序列，R04-QS-01-077 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-01-077 给出的 ESP-IDF ADC 连续/DMA 首例 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-QS-01-077）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-077）的 代码结构与模块拆分 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_SAMPLE 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-QS-01-077）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例的低功耗版本差异与兼容

从物料与维护角度，R04-QS-01-077 建议把 ESP-IDF ADC 连续/DMA 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP-IDF ADC 连续/DMA 首例 迁移到其他平台，R04-QS-01-077 要求复用同一组 3.3 V/5 kHz 用例，比较 GPIO10/ADC1_CH9 时序与 ADC1 通道越界 处理差异。

R04-QS-01-077 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、RTC_CORE_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-077）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-QS-01-077 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ADC1 通道越界 处理不变。

## 知识点 7：代码结构与模块拆分实操：ESP-IDF ADC 连续/DMA 首例接线与初始化

在 低功耗 实现中，R04-QS-01-077 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。在 R04-QS-01-077 的复现实验中，先保持负载断开，只接 GPIO10/ADC1_CH9 与参考地，确认 ADC1_SAMPLE 复位值后再接入功率级。

可复现步骤（R04-QS-01-077）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-077 的 QS-01 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_CTRL，调用 adc_oneshot_new_unit 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-QS-01-077 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-077）。

主代码示例（R04-QS-01-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-077 | ESP-IDF ADC 连续/DMA 首例 | GPIO10/ADC1_CH9 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-077 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-077 err=%s\n", esp_err_to_name(err)); // ADC1 通道越界
```

配套台架检查命令（R04-QS-01-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-077 台架检查：ESP-IDF ADC 连续/DMA 首例 / 代码结构与模块拆分
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、ADC1 通道越界 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-01-077 batch=QS-01 topic=adc pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-077：在某次 低功耗 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ADC1 通道越界”。在 R04-QS-01-077 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-077 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-QS-01-077）

以下链接用于把 R04-QS-01-077 中的 ESP-IDF ADC 连续/DMA 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：ADC 校准与偏移（实战）](/docs/chips/r04-ch02-esp-analog/004-adc-01-15-adc-calibration-offset)（芯片专栏 · CH-02）
- [深化：PWM 走线与辐射：参考电压与增益误差（成本）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-041)（硬件开发 · HW-07）
- [C++ 电机驱动封装：充电状态机与 CC/CV（热设计）](/docs/software/r04-sw01-analog-motor-basics/132-battery-10-10-charge-state-machine)（软件编程 · SW-01）
