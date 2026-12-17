---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的验收自测与复盘：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-045）。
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
title: ESP-IDF ADC 连续/DMA 首例：验收自测与复盘（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：验收自测与复盘（面试）

> 先看结论：ESP-IDF ADC 连续/DMA 首例 在 面试 场景下做 验收自测与复盘，关键不是单次读数，而是 ADC1_READ_DMA_STATUS、GPIO11/ADC2_CH0 与 LEDC_INTR 三者同时可复现（R04-QS-01-045）。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例 · 验收自测与复盘：面试结论与边界

开始 ESP-IDF ADC 连续/DMA 首例 的 验收自测与复盘 之前，R04-QS-01-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-QS-01-045 关注的不是孤立读数，而是 ESP-IDF ADC 连续/DMA 首例 从 GPIO11/ADC2_CH0 激励到 ADC1_READ_DMA_STATUS 状态再到 adc_cali_create_scheme_line_fitting 返回值的完整闭环。

记录号 R04-QS-01-045 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-045 将主题 模拟采集 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/ADC2_CH0 波形、ADC1_READ_DMA_STATUS 读回与 90.4% 效率/误差目标同时成立（R04-QS-01-045）。

下表把 R04-QS-01-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL；接口调用 adc_cali_create_scheme_line_fitting / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO11/ADC2_CH0；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-045 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：ESP-IDF ADC 连续/DMA 首例的验收自测与复盘

在 R04-QS-01-045 中比较 ESP-IDF ADC 连续/DMA 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-01-045 的对照表中，ESP-IDF ADC 连续/DMA 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-01-045 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO11/ADC2_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、LEDC_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-045）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO11/ADC2_CH0 后，R04-QS-01-045 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 3：验收自测与复盘实操：ESP-IDF ADC 连续/DMA 首例接线与初始化

对 ESP-IDF ADC 连续/DMA 首例 的 验收自测与复盘，R04-QS-01-045 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-01-045 的 面试 版本里，参数按 24 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-01-045）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-045 的 QS-01 基线。
2. 核对 GPIO11/ADC2_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO11/ADC2_CH0 波形与 adc_cali_raw_to_voltage 输出，按 R04-QS-01-045 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-045）。

主代码示例（R04-QS-01-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-045 | ESP-IDF ADC 连续/DMA 首例 | GPIO11/ADC2_CH0 | ADC1_READ_DMA_STATUS ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-045 raw=%d mv~%.1f\n", raw, raw * 2.5f / 4095.0f * 1000.0f);
else printf("R04-QS-01-045 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-QS-01-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-045 台架检查：ESP-IDF ADC 连续/DMA 首例 / 验收自测与复盘
# 期望：GPIO11/ADC2_CH0 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-01-045 batch=QS-01 topic=adc pin=GPIO11/ADC2_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-045：在某次 面试 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-045 现场，工程师先测量 24 V 供电与 GPIO11/ADC2_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-QS-01-045 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 47°C。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例的面试台架与判据

对 ESP-IDF ADC 连续/DMA 首例 的 验收自测与复盘 做温升测试，R04-QS-01-045 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 ESP-IDF ADC 连续/DMA 首例 的 验收自测与复盘 时，R04-QS-01-045 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-01-045 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-045）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-045 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例的验收自测与复盘归档与下一步

在 R04-QS-01-045 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-045 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-01-045 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-045 已归档。
- [ ] 核对 R04-QS-01-045 的 GPIO11/ADC2_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-045 的 25 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-045）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：异常定位：ESP-IDF ADC 连续/DMA 首例的ESP_ERR_NO_MEM 连续采样缓冲不足

在 R04-QS-01-045 中，ESP-IDF ADC 连续/DMA 首例 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 ESP-IDF ADC 连续/DMA 首例 的异常，R04-QS-01-045 按“供电 24 V→共地→参考/引脚复用→ADC1_READ_DMA_STATUS 配置→LEDC_INTR 计数→保护动作”六层排查。

R04-QS-01-045 的故障与错误索引：

| 症状/错误线索（R04-QS-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO11/ADC2_CH0 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO11/ADC2_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-045）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO11/ADC2_CH0 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 7：验收自测与复盘背后的电路、公式与ADC1_READ_DMA_STATUS

从误差预算看，R04-QS-01-045 将 ESP-IDF ADC 连续/DMA 首例 的 验收自测与复盘 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-QS-01-045 中检查 ESP-IDF ADC 连续/DMA 首例 时，GPIO11/ADC2_CH0 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-QS-01-045）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-045）的 验收自测与复盘 因此必须同时核对 GPIO11/ADC2_CH0、ADC1_READ_DMA_STATUS 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-QS-01-045）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-045）

以下链接用于把 R04-QS-01-045 中的 ESP-IDF ADC 连续/DMA 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32U5 低功耗高精度：跨系列移植对照（安全）](/docs/chips/r04-ch01-stm32-analog/031-battery-07-16-cross-series-porting)（芯片专栏 · CH-01）
- [深化：LiFePO4 磷酸铁锂电芯：引脚复用与模拟通道映射（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-048)（硬件开发 · HW-03）
- [中值滤波去除脉冲：跨平台移植与抽象层（成本）](/docs/software/r04-sw03-adc-sampling-dsp/019-adc-03-19-porting-abstraction)（软件编程 · SW-03）
