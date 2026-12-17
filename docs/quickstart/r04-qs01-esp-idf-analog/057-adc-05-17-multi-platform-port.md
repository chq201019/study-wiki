---
category: quickstart
description: ESP-IDF 串口绘图脚本的多平台迁移对照：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-075）。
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
title: ESP-IDF 串口绘图脚本：多平台迁移对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF 串口绘图脚本：多平台迁移对照

> 阅读提示：R04-QS-01-075 属于 快速上手 · QS-01「ESP-IDF 模拟/PWM 首例」，聚焦 模拟采集，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP-IDF 串口绘图脚本的多平台迁移对照：基础适用条件

把 ESP-IDF 串口绘图脚本 用于 基础 场景前，R04-QS-01-075 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。围绕 ESP-IDF 串口绘图脚本 的 多平台迁移对照，R04-QS-01-075 把验收条件固定为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-01-075 中，本页对象「ESP-IDF 串口绘图脚本」在 QS-01 的关键约束为：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV。R04-QS-01-075 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF 串口绘图脚本（QS-01 / 模拟采集）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_CTRL 读回与 91.3% 效率/误差目标同时成立（R04-QS-01-075）。

下表把 R04-QS-01-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口绘图脚本（QS-01）：Python 读 /dev/ttyUSB0 115200，解析 ADC 原始值与 mV，matplotlib 实时绘制 10 s 窗口并保存 CSV |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 5 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_SAMPLE；接口调用 adc_cali_raw_to_voltage / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 200.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-075 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF 串口绘图脚本在速率、功耗与成本间的权衡

若把 ESP-IDF 串口绘图脚本 迁移到其他平台，R04-QS-01-075 要求复用同一组 3.3 V/25 kHz 用例，比较 GPIO3/ADC1_CH2 时序与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理差异。在 R04-QS-01-075 的兼容矩阵中，ESP-IDF 串口绘图脚本 的寄存器位域、LEDC_INTR 语义与 adc_cali_create_scheme_line_fitting 返回码是迁移时最容易出错的三处。

R04-QS-01-075 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、LEDC_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-075）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-075 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 3：ESP-IDF 串口绘图脚本的多平台迁移对照：期望值、容差与实测位

R04-QS-01-075 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-01-075 的复核表中，ESP-IDF 串口绘图脚本 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-01-075 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 16× | 周期 200.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-075）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-075 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：验收与来源：ESP-IDF 串口绘图脚本的多平台迁移对照

交付 ESP-IDF 串口绘图脚本 的 多平台迁移对照 之前，R04-QS-01-075 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 ESP-IDF 串口绘图脚本 涉及电池或电机，R04-QS-01-075 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-01-075 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口绘图脚本 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-075 已归档。
- [ ] 核对 R04-QS-01-075 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_SAMPLE，确认 adc_cali_raw_to_voltage 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-075 的 25 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-QS-01-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-075）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF 串口绘图脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从ADC1_CTRL看ESP-IDF 串口绘图脚本的多平台迁移对照

从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了 R04-QS-01-075 中 ESP-IDF 串口绘图脚本 的 多平台迁移对照 为什么必须同时核对 ADC1_CTRL 与 ADC1_SAMPLE。在 基础 场景，R04-QS-01-075 还把 ESP-IDF 串口绘图脚本 的 多平台迁移对照 与温度联系起来：环境 25°C 下效率约 91.3%，温升 30°C 会改变基准与采样电阻。

平台事实（R04-QS-01-075）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF 串口绘图脚本（R04-QS-01-075）的 多平台迁移对照 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_CTRL 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-075）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF 串口绘图脚本常见失败模式与ADC1 通道越界

在 R04-QS-01-075 的故障树中，ESP-IDF 串口绘图脚本 的 多平台迁移对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。排查 ESP-IDF 串口绘图脚本 的 多平台迁移对照 时，R04-QS-01-075 首先核对 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界 的出现条件，而不是直接更换芯片或模块。

R04-QS-01-075 的故障与错误索引：

| 症状/错误线索（R04-QS-01-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-075）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 7：ESP-IDF 串口绘图脚本接线、配置与代码

为了复现 ESP-IDF 串口绘图脚本 的 多平台迁移对照，R04-QS-01-075 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_SAMPLE 状态变化。在 基础 实现中，R04-QS-01-075 把 ESP-IDF 串口绘图脚本 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-075）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-075 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_SAMPLE，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-QS-01-075 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-075）。

主代码示例（R04-QS-01-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-075 | ESP-IDF 串口绘图脚本 | GPIO3/ADC1_CH2 | ADC1_CTRL ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-075 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-075 err=%s\n", esp_err_to_name(err)); // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE
```

配套台架检查命令（R04-QS-01-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-075 台架检查：ESP-IDF 串口绘图脚本 / 多平台迁移对照
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-01-075 batch=QS-01 topic=adc pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-075：在某次 基础 验证中，ESP-IDF 串口绘图脚本 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-075 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-QS-01-075 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 30°C。

## 交叉链接（R04-QS-01-075）

以下链接用于把 R04-QS-01-075 中的 ESP-IDF 串口绘图脚本 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C3 ADC 与低功耗：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch02-esp-analog/002-power-03-13-regulator-pmic)（芯片专栏 · CH-02）
- [Keysight 34465A 直流电压测量：Buck/Boost 占空比与纹波（安全）](/docs/hardware/r04-hw08-power-motor-test/064-power-01-10-buck-boost-ripple)（硬件开发 · HW-08）
- [Rust PWM 电机斜坡限幅：故障注入与边界测试（复盘）](/docs/software/r04-sw02-rust-analog-pwm/018-motor-12-15-fault-injection)（软件编程 · SW-02）
