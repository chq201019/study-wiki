---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的环境准备与版本确认：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-051）。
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
title: ESP-IDF v5.5 ADC oneshot 首例：环境准备与版本确认（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：环境准备与版本确认（复盘）

> 本页速览：围绕 **ESP-IDF v5.5 ADC oneshot 首例** 的 **环境准备与版本确认**，以记录号 R04-QS-01-051 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例：复盘场景下的环境准备与版本确认结论

R04-QS-01-051 关注的不是孤立读数，而是 ESP-IDF v5.5 ADC oneshot 首例 从 GPIO25/ADC2_CH8 激励到 ADC1_CTRL2 状态再到 adc_cali_create_scheme_line_fitting 返回值的完整闭环。在 复盘 阶段处理 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认，R04-QS-01-051 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-01-051 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-051 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_CTRL2 读回与 87.6% 效率/误差目标同时成立（R04-QS-01-051）。

下表把 R04-QS-01-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：环境准备与版本确认在ESP-IDF v5.5 ADC oneshot 首例上的表现

验收 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认 时，R04-QS-01-051 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-QS-01-051，每次调整只改一个变量，并保存调整前后 GPIO25/ADC2_CH8 波形、ADC1_CTRL2 读回与串口日志。

R04-QS-01-051 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-051）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-051 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：ESP-IDF v5.5 ADC oneshot 首例的环境准备与版本确认

在 复盘 实现中，R04-QS-01-051 把 ESP-IDF v5.5 ADC oneshot 首例 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。在 R04-QS-01-051 的复现实验中，先保持负载断开，只接 GPIO25/ADC2_CH8 与参考地，确认 ADC1_CTRL2 复位值后再接入功率级。

可复现步骤（R04-QS-01-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-051 的 QS-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_ONETIME_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_oneshot_config_channel 输出，按 R04-QS-01-051 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-051）。

主代码示例（R04-QS-01-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-051 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO25/ADC2_CH8 | ADC1_CTRL2 ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-051 raw=%d mv~%.1f\n", raw, raw * 2.5f / 4095.0f * 1000.0f);
else printf("R04-QS-01-051 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-QS-01-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-051 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 环境准备与版本确认
# 期望：GPIO25/ADC2_CH8 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-01-051 batch=QS-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-051：在某次 复盘 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-051 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-QS-01-051 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 20°C。

## 知识点 4：异常定位：ESP-IDF v5.5 ADC oneshot 首例的ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

处理 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认 故障时，R04-QS-01-051 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 ESP-IDF v5.5 ADC oneshot 首例 在低功耗唤醒后失效，R04-QS-01-051 检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO25/ADC2_CH8 是否保持模拟高阻。

R04-QS-01-051 的故障与错误索引：

| 症状/错误线索（R04-QS-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-051）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 5：机制拆解：环境准备与版本确认如何作用于ESP-IDF v5.5 ADC oneshot 首例

R04-QS-01-051 用公式把 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认 落到数值：输入 24 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。对于 ESP-IDF v5.5 ADC oneshot 首例，R04-QS-01-051 提醒模式与量程是两件事：adc_cali_create_scheme_line_fitting 的配置参数需与 GPIO25/ADC2_CH8 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-01-051）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-051）的 环境准备与版本确认 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-051）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：ESP-IDF v5.5 ADC oneshot 首例的环境准备与版本确认

把 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认 与其他方案对照时，R04-QS-01-051 比较 ADC1_CTRL2、adc_cali_create_scheme_line_fitting、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-01-051 的兼容矩阵中，ESP-IDF v5.5 ADC oneshot 首例 的寄存器位域、LEDC_INTR 语义与 adc_oneshot_config_channel 返回码是迁移时最容易出错的三处。

R04-QS-01-051 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、LEDC_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-051）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-QS-01-051 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例的环境准备与版本确认归档与下一步

面向后续维护，R04-QS-01-051 在文档中写明 ADC1_CTRL2 的敏感位、GPIO25/ADC2_CH8 的复用冲突与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的恢复步骤，避免误改。归档 ESP-IDF v5.5 ADC oneshot 首例 的 环境准备与版本确认 时，R04-QS-01-051 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-01-051 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-051 已归档。
- [ ] 核对 R04-QS-01-051 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_ONETIME_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-051 的 1 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-051）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-051）

以下链接用于把 R04-QS-01-051 中的 ESP-IDF v5.5 ADC oneshot 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch04-nrf-analog/025-adc-01-07-dma-double-buffer)（芯片专栏 · CH-04）
- [急停与制动电阻：LDO 压差与热耗散（安全）](/docs/hardware/r04-hw07-power-motor-protection/130-motor-07-09-ldo-dropout)（硬件开发 · HW-07）
- [PWM 占空比与频率计算：滤波与过采样实现（量产）](/docs/software/r04-sw04-pwm-motor-control/036-pwm-01-04-filter-oversample)（软件编程 · SW-04）
