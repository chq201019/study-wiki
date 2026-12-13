# 第 14 轮 校验线 V 逐条记录

工作分支 `kettu/session-c92b70-verify-6`。四页共 149 条断言：正确 119 / 已改正 23 / 无法核实并降级 7。

依据只取芯片数据手册/参考手册/Errata、厂商 App Note、语言与框架官方文档、标准原文；每条给出「型号 + 文档 + 章节/表号」，URL 见每页的 `## 参考资料` 与下面的来源清单。

## V-02-power 电源与电源树

- 文件：`docs/course/l1-hardware/02-power.mdx`
- 断言 38 条：正确 34 / 已改正 2 / 无法核实并降级 2

| # | 页内断言（简） | 依据（型号 + 文档 + 章节/表号） | 结论 |
| --- | --- | --- | --- |
| 1 | Wi-Fi TX 802.11b 1 Mbps @21 dBm 峰值 340 mA | ESP32-S3 DS v2.2 Table 5-7 | 正确 |
| 2 | Wi-Fi TX 802.11n HT40 @18 dBm 峰值 286 mA | ESP32-S3 DS v2.2 Table 5-7 | 正确 |
| 3 | Wi-Fi 接收峰值 88 mA | Table 5-7（HT20 为 88 mA；HT40 为 91 mA，页面取 HT20） | 正确 |
| 4 | BLE TX @21 dBm 峰值 335 mA | Table 5-8 | 正确 |
| 5 | 深睡（RTC 内存）典型 7 µA | Table 5-10 | 正确 |
| 6 | 深睡（RTC 内存 + RTC 外设）典型 8 µA | Table 5-10 | 正确 |
| 7 | 浅睡典型 240 µA | Table 5-10 | 正确 |
| 8 | 8 MB 八线 3.3 V PSRAM 浅睡额外约 140 µA | Table 5-10 注 1 | 正确 |
| 9 | 单电源 3.3 V、输出电流不小于 500 mA | Table 5-2 注 4 + Schematic Checklist · Power Supply | 正确 |
| 10 | TPS5430 最小输入 5.5 V、不能用于单节锂电 | TPS543x Features + Description（UVLO 5.5 V） | 正确 |
| 11 | LM1117 输入上限 15 V | LM1117 §7.3 Recommended Operating Conditions | 正确 |
| 12 | LM1117 800 mA 时压差典型 1.2 V、全温区最大 1.3 V | LM1117 §7.5 Dropout voltage | 正确 |
| 13 | LM1117 固定版 Iq 典型 5 mA、最大 10 mA | LM1117 §7.5 Quiescent current | 正确 |
| 14 | LM1117 允许结温上限 125 ℃ | LM1117 §7.3（LM1117 0～125 ℃） | 正确 |
| 15 | SOT-223（DCY）RθJA = 61.6 ℃/W | LM1117 §7.4 Thermal Information | 正确 |
| 16 | TO-252（NDP）RθJA = 45.1 ℃/W | LM1117 §7.4 | 正确 |
| 17 | TO-263（KTT）RθJA = 41.3 ℃/W | LM1117 §7.4 | 正确 |
| 18 | WSON（NGN）RθJA = 39.3 ℃/W | LM1117 §7.4 | 正确 |
| 19 | TO-220（NDE）RθJA = 23.8 ℃/W | LM1117 §7.4 | 正确 |
| 20 | 0.51 W → Tj = 25 + 0.51×61.6 = 56.4 ℃ | 复算；若计入 Iq 则 0.535 W、58.0 ℃（已补一句说明） | 正确 |
| 21 | 600 mA 时接近 90 ℃ | 复算 (1.7×0.6+0.025)×61.6+25 = 89.4 ℃ | 正确 |
| 22 | 5 mA 比深睡 7 µA 大约 700 倍 | 5000/7 = 714 | 正确 |
| 23 | 只算深睡几十年、加 5 mA 静态电流只剩「一年多」 | 2000 mAh ÷ 5 mA = 400 h = 16.7 天 | 已改正 |
| 24 | 2000 mAh / 80 mA ≈ 25 小时 | 复算 25 h | 正确 |
| 25 | 2000 mAh / 0.5 mA ≈ 166 天 | 复算 166.7 天 | 正确 |
| 26 | 2000 mAh / 0.02 mA ≈ 11 年 | 复算 100000 h ≈ 11.4 年 | 正确 |
| 27 | LM1117 待机约 16.7 天（2000/5/24） | 复算 16.7 天 | 正确 |
| 28 | ΔV = IΔt/C：340 mA、5 µs、10 µF → 0.17 V；100 µF → 17 mV | 复算 0.34×5/10 = 0.17 | 正确 |
| 29 | USB 单位负载 100 mA、未配置 1 个、配置后 5 个 = 500 mA | USB 2.0 §7.2.1 | 正确 |
| 30 | VBUS 电压范围 4.75～5.25 V | USB 2.0 §7.2.1（源端 5 V±5%）；到设备端还要扣线缆压降 | 已改正 |
| 31 | ESP32-S3 推荐工作电压 3.0～3.6 V | Table 5-2 | 正确 |
| 32 | 10 µF / 1 µF / 0.1 µF 的去耦分工 | Schematic Checklist · Power Supply / Digital Power Supply | 正确 |
| 33 | 静止空气下 70%～95% 的热从 PCB 走 | TI SPRA953C | 正确 |
| 34 | esp_reset_reason() 与 ESP_RST_BROWNOUT 的用法 | ESP-IDF misc_system_api | 正确 |
| 35 | adc_oneshot_new_unit / config_channel / read 的用法 | ESP-IDF ADC Oneshot Driver | 正确 |
| 36 | 18650 自放电/保护板漏电把 11 年压到「几个月到一两年」 | 无单一权威来源可指 | 无法核实 |
| 37 | 环路响应按 5 µs 估 | 估算值，无手册依据（原文已标注「估」） | 无法核实 |
| 38 | 走线每 1 cm 十 nH 量级 | 工程经验（约 1 nH/mm），原文已限定「量级」 | 正确 |

**本页改动**

- 「加上 5 mA 静态电流只剩一年多」改为「只剩半个月（2000 mAh ÷ 5 mA = 400 h ≈ 16.7 天）」，与本节表格里的 16.7 天一致
- USB 的 4.75～5.25 V 补限定为「源端 5 V±5%，设备端还要扣线缆与负载压降」，避免被当成设备端保证值
- 0.51 W 算例补一句：计入 Iq 时为 0.535 W、58.0 ℃，与脚本输出一致（原文只按忽略 Iq 的公式算）
- 自放电把 11 年压到「几个月到一两年」改为「取决于具体电芯与保护板的规格书」，撤回无出处的区间

**本页来源（逐条可访问）**

- <https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf> —— ESP32-S3 Series Datasheet v2.2：Table 5-2（3.0～3.6 V、注 4 单电源 ≥500 mA）、Table 5-7/5-8/5-10（发射、接收、睡眠、PSRAM 140 µA）
- <https://www.ti.com/lit/ds/symlink/lm1117.pdf> —— LM1117 SNOS412Q（2023-01）：§7.3（VIN ≤15 V、TJ 125 ℃）、§7.4 Thermal Information（61.6/23.8/45.1/39.3/41.3 ℃/W）、§7.5（压差 1.2/1.3 V、Iq 5/10 mA）
- <https://www.ti.com/lit/ds/symlink/tps5430.pdf> —— TPS543x：Features 5.5～36 V、3 A、500 kHz、95%；Description 的 UVLO 5.5 V
- <https://www.ti.com/lit/an/spra953c/spra953c.pdf> —— SPRA953C：静止空气 JEDEC 测量中约 70%～95% 热量从测试板导出，RθJA 不能直接当板级值
- <https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html> —— ESP32-S3 Schematic Checklist：Power Supply（3.3 V、≥500 mA、入口 ≥10 µF）、Digital Power Supply（0.1 µF/1 µF）
- <https://www.usb.org/document-library/usb-20-specification> —— USB 2.0 §7.2.1：单位负载 100 mA、未配置 1 个、配置后 5 个（500 mA）、源端 VBUS 5 V±5%
- <https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/misc_system_api.html> —— ESP-IDF misc_system_api：esp_reset_reason()/esp_reset_reason_t、ESP_RST_BROWNOUT
- <https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/adc/adc_oneshot.html> —— ESP-IDF ADC Oneshot Driver：adc_oneshot_new_unit/config_channel/read

## V-bms-protection 保护与 MOS：过充、过放、过流与短路

- 文件：`docs/hardware/bms/01-protection.mdx`
- 断言 39 条：正确 33 / 已改正 6 / 无法核实并降级 0

| # | 页内断言（简） | 依据（型号 + 文档 + 章节/表号） | 结论 |
| --- | --- | --- | --- |
| 1 | 单节保护板串在电芯负极与 PACK- 之间，驱动两颗低边 NMOS | BQ2970 §9.1 | 正确 |
| 2 | BQ2970 OVP 3.85～4.60 V、50 mV 步进 | Table 8-1 | 正确 |
| 3 | BQ2970 UVP 2.00～2.80 V、50 mV 步进 | Table 8-1 | 正确 |
| 4 | BQ2970 OCC −45～−155 mV、5 mV 步进 | Table 8-1 | 正确 |
| 5 | BQ2970 OCD 90～200 mV、5 mV 步进 | Table 8-1 | 正确 |
| 6 | BQ2970 SCD 300/400/500/600 mV | Table 8-1 | 正确 |
| 7 | BQ2970 OVP 延时 0.25/1/1.25/4.5 s | Table 8-1 | 正确 |
| 8 | BQ2970 UVP 延时 20/96/125/144 ms | Table 8-1 | 正确 |
| 9 | BQ2970 OCC 延时 4/6/8/16 ms | Table 8-1 | 正确 |
| 10 | BQ2970 OCD 延时 8/16/20/48 ms | Table 8-1 | 正确 |
| 11 | BQ2970 SCD 延时 250 µs 固定 | Table 8-1 | 正确 |
| 12 | DW01A-G 过充 4.300±0.050 V、释放 4.100±0.050 V | DW01x Rev 1.7 §5 | 正确 |
| 13 | DW01A-G 过放 2.40±0.10 V、释放 3.00±0.10 V | DW01x §5 | 正确 |
| 14 | DW01A-G 过流 150±30 mV | DW01x §5 | 正确 |
| 15 | DW01A-G 短路 1.35 V（1.00～1.70 V） | DW01x §10 | 正确 |
| 16 | 表末「典型延时」列对 BQ2970 与 DW01A 都适用 | 该列数值只属于 BQ2970；DW01A 的延时是 TOC 80 ms/TOD 40 ms/TOI1 10 ms/TOI2 5 µs | 已改正 |
| 17 | 过充延时秒级、短路微秒级，两者差四个数量级 | 仅对 BQ2970（4.5 s / 250 µs）成立；DW01A 为 200 ms / 5 µs | 已改正 |
| 18 | I_trip = V_th/(Rds(on)CHG+Rds(on)DSG)；7 A/100 mV → 14.3 mΩ → 每颗 7.5 mΩ → 4.5 A×14.3 mΩ = 65 mV 选 70 mV | BQ2970 §9.2.2 | 正确 |
| 19 | 8205A 单颗 Rds(on) 最大 27 mΩ@4.5 V、36 mΩ@2.5 V | UMW 8205A §5 | 正确 |
| 20 | 100 mV 下 1.85/1.39 A；150 mV 下 2.78/2.08 A | 复算 0.1/0.054、0.1/0.072、0.15/0.054、0.15/0.072 | 正确 |
| 21 | Vgs 随电量下降 → Rds(on) 变大 → 保护电流变小 | UMW 的 Rds(on)-Vgs 数据 + I_trip 公式 | 正确 |
| 22 | DSG 关断仍可经体二极管充电、CHG 关断仍可经体二极管放电 | 共漏双 NMOS 拓扑 | 正确 |
| 23 | BQ2970 §8.4.2：过充未释放前 OCD/SCD 不工作 | §8.4.2 Caution 1 | 正确 |
| 24 | DW01A 外围 R1 470 Ω、C1 0.1 µF、R2 1k～2k | DW01x §8 典型应用电路 | 正确 |
| 25 | 8205A Vdss 20 V、Vgs ±12 V、5 A/20 A、0.83 W、150 ℃/W、Vgs(th) 0.5～1.2 V、Ciss 630 pF | UMW 8205A §4/§5 | 正确 |
| 26 | 2 A 时两颗 MOS 总损耗 0.216 W、温升 32 K、结温约 57 ℃ | 复算 4×0.054 = 0.216 W、×150 = 32.4 K | 正确 |
| 27 | BQ76952 3～16 串、堆叠电压 5～80 V | SLUSE13B §16.1（§7.3 的 BAT 工作范围是 4.7～80 V，已补注） | 正确 |
| 28 | BQ76952 OVP 1.012～5.566 V/50.6 mV 步进、25 ℃ ±10 mV（3.036～5.06 V） | §7.26 | 正确 |
| 29 | BQ76952 UVP 1.012～4.048 V/50.6 mV 步进、25 ℃ ±10 mV（1.518～3.542 V） | §7.26 | 正确 |
| 30 | BQ76952 OCC 4～124 mV、OCD 4～200 mV（不区分方向） | §7.26：OCD 是 −4～−200 mV，2 mV 步进，阈值基于 VSRP−VSRN | 已改正 |
| 31 | BQ76952 SCD 10～200 mV、延时 15～450 µs | §7.26：SCD 为 −10～−500 mV（16 档），延时 15～450 µs、15 µs 步进 | 已改正 |
| 32 | BQ76952 高边 NFET 栅极高于 BAT 约 11 V | §7.25 V(FETON_HI) 10/11/13 V | 正确 |
| 33 | BQ76952 内部均衡电阻 15/28/46 Ω | §7.20 | 正确 |
| 34 | BQ76952 400 kHz I2C、SPI、HDQ | §1 | 正确 |
| 35 | BQ25895 3.840～4.608 V、16 mV 步进、±0.5%、5056 mA、64～1024 mA、100/200 mV 复充、12 h 定时器 | SLUSC88C §7.5 + Table 8-4 | 正确 |
| 36 | BQ76952 最多 9 路外部热敏电阻 | §1 | 正确 |
| 37 | DW01A 的「延时与 CS 检测见第 9 节电气特性」 | 电气特性是第 10 节（第 9 节是 Absolute Maximum Ratings） | 已改正 |
| 38 | BQ25895 的「充电电压范围与精度见 §6.5」 | 电气特性是 §7.5（§6 是 Pin Configuration） | 已改正 |
| 39 | 2 A、54 mΩ 时 P- 与 B- 差约 108 mV | 复算 2×0.054 = 0.108 V | 正确 |

**本页改动**

- 延时列名改为「BQ2970 延时（表 8-1）」，并补 DW01A 的固定延时（TOC 80 ms/最大 200 ms、TOD 40 ms/100 ms、TOI1 10 ms/20 ms、TOI2 5 µs/50 µs，Rev 1.7 第 10 节）
- 「差四个数量级」限定为 BQ2970，DW01A 改「三到四个数量级」，并注明 TD 脚只在测试时缩短延时
- BQ76952 OCD 改为 −4～−200 mV（2 mV 步进，VSRP−VSRN）
- BQ76952 SCD 改为 −10～−500 mV（16 档）、延时 15～450 µs（15 µs 步进）
- BQ76952 节数行补「BAT 引脚工作范围 4.7～80 V（§7.3）」，与 §16.1 的 5～80 V 并列
- DW01A 参考资料章节号由第 9 节改为第 10 节
- BQ25895 参考资料章节号由 §6.5 改为 §7.5

**本页来源（逐条可访问）**

- <https://www.ti.com/lit/ds/symlink/bq2970.pdf> —— BQ2970 SLUSBU9I（2024-08）：Table 8-1 阈值与延时、§8.4.2 过充屏蔽、§8.4.6 0V 充电、§9.1 低边双 NMOS、§9.2.2 FET 选型算例
- <https://www.ti.com/lit/ds/symlink/bq76952.pdf> —— BQ76952 SLUSE13B（2021-11）：§1、§7.3（BAT 4.7～80 V）、§7.20、§7.25、§7.26、§15.1、§16.1（3～16 串、5～80 V）
- <https://www.ti.com/lit/ds/symlink/bq25895.pdf> —— BQ25895 SLUSC88C（2022-10）：§7.5 电气特性、§8.2.7.3 终止、Table 8-4 默认参数（12 h 安全定时器）
- <http://www.ic-fortune.com/upload/Download/DW01x-DS-17_EN_53550.pdf> —— Fortune DW01x Rev 1.7：§5 产品列表（4.300/4.100/2.40/3.00/150 mV）、§8 典型应用（R1/C1/R2）、§10 电气特性（TOC 80 ms、TOD 40 ms、TOI1 10 ms、TOI2 5 µs、SCD 1.35 V）
- <https://www.umw-ic.com/static/pdf/5d0439f5fadb37df345eaeff8cdab35a.pdf> —— UMW 8205A（2024-11）：Vdss 20 V、Vgs ±12 V、Id 5 A/20 A、Pd 0.83 W、RθJA 150 ℃/W、Rds(on) 27/36 mΩ、Vgs(th) 0.5～1.2 V、Ciss 630 pF
- <https://webstore.iec.ch/en/publication/32662> —— IEC 62133-2:2017+AMD1:2021：便携式锂电芯与电池的安全要求（整包认证依据）

## V-bms-gauge 电量计与均衡：SOC 估算与串联一致性

- 文件：`docs/hardware/bms/02-fuel-gauge-balancing.mdx`
- 断言 37 条：正确 27 / 已改正 8 / 无法核实并降级 2

| # | 页内断言（简） | 依据（型号 + 文档 + 章节/表号） | 结论 |
| --- | --- | --- | --- |
| 1 | SOC(t) = SOC(0) + (1/Qmax)∫I dτ，I 放电为正 | 库仑积分定义（本页约定；寄存器方向相反已在文中注明） | 正确 |
| 2 | 100 µA 偏移 × 30 天 = 72 mAh、约 2.4% SOC（3 Ah） | 复算 0.1 mA×720 h = 72 mAh；72/3000 = 2.4% | 正确 |
| 3 | 1% 增益误差放完 3 Ah → 30 mAh ≈ 1% | 复算 3 Ah×1% = 30 mAh | 正确 |
| 4 | ±200 mV 量程、10 mΩ 检流电阻 → ±20 A | 复算 0.2/0.01 = 20 A | 正确 |
| 5 | 只有静置后（极化消失）端电压才等于 OCV | SLUA450 §2.2 | 正确 |
| 6 | 静置 30 分钟后检查 dV/dt < 4 V/s 再取 OCV | SLUA450 §2.2 写 4 V/s；BQ34Z100-G1 §7.3.6.8 写 4 µV/s | 已改正 |
| 7 | DOD1/DOD2 落在 3737～3800 mV 之间不做 Qmax 更新 | SLUA450 §2.3 | 正确 |
| 8 | BQ76952 库仑计失调 <1 µV，1 mΩ 检流电阻 → 1 mA 等效偏移 | SLUSE13B §1（input offset < 1 µV typical） | 正确 |
| 9 | FCC 随当前负载与温度变化，不是固定值 | SLUA450 §2.6（FCC 随放电倍率变化）；BQ34Z100-G1 §7.3.1.6（由 IT 周期更新） | 已改正 |
| 10 | Qmax 学习温度窗口 10～40 ℃ | SLUA450 §2.3 | 正确 |
| 11 | NTC 默认 Semitec 103AT 或 Mitsubishi BN35-3H103FB-50 | BQ34Z100-G1 §7.3.9 | 正确 |
| 12 | 内部温度传感器见 §7.3.5 | 温度测量是 §7.3.9（§7.3.5 是 Fuel Gauging） | 已改正 |
| 13 | RSOC_HOLD 见 §7.3.5 | Pack Configuration C 是 §7.3.7.3 | 已改正 |
| 14 | SOC1/SOCF 两个容量阈值标志 | §7.3.5 | 正确 |
| 15 | DOD 由静置 OCV 查 DOD(OCV,T) 表 | SLUA450 §2.2 | 正确 |
| 16 | Qmax = PassedCharge/(DOD2−DOD1) | SLUA450 §2.3 | 正确 |
| 17 | Update Status 0x02/0x04/0x05/0x06 的含义 | BQ34Z100-G1 Table 7-16 | 正确 |
| 18 | 两次 OCV 之间积分电荷 >37%，首次学习 >90% | SLUA450 §2.3 | 正确 |
| 19 | 进入 RELAX 约 6 分钟后开始取 OCV | BQ34Z100-G1 §7.3.6.8 | 正确 |
| 20 | 均衡电流 4.2/(2×20+28) ≈ 61 mA | SLUAA81A 公式 + BQ76952 §7.20 的 28 Ω | 正确 |
| 21 | 61 mA 在片内 28 Ω 上约 0.10 W；功耗主要落在片内 | 复算 0.0618²×28 = 0.107 W；外部 2×20 Ω 上还有 0.152 W | 已改正 |
| 22 | 61 mA×1 h = 61 mAh（3 Ah 的 2%）；搬 100 mAh 需 1.6 h | 复算 100/61 = 1.64 h | 正确 |
| 23 | 自主均衡只均衡不相邻的电芯，且可配最大同时节数 | §15.1 | 正确 |
| 24 | SDAA096 把主动均衡分四类：飞跨电容/电感/变压器/DC-DC+开关矩阵 | SDAA096 §2 | 正确 |
| 25 | SOH = 预测 FCC(25 ℃、SOH 电流倍率)/DesignCapacity，返回 0～100% | §7.3.2.10 | 正确 |
| 26 | 检流电阻建议 5～20 mΩ | §7.3.5 Fuel Gauging | 正确 |
| 27 | 5/10/20 mΩ 在 5 A 下压降 25/50/100 mV、功耗 0.125/0.25/0.5 W | 复算 I²R | 正确 |
| 28 | BQ25895 默认 4.208 V/2.048 A/256 mA/100 mV/12 h | Table 8-4 | 正确 |
| 29 | I2C 7 位地址 0x55（1010101），8 位写 0xAA | §7.3.15.5 | 正确 |
| 30 | 命令码 SOC 0x02、Voltage 0x08、AverageCurrent 0x0A、RM 0x04、SOH 0x2E | Table 7-1 | 正确 |
| 31 | 「每个标准命令都是两个字节」 | SOC(0x02) 与 MaxError(0x03) 是单字节命令 | 已改正 |
| 32 | C 代码用 2 字节读 SOC | 0x02 为单字节，按 2 字节读会把 0x03 的 MaxError 当高字节 | 已改正 |
| 33 | Current/AverageCurrent 放电为正、充电为负 | §7.3.10.2 用 AverageCurrent() ≤ −Dsg Current Threshold 判放电，即放电为负 | 已改正 |
| 34 | 电压 1 mV/LSB、电流 1 mA/LSB、RM 1 mAh/LSB、SOH 1% | Table 7-1 | 正确 |
| 35 | python 漂移：理想 11.9%、仅增益 11.0%、仅偏移 9.5%、叠加 8.6%、第 15 天校正 10.8% | 按合成负载复算 | 正确 |
| 36 | 均衡 8 小时后压差缩到 10 mV 以内 | 工程判据，无手册给定值 | 无法核实 |
| 37 | 0 ℃ 静置 2 小时后不出现「电量暴涨」 | 工程判据 | 无法核实 |

**本页改动**

- dV/dt 判据由 4 V/s 改为 4 µV/s（BQ34Z100-G1 §7.3.6.8），并注明 SLUA450 §2.2 原文写 4 V/s、两文档差 10⁶，三处同步
- RSOC_HOLD 的章节号 §7.3.5 → §7.3.7.3（Pack Configuration C）
- 内部温度传感器的章节号 §7.3.5 → §7.3.9
- FCC 的引用补 SLUA450 §2.6（FCC 随放电倍率变化），不再只指 §7.3.1.6
- 均衡功耗拆成片内 0.10 W 与外部两颗 20 Ω 的 0.15 W，删掉「主要落在片内」
- C 代码把 SOC 改为单字节读（新增 gauge_read_u8），并在注释里说明 0x02/0x03 是单字节命令
- 电流方向改为「充电为正、放电为负」，并以 §7.3.10.2 的判据为证
- SOC 积分式的符号约定加注「本页约定，寄存器方向相反」，避免与代码冲突

**本页来源（逐条可访问）**

- <https://www.ti.com/lit/ds/symlink/bq34z100-g1.pdf> —— BQ34Z100-G1 SLUSBZ5D（2021-04）：Table 7-1 命令、§7.3.1.6 FCC、§7.3.2.10 SOH、§7.3.5 5～20 mΩ、§7.3.6.8 RELAX/4 µV/s、§7.3.6.10/Table 7-16 Update Status、§7.3.7.3 Pack Configuration C、§7.3.9 温度、§7.3.10.2 电流方向、§7.3.15.5 I2C 地址 0x55
- <https://www.ti.com/lit/an/slua450/slua450.pdf> —— SLUA450A（2022-11）：§2.2 DOD/OCV（30 min、dV/dt<4 V/s 原文）、§2.3 Qmax（37%/90%、10～40 ℃、3737～3800 mV）、§2.6 FCC 随放电倍率变化
- <https://www.ti.com/lit/an/sluaa81a/sluaa81a.pdf> —— SLUAA81A（2022-02）：I_Balance = VCell/(2×Rn+RCB)、Rn 20 Ω、4.2/(2×20+25)≈65 mA、0.1 W 量级
- <https://www.ti.com/lit/ds/symlink/bq76952.pdf> —— BQ76952 SLUSE13B：§1（<1 µV 失调、±200 mV）、§7.20（28 Ω）、§15.1（自主均衡只做不相邻节）
- <https://www.ti.com/lit/pdf/sdaa096> —— SDAA096（2025-10）§2：飞跨电容/电感储能/变压器/DC-DC+开关矩阵四类
- <https://www.ti.com/lit/ds/symlink/bq25895.pdf> —— BQ25895 SLUSC88C Table 8-4：4.208 V/2.048 A/256 mA/12 h 默认值

## V-arduino-uno Arduino UNO R3（板卡页）

- 文件：`docs/hardware/boards/mcu/arduino-uno.mdx`
- 断言 35 条：正确 25 / 已改正 7 / 无法核实并降级 3

| # | 页内断言（简） | 依据（型号 + 文档 + 章节/表号） | 结论 |
| --- | --- | --- | --- |
| 1 | 官方 UNO R3 用 USB Type-B 方口 | Arduino 官方产品页与排针图 | 正确 |
| 2 | USB 转串口是 ATmega16U2（QFP-32） | 原理图 ATMEGA16U2-MU（TQFP-32） | 正确 |
| 3 | 克隆板常见 CH340G（SOP-16）/CH340C/CP2102 | 市场事实，原文限定「克隆板」 | 正确 |
| 4 | ATmega328P 是 DIP-28、可拔 | 官方产品页 Replaceable chip | 正确 |
| 5 | 两颗 16 MHz 晶振（主控 + 16U2） | 原理图 X1/X2 | 正确 |
| 6 | NCP1117ST50T3G、LP2985-33DBVR、PTC MF-MSMF050-2、自动电源选择、D13 经运放 | 原理图 Rev3e | 正确 |
| 7 | PTC「约 500 mA 触发」 | 原理图 F1 标 500 mA；MF-MSMF050-2 的 500 mA 是保持电流，动作电流更高 | 已改正 |
| 8 | 32 针排针上排 10 针为 AREF/GND/D13…D6，下排 8 针为 D0…D5/GND/GND | 官方排针图：上排 SCL/SDA/AREF/GND/D13…D8，下排 D7…D0 | 已改正 |
| 9 | GND 共 5 个（电源 2、数字上排 1、数字下排 2） | 排针图：电源 2 + 数字上排 1 = 3 个 | 已改正 |
| 10 | AREF 是 DIP-28 的脚 20 | pins_arduino.h 注释：脚 21 = AREF，脚 20 = AVCC | 已改正 |
| 11 | D0=PD0 脚 2 … D13=PB5 脚 19 | pins_arduino.h 的端口表与 DIP-28 注释 | 正确 |
| 12 | A0=PC0 脚 23 … A5=PC5 脚 28 | pins_arduino.h | 正确 |
| 13 | A0 = 数字脚 14、A5 = 19 | pins_arduino.h PIN_A0=14 / PIN_A5=19 | 正确 |
| 14 | ATmega328P 签名 0x1e950f | ATmega328P DS（Memory Programming） | 正确 |
| 15 | 5V 在 4.8～5.1 V、3V3 在 3.2～3.4 V 作为验货判据 | 页面自定经验判据，非手册保证值 | 无法核实 |
| 16 | 3V3 引脚最大 50 mA | 官方排针图「MAXIMUM current per +3.3V pin is 50mA」 | 正确 |
| 17 | 每脚 20 mA、绝对最大 40 mA | 官方排针图 + ATmega328P DS Absolute Maximum | 正确 |
| 18 | NCP1117 器件标称 800 mA | onsemi 数据手册：1.0 A 标称，电气特性按 800 mA 规定 | 已改正 |
| 19 | LP2985 本身可达约 150 mA | TI LP2985 数据手册 | 正确 |
| 20 | DC 座输入 6～20 V、推荐 7～12 V | 官方排针图（VIN 6-20 V）与产品页 | 正确 |
| 21 | 板子尺寸 68.6 × 53.4 mm | Arduino 官方产品页 | 正确 |
| 22 | Flash 32 KB、可用 32256 字节 | boards.txt upload.maximum_size=32256 | 正确 |
| 23 | optiboot 占 512 字节 | Arduino 官方 bootloader 说明 | 正确 |
| 24 | UNO 上传波特率 115200 | boards.txt uno.upload.speed | 正确 |
| 25 | Nano 的 bootloader 波特率是 57600 | boards.txt：仅 nano.menu.cpu.atmega328old 为 57600，新 bootloader 为 115200 | 已改正 |
| 26 | fuse 值 0xFF/0xDE/0xFD、lock 0x0F | boards.txt uno 条目 | 正确 |
| 27 | ICSP 1=MISO、3=SCK、4=MOSI、5=RESET、6=GND | AVR ISP 标准 2×3 排针 | 正确 |
| 28 | Arduino as ISP 默认 19200 | ArduinoISP 示例与 avrdude | 正确 |
| 29 | 16U2 可重刷固件、CH340 不能 | 原理图与 WCH 数据手册 | 正确 |
| 30 | D0/D1 与 16U2 之间串 1 kΩ | 原理图 Rev3e | 正确 |
| 31 | DTR 经 100 nF 电容做自动复位 | 原理图 Rev3e | 正确 |
| 32 | D13 的 LED 经运放缓冲 | 原理图 U5B（LM358） | 正确 |
| 33 | SG90 堵转接近 1 A、MG996R 2.5 A 以上 | 站内舵机页，无厂商数据手册可指 | 无法核实 |
| 34 | 配件价格量级 | 站内口径，原文已注明非官方报价 | 无法核实 |
| 35 | 外部资料来源只有文字、没有 URL，也没有 `## 参考资料` | V 验收要求每条来源可打开 | 已改正 |

**本页改动**

- 数字排针表按官方排针图重写：上排 SCL/SDA/AREF/GND/D13…D8，下排 D7…D0；GND 由 5 个改为 3 个（电源 2 + 数字上排 1）
- AREF 的 DIP-28 脚号由 20 改为 21，并注明脚 20 是 AVCC
- NCP1117 的标称电流由 800 mA 改为 1.0 A（电气特性按 800 mA 规定），两处同步
- PTC 的「500 mA 触发」改为「保持电流 500 mA（MF-MSMF050-2），动作电流更高」，两处同步
- Nano 的 57600 限定为 old bootloader（新 bootloader 是 115200），两处同步
- 「外部资料来源」改为 `## 参考资料`，补 10 条可访问 URL（官方页/排针图/原理图/pins_arduino.h/boards.txt/ATmega328P/NCP1117/LP2985/CH341SER/avrdude）
- description 由 170 字压到 100 字，消除 gate 的「偏长」告警

**本页来源（逐条可访问）**

- <https://docs.arduino.cc/hardware/uno-rev3/> —— Arduino UNO R3 官方产品页（A000066）：DIP-28 可换、14 数字 IO/6 模拟输入、尺寸与输入电压
- <https://content.arduino.cc/assets/Pinout-UNOrev3_latest.pdf> —— Arduino 官方 UNO R3 排针图（2021-10）：32 针分组、SCL/SDA/AREF/GND 位置、每脚 20 mA、3V3 50 mA、VIN 6～20 V
- <https://content.arduino.cc/assets/UNO-TH_Rev3e_sch.pdf> —— Arduino UNO R3 原理图 Rev3e：NCP1117ST50T3G、LP2985-33DBVR、MF-MSMF050-2、ATmega16U2-MU、双 16 MHz 晶振、DTR 100 nF、D13 运放缓冲
- <https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/variants/standard/pins_arduino.h> —— Arduino AVR core：D0～D13/A0～A5 的端口映射、A0=14、DIP-28 引脚注释（脚 21 = AREF、脚 20 = AVCC）
- <https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/boards.txt> —— Arduino AVR core boards.txt：uno 的 low/high/extended fuse = 0xFF/0xDE/0xFD、lock 0x0F、upload 115200、maximum_size 32256；nano 的 old bootloader 57600
- <https://ww1.microchip.com/downloads/en/DeviceDoc/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf> —— ATmega328P DS40002061：器件签名 0x1e950f、每脚 40 mA 绝对上限、SPI 下载时序
- <https://www.onsemi.com/download/data-sheet/pdf/ncp1117-d.pdf> —— onsemi NCP1117：1.0 A 标称、800 mA 测试条件、SOT-223
- <https://www.ti.com/lit/ds/symlink/lp2985.pdf> —— TI LP2985：150 mA、SOT-23-5
- <https://www.wch-ic.com/downloads/CH341SER_ZIP.html> —— WCH CH341SER 驱动（CH340/CH341 系列）
- <https://avrdude.readthedocs.io/en/latest/> —— avrdude 手册：-c/-b/-U 的写法与 programmer 定义
