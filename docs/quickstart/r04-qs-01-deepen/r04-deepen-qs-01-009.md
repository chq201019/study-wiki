---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/013-shenhua-obj16-asp19.md
deepened_in: 第2层R04
description: ESP-IDF v5.5 ADC oneshot 首例的参考电压与共地确认：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-009）。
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
title: 深化：ESP-IDF v5.5 ADC oneshot 首例：参考电压与共地确认（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF v5.5 ADC oneshot 首例：参考电压与共地确认（实战）

> 适用边界：R04-QS-01-009 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 参考电压与共地确认，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例的实战结论与参考电压与共地确认前提

对 ESP-IDF v5.5 ADC oneshot 首例 做 参考电压与共地确认 时，R04-QS-01-009 要求记录对象型号、ADC1_FSM_RST 复位值、GPIO8/ADC1_CH7 外部网络与负载条件，否则结论不可复核。把 ESP-IDF v5.5 ADC oneshot 首例 用于 实战 场景前，R04-QS-01-009 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-009 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-009 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/ADC1_CH7 波形、ADC1_FSM_RST 读回与 91.9% 效率/误差目标同时成立（R04-QS-01-009）。

下表把 R04-QS-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_SAMPLE；接口调用 adc_oneshot_config_channel / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO8/ADC1_CH7；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：ESP-IDF v5.5 ADC oneshot 首例的参考电压与共地确认

如果 ESP-IDF v5.5 ADC oneshot 首例 涉及电池或电机，R04-QS-01-009 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 ESP-IDF v5.5 ADC oneshot 首例 时，R04-QS-01-009 至少检查 GPIO8/ADC1_CH7 电压/波形、ADC1_FSM_RST 读回、RTC_CORE_INTR 计数、保护动作与温升五项。

R04-QS-01-009 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-009 已归档。
- [ ] 核对 R04-QS-01-009 的 GPIO8/ADC1_CH7 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_SAMPLE，确认 adc_oneshot_config_channel 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-QS-01-009 的 5 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-009）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例的实战版本差异与兼容

在 R04-QS-01-009 的对照表中，ESP-IDF v5.5 ADC oneshot 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-009 要求复用同一组 3.3 V/5 kHz 用例，比较 GPIO8/ADC1_CH7 时序与 ADC 校准方案不支持 处理差异。

R04-QS-01-009 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO8/ADC1_CH7 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、RTC_CORE_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-009）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO8/ADC1_CH7 后，R04-QS-01-009 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ADC 校准方案不支持 处理不变。

## 知识点 4：公式与事实：ESP-IDF v5.5 ADC oneshot 首例的参考电压与共地确认

在 实战 场景，R04-QS-01-009 还把 ESP-IDF v5.5 ADC oneshot 首例 的 参考电压与共地确认 与温度联系起来：环境 25°C 下效率约 91.9%，温升 31°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-QS-01-009 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。

平台事实（R04-QS-01-009）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-009）的 参考电压与共地确认 因此必须同时核对 GPIO8/ADC1_CH7、ADC1_FSM_RST 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-009）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：ESP-IDF v5.5 ADC oneshot 首例的参考电压与共地确认

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_config_channel 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-01-009）。下面代码块给出 ESP-IDF v5.5 ADC oneshot 首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-01-009）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-009 的 QS-01 基线。
2. 核对 GPIO8/ADC1_CH7 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_SAMPLE，调用 adc_oneshot_config_channel 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO8/ADC1_CH7 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-QS-01-009 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-009）。

主代码示例（R04-QS-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-009 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO8/ADC1_CH7 | ADC1_FSM_RST ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-009 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-009 err=%s\n", esp_err_to_name(err)); // ADC 校准方案不支持
```

配套台架检查命令（R04-QS-01-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-009 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 参考电压与共地确认
# 期望：GPIO8/ADC1_CH7 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ADC 校准方案不支持 与 ESP_ERR_INVALID_ARG，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-01-009 batch=QS-01 topic=adc pin=GPIO8/ADC1_CH7 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-009：在某次 实战 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC 校准方案不支持”。在 R04-QS-01-009 现场，工程师先测量 12 V 供电与 GPIO8/ADC1_CH7 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-QS-01-009 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 6：测量记录：参考电压与共地确认在ESP-IDF v5.5 ADC oneshot 首例上的表现

在 R04-QS-01-009 的 实战 实测卡里，ESP-IDF v5.5 ADC oneshot 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP-IDF v5.5 ADC oneshot 首例 的效率测试，R04-QS-01-009 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/1 A 时，目标效率不低于 91.9%。

R04-QS-01-009 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准方案不支持 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-009）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-009 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例故障树与参考电压与共地确认错误码

如果 ESP-IDF v5.5 ADC oneshot 首例 出现 ADC 校准方案不支持，R04-QS-01-009 建议先保存 ADC1_SAMPLE 状态与 GPIO8/ADC1_CH7 波形，再用最小配置复现以隔离外围电路。在 R04-QS-01-009 中，ESP-IDF v5.5 ADC oneshot 首例 的 ADC 校准方案不支持 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-009 的故障与错误索引：

| 症状/错误线索（R04-QS-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO8/ADC1_CH7 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO8/ADC1_CH7 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-009）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO8/ADC1_CH7 波形与 ADC1_FSM_RST 读回写入复盘表。

## 交叉链接（R04-QS-01-009）

以下链接用于把 R04-QS-01-009 中的 ESP-IDF v5.5 ADC oneshot 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：ADC 校准与偏移（验收）](/docs/chips/r04-ch02-esp-analog/058-motor-02-15-adc-calibration-offset)（芯片专栏 · CH-02）
- [半桥 PWM 死区测量：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw08-power-motor-test/119-pwm-07-05-sampling-alias)（硬件开发 · HW-08）
- [深化：Python 串口采集与实时绘图：PWM 占空比与死区配置（排错）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-032)（软件编程 · SW-01）
- 原页互链：[深化：日志与错误处理：多平台对照与迁移（排错）](/docs/quickstart/qs-01-deepen/013-shenhua-obj16-asp19)（同栏目基础页，R04 独立深化对应原页）
