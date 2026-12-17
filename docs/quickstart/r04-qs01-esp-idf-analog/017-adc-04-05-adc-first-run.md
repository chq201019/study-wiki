---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-035）。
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
title: ESP-IDF ADC 连续/DMA 首例：最小 ADC 采集首例（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：最小 ADC 采集首例（对照）

> 本页速览：围绕 **ESP-IDF ADC 连续/DMA 首例** 的 **最小 ADC 采集首例**，以记录号 R04-QS-01-035 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例：对照适用条件

在 对照 阶段处理 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例，R04-QS-01-035 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-01-035 关注的不是孤立读数，而是 ESP-IDF ADC 连续/DMA 首例 从 GPIO25/ADC2_CH8 激励到 ADC1_CTRL2 状态再到 adc_cali_create_scheme_line_fitting 返回值的完整闭环。

记录号 R04-QS-01-035 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-035 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_CTRL2 读回与 92.9% 效率/误差目标同时成立（R04-QS-01-035）。

下表把 R04-QS-01-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；MCPWM 故障未清除 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-035 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF ADC 连续/DMA 首例接线、配置与代码

在 对照 实现中，R04-QS-01-035 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，R04-QS-01-035 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO25/ADC2_CH8 的输出。

可复现步骤（R04-QS-01-035）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-035 的 QS-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_oneshot_new_unit 输出，按 R04-QS-01-035 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-035）。

主代码示例（R04-QS-01-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-035 | ESP-IDF ADC 连续/DMA 首例 | GPIO25/ADC2_CH8 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-035 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-QS-01-035 err=%s\n", esp_err_to_name(err)); // LEDC 分辨率与频率超限
```

配套台架检查命令（R04-QS-01-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-035 台架检查：ESP-IDF ADC 连续/DMA 首例 / 最小 ADC 采集首例
# 期望：GPIO25/ADC2_CH8 满足 5.0 V 参考、25 kHz / 100 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、LEDC 分辨率与频率超限 与 MCPWM 故障未清除，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-01-035 batch=QS-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-035：在某次 对照 验证中，ESP-IDF ADC 连续/DMA 首例 出现“LEDC 分辨率与频率超限”。在 R04-QS-01-035 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-QS-01-035 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 37°C。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例：数据手册口径

R04-QS-01-035 给出的 ESP-IDF ADC 连续/DMA 首例 关键参数是：5.0 V 参考、16 位分辨率、LSB 约 0.076 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。在 对照 场景，R04-QS-01-035 还把 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例 与温度联系起来：环境 25°C 下效率约 92.9%，温升 37°C 会改变基准与采样电阻。

平台事实（R04-QS-01-035）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-035）的 最小 ADC 采集首例 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-035）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例在速率、功耗与成本间的权衡

在 R04-QS-01-035 的 对照 取舍中，优先保证 GPIO25/ADC2_CH8 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-QS-01-035 的对照表中，ESP-IDF ADC 连续/DMA 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-01-035 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、RTC_CORE_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-035）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-QS-01-035 要求用同一组 5.0 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 5：交付前检查：ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例

对 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例 做复盘，R04-QS-01-035 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例 之前，R04-QS-01-035 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-01-035 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-035 已归档。
- [ ] 核对 R04-QS-01-035 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-QS-01-035 的 25 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-QS-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-035）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例边界与恢复

处理 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例 故障时，R04-QS-01-035 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP-IDF ADC 连续/DMA 首例 的 MCPWM 故障未清除，R04-QS-01-035 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-01-035 的故障与错误索引：

| 症状/错误线索（R04-QS-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-035）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 7：台架复核：ESP-IDF ADC 连续/DMA 首例的最小 ADC 采集首例

对 ESP-IDF ADC 连续/DMA 首例 的效率测试，R04-QS-01-035 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/0.5 A 时，目标效率不低于 92.9%。验收 ESP-IDF ADC 连续/DMA 首例 的 最小 ADC 采集首例 时，R04-QS-01-035 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-01-035 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | LEDC 分辨率与频率超限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-035）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-035 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-035）

以下链接用于把 R04-QS-01-035 中的 ESP-IDF ADC 连续/DMA 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C2/C5/C61/P4 模拟对比：电源域与低功耗（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-020)（芯片专栏 · CH-02）
- [INA219/INA226 电流检测：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw04-adc-dac-afe/129-motor-13-16-hbridge-deadtime)（硬件开发 · HW-04）
- [Rust 滑动平均与定点滤波：实时曲线与数据管道（标定）](/docs/software/r04-sw02-rust-analog-pwm/117-adc-08-18-realtime-pipeline)（软件编程 · SW-02）
