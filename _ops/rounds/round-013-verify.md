# 第 13 轮校验线 V 记录

- 日期：2026-12-13～14
- 分支：`kettu/session-c92b70-verify-5`（worktree `kettu-session-c92b70-ver-4b4b51a5`）
- 范围：`_ops/rounds/round-013.json` 中 lane = V 的 4 页
- 结论：**135 条断言，正确 110、已改正 20、无法核实并降级 5**
- 只改分给本线的 4 页；未动 `sidebars.ts`、未改其他线页面、未删页、未整页重写。

## 0. 总览

| 页面 | 断言 | 正确 | 已改正 | 无法核实/降级 | 改后行数（gate） |
| --- | ---: | ---: | ---: | ---: | ---: |
| `docs/hardware/measurement/02-current-logic.mdx` | 30 | 25 | 3 | 2 | 289 |
| `docs/hardware/thermal/01-junction-temperature.mdx` | 30 | 29 | 1 | 0 | 304 |
| `docs/hardware/thermal/02-cooling-and-measurement.mdx` | 30 | 29 | 0 | 1 | 303 |
| `docs/hardware/boards/esp/esp32-classic.mdx` | 45 | 27 | 16 | 2 | 806 |
| **合计** | **135** | **110** | **20** | **5** | — |

## 1. 证据与核验方式

本步实际下载并解出文本的权威资料（全部来自数据手册/厂商 App Note/官方文档，未使用博客类来源）：

| 文件 | 版本 / 说明 | 用途 |
| --- | --- | --- |
| `ina226.pdf` | TI SBOS547C，2026-08 修订 | 分流/母线 LSB、失调、增益、CMRR、地址与寄存器表 |
| `ina219.pdf` | TI SBOS448G，2015-12 修订 | 0～26 V、12 位、10 µV/4 mV LSB、CMRR |
| `acs712.pdf` | Allegro ACS712 | 5 V、±5/20/30 A、66～185 mV/A、80 kHz、1.2 mΩ、2.4 kVRMS、1.5% |
| `spra953c.pdf` | TI SPRA953D，2024-03 修订 | θ 参数定义、70～95% 从板走、1s0p/2s2p、Table 1-1、ψJT、热电偶规范、θCS 公式 |
| `snva419c.pdf` | TI SNVA419C，2013-04 修订 | 15.29 cm²/W、铜厚、过孔表、断口、θJT 50～200、1 mm 间距 |
| `ds5319.pdf` | ST DS5319 Rev 20，2025-07 | Table 63 八封装 θJA、§6.10.2 447 mW 例、Table 9、Table 51 |
| `s3ds.pdf` | Espressif ESP32-S3 DS v2.2 | Table 1-1、Table 5-1/5-7、§4.2.2.2、无 θJA 表 |
| `ams1117.pdf` | AMS1117 | θJA 90、θJC 15、tab 30、合计 45、Tj 125、Note 2（1.2 W） |
| `esp32ds.pdf` | Espressif ESP32 Series DS v5.3 | Features、Pins、Boot（Table 3-1/3-3/3-4/3-5）、Table 4-2/4-3/4-4、4.8.8 LEDC、第 5 章 |
| `esp32trm.pdf` | Espressif ESP32 TRM v5.9 | IO_MUX/ADC/触摸映射、LED PWM 16 通道/8 定时器、MCPWM 2 外设、PCNT、RMT、v4.8 移除 hall |
| `esp32_errata`（网页） | Espressif SoC Errata GPIO-3.11 | GPIO36/39 上电 80 ns 下拉 |
| `wrover.pdf` | ESP32-WROVER-E/IE DS | WROVER-E 常见 8 MB PSRAM，EOL R2 为 2 MB |
| `devkitc_ug.html` | ESP32-DevKitC V4 User Guide | J2/J3 排针、GPIO6～11 引出、16/17 在 WROVER 上保留、供电方式 |
| ESP-IDF v5.5.1 `soc_caps.h`（esp32/s2/s3/c3/c6） | 官方源码 | LEDC 通道/位宽、SPI/PCNT/RMT、ADC DMA 仅 unit 0、RTCIO 18 |
| ESP-IDF ADC oneshot / DAC / temp_sensor 文档 | stable（v6.1.1）与 v5.5.1 | ADC 衰减、ADC2 与 WiFi 仲裁、温度传感器误差与线程安全 |

URL 实测：`node _ops/pipeline.mjs sources --page` 四页共 **20 个 URL，20/20 返回 200，失败 0**。
门禁：`gate --page ... --strict` 四页 **错误 0、告警 0、exit 0**。
六项固定检查：`check_jsx_safe`（四文件）、`check_mdx_all`（706 文件 0 问题）、`check_frontmatter`（706 文件 0 处）、`check_docid`（id 全一致）、`check_links`（全有效）均 exit 0；`check_sidebar` 留复核步（本 worktree 无 node_modules，未改 sidebars.ts）。

## 2. `docs/hardware/measurement/02-current-logic.mdx`（30 条）

| # | 断言 | 证据（型号 + 文档 + 章节/表号） | 结论 |
| ---: | --- | --- | --- |
| 1 | INA226 分流电压 1 LSB = 2.5 µV | INA226 SBOS547C §5.5 DC Accuracy | 正确 |
| 2 | INA226 分流失调 ±2.5 µV（典型）/±10 µV（最大） | 同上 | 正确 |
| 3 | INA226 增益误差最大 0.1% | 同上 | 正确 |
| 4 | INA226 母线/共模 0～36 V | §5.5 Bus voltage input range；§5.1 abs max 40 V | 正确 |
| 5 | INA226 CMRR 最小 126 dB | §5.5（0 V ≤ VIN+ ≤ 36 V） | 正确 |
| 6 | INA226 16 位；母线 LSB 1.25 mV | §5.5 | 正确 |
| 7 | INA219 母线 0～26 V | INA219 SBOS448G §7.1 abs max 26 V；§5.5 CMRR 条件 | 正确 |
| 8 | INA219 12 位；分流 LSB 10 µV；母线 LSB 4 mV | §5.5 ADC Timing / DC Accuracy | 正确 |
| 9 | INA219 CMRR 最小 100 dB | §5.5 | 正确 |
| 10 | 地址 0x40～0x4F 共 16 个（原文引 Table 7-1） | 地址编码在 **Table 6-2 Address Pins and Target Addresses**；Table 7-1 只是寄存器表 | **已改正**：补 Table 6-2 |
| 11 | 分流电压寄存器 01h、二进制补码、满量程 ±81.92 mV | Table 7-1；§5.5 shunt input range ±81.9175/81.92 mV | 正确 |
| 12 | 0.01 Ω 在 1 A：10 mV / 10 mW / 250 µA / 1 mA | 算术 + §5.5 的 2.5 µV/10 µV | 正确 |
| 13 | 0.1 Ω：100 mV / 100 mW / 25 µA / 100 µA | 同上 | 正确 |
| 14 | 1 Ω：1 V / 1 W / 2.5 µA / 10 µA | 同上 | 正确 |
| 15 | 10 Ω：10 V / 10 W / 0.25 µA / 1 µA | 同上 | 正确 |
| 16 | 0.01 Ω 两端各 1 mΩ 焊点 = 20% 误差 | 算术：2 mΩ / 10 mΩ | 正确 |
| 17 | 8 mA × 0.1 Ω = 0.8 mV | 算术 | 正确 |
| 18 | 2 A × 0.1 Ω = 200 mV ≈ 3.3 V 的 6% | 算术 | 正确 |
| 19 | 0.4 mC = 0.00011 mAh | 0.4 mC / 3.6 C·mAh⁻¹ | 正确 |
| 20 | 每秒一次 → 1.44 C/h → 0.4 mAh/h → 9.6 mAh/天 | 算术 | 正确 |
| 21 | 10 Ω×20 mA=200 mV；10 µF×10 Ω=100 µs（5τ=0.5 ms）；3.3 V/10 Ω=330 mA | 算术 | 正确 |
| 22 | 2000 mAh/2.696 mA=742 h≈31 天；睡眠 300 µA → 676 h≈28 天 | 算术 | 正确 |
| 23 | 每 100 µA 睡眠电流≈1 天续航 | 算术：约 26 h | 正确 |
| 24 | 126 dB≈把共模变化压到百万分之一 | 10^(126/20)≈2.0×10⁶ | 正确 |
| 25 | ACS712：5 V、±5/±20/±30 A、66～185 mV/A、80 kHz、1.2 mΩ、2.4 kVRMS、25 ℃ 1.5% | ACS712 DS Features + Selection Guide | 正确 |
| 26 | 逻辑分析仪 5～10 倍、400 kHz I2C 2～10 MSa/s、10 MHz SPI 50～100 MSa/s | 无标准可依；页面原文已标“工程经验，不是标准” | 无法核实（已限定） |
| 27 | 逻辑分析仪门限约 1.5 V | 机型相关；页面原文已写“以你的型号规格为准” | 无法核实（已限定） |
| 28 | “要测 1 mA 以下只能用 INA226” | INA219 12 位、10 µV 失调在 0.1 Ω 下是 100 µA/LSB，不是“不能用”，而是“测不准” | **已改正**：改“要把 1 mA 以下测准，优先 INA226” |
| 29 | 共模范围引“Recommended Operating Conditions 与 Absolute Maximum Ratings” | 36 V 在 §5.5 Electrical Characteristics；40 V abs max 在 §5.1；不是 Recommended Operating Conditions | **已改正**：改引 §5.5/§5.1 |
| 30 | python 输出 0.1 Ω/25 µA/100 µA/742 h/676 h；C 代码 LSB、补码与地址 | 与表 12～22、§5.5、Table 7-1/6-2 一致 | 正确 |

### 本页改动（3 条）

1. 第 107 行：共模范围引用由“Recommended Operating Conditions 与 Absolute Maximum Ratings”改为“INA226 §5.5 Electrical Characteristics、§5.1 Absolute Maximum Ratings；INA219 Electrical Characteristics 与 Absolute Maximum Ratings”。
2. 第 124 行：“要测 1 mA 以下只能用 INA226”改为“要把 1 mA 以下测准，优先 INA226”，并补“10 µV 失调与信号同量级”。
3. 第 332 行：地址编码补引 Table 6-2；参考资料两条补 SBOS547C / SBOS448G 版本号与表号。

## 3. `docs/hardware/thermal/01-junction-temperature.mdx`（30 条）

| # | 断言 | 证据（型号 + 文档 + 章节/表号） | 结论 |
| ---: | --- | --- | --- |
| 1 | Tj = Ta + P×θJA | TI SPRA953D 式(1)；ST DS5319 §6.10.1 | 正确 |
| 2 | §7：Tj=硅片最热、Tc=顶面中心、Ta 三种取法（NEBS/AEC/JEDEC） | SPRA953D §7 Miscellaneous Definitions | 正确 |
| 3 | 塑料顶面 θJT 50～200 °C/W | SNVA419C §3.5.1 | 正确 |
| 4 | ψJT 0.5～2 °C/W | SPRA953D §3（For plastic packages, ψJT is typically 0.5–2 °C/W） | 正确 |
| 5 | 1 W、Tc 70 ℃ → Tj ≥ 120 ℃ | 70 + 1×50 | 正确 |
| 6 | θJA 是封装+测试板+环境；静止空气 70%～95% 从测试板走 | SPRA953D §1.1 Usage | 正确 |
| 7 | 1s0p/2s2p 仅测试板不同，θJA 可差 50% | SPRA953D §1.2 Test Card Impact | 正确 |
| 8 | Table 1-1：PCB 100%、芯片/焊盘 50%、封装 35%、海拔 18%、环温 7%、功耗 3% | SPRA953D Table 1-1 | 正确 |
| 9 | θJA/θJC/θJB/ψJT/ψJB 与 JESD51-2/-1/-8/-2/-6 的对应 | SPRA953D §1～§5（§3 明引 JESD51-2；§5.1 明引 JESD51-6；§3 引 JESD51-1 定义 θJC） | 正确 |
| 10 | ψJT 分母是总功耗；θJT 分母是顶面热流 | SPRA953D §3 | 正确 |
| 11 | 加散热器后改用 θJC+θCS+θSA，不再用 ψJT | SPRA953D §3.2 | 正确 |
| 12 | DS5319 Rev 20 表 63：18/32/44/45/46/55/59/65 °C/W 八封装 | DS5319 §6.10.1 Table 63（JESD51-2 静止空气） | 正确 |
| 13 | 同一 die 的 θJA 从 18 到 65，差三倍多 | 65/18≈3.6 | 正确 |
| 14 | ESP32-S3 数据手册没有 θJA/θJC 表 | S3 DS v2.2 第 5 章 5.1～5.8 无热阻表 | 正确 |
| 15 | S3 型号环境上限 105/85/65；原文漏了 RH2 | S3 DS Table 1-1：裸片/RH2 105、FN8/FH4R2 85、R8/R8V/R16V 65 | **已改正**：补 RH2 行并补全备注 |
| 16 | S3 温度传感器 −40～125 ℃ | S3 DS §4.2.2.2 | 正确 |
| 17 | PINT=IDD×VDD；PIO=Σ(VOL×IOL)+Σ((VDD−VOH)×IOH)；PD=447 mW | DS5319 §6.10.1/§6.10.2 | 正确 |
| 18 | F103 例：Ta 82 ℃、IDD 50 mA、VDD 3.5 V、20×8 mA/0.4 V + 8×20 mA/1.3 V | DS5319 §6.10.2 Example 1 | 正确 |
| 19 | LQFP100 82 ℃ → 102.6 ℃，落在 6 后缀 | DS5319 §6.10.2（82+46×0.447=102.6） | 正确 |
| 20 | LQFP48、Ta 105 ℃ → 129.6 ℃，超 7 后缀 125 ℃ | 105+55×0.447 | 正确 |
| 21 | Table 9：6 后缀 85/105 ℃、Tj 105；7 后缀 105/125 ℃、Tj 125 | DS5319 Table 9 | 正确 |
| 22 | AMS1117：θJA 90、θJC 15、tab 到环境最低 30、合计 45、Tj 125 | AMS1117 DS Thermal Resistance / Thermal Considerations | 正确 |
| 23 | AMS1117 0.5 A：0.85 W、116.5 ℃、余量 8.5 ℃；60 ℃ 环境 136.5 ℃ | 算术：0.85×90+40；0.85×90+60 | 正确 |
| 24 | TO-252 θJA 80 °C/W | AMS1117 DS | 正确 |
| 25 | buck 损耗 0.18 W（η=0.90）/0.29 W（η=0.85） | 1.65×(1/η−1) | 正确 |
| 26 | S3 TX 340 mA、100% 占空比、1.12 W；21 dBm≈0.13 W；1% 占空比 P_avg 11.2 mW | S3 DS Table 5-7 + §5.6.1（TX 100% duty）；21 dBm=126 mW | 正确 |
| 27 | 所需 θJA 89.1/75.8/53.5/35.7/17.8 | (125−Ta)/1.122 | 正确 |
| 28 | S3 绝对最大表没有 Tj，只有输入 0.3～3.6 V、IO 1500 mA、存储 −40～150 ℃ | S3 DS Table 5-1 | 正确 |
| 29 | F103 内部温度传感器 V25 1.43 V、4.3 mV/℃、±1～2 ℃、17.1 µs | DS5319 Table 51（V25 1.34/1.43/1.52；Avg_Slope 4.0/4.3/4.6；TL ±1/±2） | 正确 |
| 30 | 239.5 周期 @14 MHz = 17.1 µs；Henkel“10 ℃ 寿命减半” | DS5319 Table 51（TS_temp 17.1 µs）；Henkel 导热材料页 | 正确 |

### 本页改动（1 条）

1. 第 279 行：S3 环境温度表补 `ESP32-S3RH2 | 105 ℃ | 2 MB Quad SPI PSRAM`，并把 FN8/FH4R2 备注补成“Quad SPI Flash（FH4R2 另带 2 MB Quad PSRAM）”。原表只列三行，容易被读成“S3 只要带 PSRAM 就是 65 ℃”；RH2 是 105 ℃ 的反例。

## 4. `docs/hardware/thermal/02-cooling-and-measurement.mdx`（30 条）

| # | 断言 | 证据（型号 + 文档 + 章节/表号） | 结论 |
| ---: | --- | --- | --- |
| 1 | §1.1 70%～95%、§2.2 60%～95% 从 PCB 走 | SPRA953D §1.1、§2.2 | 正确 |
| 2 | 功率封装 θJC 可低于 2 °C/W（TO-PMOD7 1.35） | SNVA419C §3.5.1 | 正确 |
| 3 | 塑料顶面 θJT 50～200 °C/W | SNVA419C §3.5.1 | 正确 |
| 4 | 自然对流、双面覆铜：1 W / 40 ℃ 至少 15.29 cm²（2.37 in²） | SNVA419C §3.1 Rule 1 | 正确 |
| 5 | 风冷通常把面积减半 | §3.1 | 正确 |
| 6 | 四层板比设计良好的两层板好约 30% | §3.1 | 正确 |
| 7 | DC-DC 至少 1 oz；>3 W 用 2 oz；>6 W 用 4 oz | §3.3 Rule 3 | 正确 |
| 8 | 3×3 in 板 1 oz→2 oz：28.3→21.2 °C/W，25% | §3.3 | 正确 |
| 9 | 横向断口 +5.5 ℃；顺热流断口 +1.5 ℃ | §3.4 Rule 4 | 正确 |
| 10 | 1 cm²、1 oz 铜横向 71.4 °C/W（长宽 1 cm、厚 0.035 mm） | SNVA419C Table 1 | 正确 |
| 11 | 12 mil/0.5 oz 261；12 mil/1 oz 140；8 mil 塞孔 128 | Table 1 + §3.2.1 | 正确 |
| 12 | 1 cm² 板面到空气 1000 °C/W（h≈0.001 W/cm²K=10 W/m²K） | Table 1 | 正确 |
| 13 | 16×261→16.3；40×261→6.5 | 并联算术（261/16、261/40） | 正确 |
| 14 | 焊盘下按 1 mm 间距打阵列 | §3.2 Rule 2 | 正确 |
| 15 | θCS = t/(k×A)，忽略接触热阻 | SPRA953D §2.3 式(7) | 正确 |
| 16 | TIM 表：0.1/0.2/0.5/1.0 mm × k=1/3/6 的 12 个值 | t/(kA) 算术（A=1 cm²） | 正确 |
| 17 | 0.1→0.5 mm 热阻×5；k 1→3 降至 1/3 | 算术 | 正确 |
| 18 | θSA ≤ (Tj−Ta)/P − θJC − θCS | 串联热阻模型 | 正确 |
| 19 | 1.5/2/3 W → 33.2/24.0/14.8 °C/W | 算术（Tj 105、Ta 50、θJC 3、θCS 0.5） | 正确 |
| 20 | 不留余量、2 W、Tj 125 → 34.0 °C/W | 算术 | 正确 |
| 21 | 2 W 例：θCS 0.67、θSA ≤23.8、回算 Tj 97.3 ℃ | 算术 | 正确 |
| 22 | 2 W：无散热器约 30.6 cm²；允许 55 ℃ 温升约 22.2 cm² | 15.29×2；30.58×40/55 | 正确 |
| 23 | 热电偶 36～40 AWG、顶面中心 ±1 mm、胶点 ≤2×2 mm、沿板 25 mm | SPRA953D §3.1 | 正确 |
| 24 | 粗于 36 AWG 可把温差压低 50% 以上；不规范操作误差 5%～50% | §3.1 | 正确 |
| 25 | 散热器钻孔 <1 mm；红外发射率/光斑/反射；内部传感器只测硅片 | §3.1 | 正确 |
| 26 | F103 内部传感器 1.43 V/4.3 mV/℃/±1～2 ℃/17.1 µs | DS5319 Table 51 | 正确 |
| 27 | S3 传感器 −40～125；IDF 分档误差 −10～80 <1 ℃、20～100 <2 ℃、50～125 <3 ℃ | S3 DS §4.2.2.2；ESP-IDF v5.5.1 temp_sensor（stable v6.1.1 同表） | 正确 |
| 28 | 温度传感器驱动非线程安全、不可在中断里调用 | ESP-IDF temp_sensor Thread Safety 与 API 注 | 正确 |
| 29 | Henkel“温度每升 10 ℃ 寿命减半”；TIM 形态（膏/垫/gap filler/相变/胶/绝缘垫） | Henkel 导热材料页 | 正确 |
| 30 | 温升稳态判据：每 10 min 读一次、连续三次变化 ≤1 ℃ | 无标准可依；页面原文已标“工程判据，不是标准” | 无法核实（已限定） |

### 本页改动（0 条）

逐条核对后未发现需要改的数字或章节号；`## 参考资料` 7 条 URL 全部可访问，未改。

## 5. `docs/hardware/boards/esp/esp32-classic.mdx`（45 条）

| # | 断言 | 证据（型号 + 文档 + 章节/表号） | 结论 |
| ---: | --- | --- | --- |
| 1 | 2016 年推出、TSMC 40 nm、双核 LX6 240 MHz | ESP32 DS v5.3 Product Overview/Features | 正确 |
| 2 | 520 KB SRAM、448 KB ROM | ESP32 DS v5.3 第 1 章 Features | 正确 |
| 3 | RTC SRAM 16 KB（原文“以数据手册为准/个位数到十几 KB”） | DS v5.3 Features：16 KB SRAM in RTC | **已改正**：16 KB |
| 4 | WROOM-32 常见 4 MB Flash | DevKitC V4 订购表（32E 4 MB） | 正确 |
| 5 | PSRAM“WROVER 常见 2 MB”（原文，三处） | WROVER-E DS：N4R8/N8R8 为 8 MB；EOL N4R2/N8R2/N16R2 为 2 MB | **已改正**：WROVER-E 8 MB（EOL R2 2 MB） |
| 6 | WiFi 4 802.11b/g/n + BT 4.2 BR/EDR + BLE | DS v5.3 Features | 正确 |
| 7 | 以太网 MAC + 专用 DMA + IEEE 1588 | DS v5.3 Features | 正确 |
| 8 | 片内霍尔“有，接 ADC1_CH0/CH3（GPIO36/39）” | TRM v4.8（2022-12）按 PCN20221202 移除 hall 章；DS v5.3 Features 未列 | **无法核实并降级**：改为“不再作为可用外设” |
| 9 | 34 个可用 GPIO | DS v5.3 Features | 正确 |
| 10 | 2×12 位 ADC、18 通道 | DS v5.3 Features | 正确 |
| 11 | 2 路 8 位 DAC（GPIO25/26） | DS v5.3 Features + 第 2 章引脚表 | 正确 |
| 12 | 10 路触摸 | DS v5.3 Features | 正确 |
| 13 | 4 个 64 位定时器（2 组×2） | DS v5.3 Features | 正确 |
| 14 | LEDC“8 通道/4 定时器”（原文） | IDF soc_caps 8/4（软件口径）；DS §4.8.8 为 16 个 PWM 发生器、8 个定时器 | **已改正**：补两种口径 |
| 15 | RMT 8 通道/64 字；PCNT 1 组 8 单元×2 通道 | soc_caps；DS §4.8.7 | 正确 |
| 16 | MCPWM 2 组、每组 3 定时器/3 比较器 | TRM：两个外设，各 3 定时器、3 操作器，每个 operator 内含比较器；“3 比较器”口径成立 | 正确 |
| 17 | I2S 2 / I2C 2 / UART 3 / TWAI 1 | DS v5.3 Features；soc_caps | 正确 |
| 18 | SPI“3 个控制器”（原文） | DS v5.3 Features“Four SPI interfaces”；§4.8 SPI0/1/2/3；soc_caps `SOC_SPI_PERIPH_NUM=3`（通用控制器） | **已改正**：4 个控制器 + IDF 口径 |
| 19 | 无原生 USB；QFN48 | DS v5.3 Features/封装 | 正确 |
| 20 | S2：单核 LX7 240、43 GPIO、320 KB、2 DAC、14 触摸、全速 USB OTG | S2 DS Features/§4.2.1.11 | 正确 |
| 21 | S3：双核 LX7 240、45 GPIO、512 KB、BLE 5、USB OTG+Serial/JTAG | S3 DS Features/Table 1-1 | 正确 |
| 22 | C3：RISC-V 160、22 GPIO、400 KB、BLE 5、USB Serial/JTAG | C3 DS Features/Table 1-1 | 正确 |
| 23 | C6：RISC-V 160、30 GPIO、512 KB、WiFi 6、BLE 5、802.15.4 | C6 DS Features | 正确 |
| 24 | S2 原生 USB“有（无 OTG）”（原文） | S2 DS §4.2.1.11：full-speed USB OTG | **已改正**：有（全速 OTG） |
| 25 | C3/C6 原生 USB“无”（原文） | C3/C6 DS Features：USB Serial/JTAG controller（无 OTG） | **已改正**：Serial/JTAG（无 OTG） |
| 26 | C6 LEDC 最高 14 位（原文） | C6 DS §4.2.1.9：20 bits；soc_caps BIT_WIDTH=20 | **已改正**：20 位 |
| 27 | GPIO24 不存在；20/28～31 未引出；34 pad=0～19、21～23、25～27、32～39 | DS 第 2 章 Pins；TRM IO_MUX | 正确 |
| 28 | GPIO6～11 接 Flash 且 DevKitC 以 D0/D1/D2/D3/CMD/CLK 引出 | DS；DevKitC V4 UG J2/J3 与注[2] | 正确 |
| 29 | 5 个 strapping 脚：GPIO0/2/5/12(MTDI)/15(MTDO) | DS Table 3-1 | 正确 |
| 30 | GPIO0：1=SPI 启动、0=下载 | DS Table 3-3 | 正确 |
| 31 | GPIO2“启动模式第二位；SPI 时无关；与 GPIO0 同为 0 才下载”（原文措辞） | DS Table 3-3：SPI=1 任意；Joint Download=0 且 GPIO2=0 | **已改正**：下载模式附加条件 |
| 32 | GPIO12 选 VDD_SDIO 3.3/1.8 V；GPIO15 控 U0TXD；GPIO5 SDIO 时序 | DS §3.2、Table 3-4、Table 3-5 | 正确 |
| 33 | ADC1 通道 0～7=36/37/38/39/32/33/34/35；ADC2 0～9=4/0/2/15/13/12/14/27/25/26 | TRM Table 6.11-1 / IO_MUX；DevKitC UG 排针表 | 正确 |
| 34 | ADC 衰减档 100～950/100～1250/150～1750/150～2450 mV（原文只给范围） | DS Table 4-4 ADC Calibration Results（eFuse 校准后；误差 23/30/40/60 mV）；Table 4-3 注 | **已改正**：补误差列与表号 |
| 35 | ADC2 开 WiFi 读数失败/乱跳（原文） | ESP-IDF ADC oneshot：ADC2 与 WiFi 由驱动仲裁，通常读失败，也可能被干扰 | **已改正**：补仲裁与失败形态 |
| 36 | ADC2 不支持 DMA 连续转换，只能用 ADC1 | soc_caps：`SOC_ADC_DIG_SUPPORTED_UNIT(UNIT) ((UNIT==0)?1:0)`，注释“only support ADC1 using DMA mode” | 正确 |
| 37 | 触摸 10 路映射；RTC IO 18 个；深睡唤醒仅 RTC IO | TRM Table 6.11-1；soc_caps `SOC_RTCIO_PIN_COUNT=18` | 正确 |
| 38 | GPIO 不耐 5 V；工作电压 2.3～3.6 V | DS §5.1/§5.2 | 正确 |
| 39 | 正文引“5.2 推荐工作条件、5.4 DC 特性、5.4/5.6 电流”（原文） | DS 目录：5.2 Recommended Power Supply Characteristics、5.3 DC Characteristics、5.4 RF Current Consumption | **已改正**：5.2/5.3/5.4 |
| 40 | Light Sleep“百 µA”、Deep Sleep“十 µA，以 5.4 节为准”（原文） | DS Table 4-2：Light-sleep 0.8 mA、Deep-sleep 10 µA | **已改正**：0.8 mA / 10 µA，引 Table 4-2 |
| 41 | 板载 LDO“额定约 800 mA”（原文） | AMS1117 DS：SOT-223 1 A 级；Note 2 保证功耗 1.2 W | **已改正**：1 A 级 + 1.2 W 限制 |
| 42 | GPIO36/39“约 80 ns 下拉脉冲，中断有缺陷”（原文） | Errata GPIO-3.11：给 SAR ADC1/ADC2/AMP 上电时输入被拉低约 80 ns；变通=忽略输入 | **已改正**：精确到 GPIO-3.11 与工作区 |
| 43 | “本机 IDF v5.5.6”；“Arduino core 3.x 底层 IDF 5.5.x”（原文） | 本步按 v5.5.1 soc_caps 复核（计数一致）；Arduino core 小版本以发布说明为准 | **已改正**：v5.5.x/5.5.1；Arduino 5.x 一代 |
| 44 | 页面缺 `## 参考资料`（原文只有无 URL 的来源表） | V 线要求 ≥1 条可访问 URL；补充 DS/TRM/DevKitC/Errata/WROVER/IDF 六条 | **已改正**：新增 6 条 URL |
| 45 | ESP32-P4 2023 年推出 | 无数据手册级来源；页面原文已注明“年份是产品大类推出的先后，具体批次见官网” | 无法核实（已限定） |

### 本页改动（16 条）

1. RTC SRAM：`以数据手册为准（个位数到十几 KB）` → `16 KB`（DS v5.3 Features）。
2. PSRAM：`常见 2 MB` → `WROVER-E 常见 8 MB（EOL 的 R2 版本 2 MB）`，共 3 处（第 68/90/141 行）。
3. LEDC：`8 通道/4 定时器` → `ESP-IDF 口径 8 通道/4 定时器；芯片硬件 16 个 PWM 发生器（8 高速+8 低速）与 8 个定时器`（DS §4.8.8），第 99/732 行同步。
4. LEDC：`8 通道/4 定时器` → `ESP-IDF 口径 8 通道/4 定时器；芯片硬件 16 个 PWM 发生器（8 高速+8 低速）与 8 个定时器`（DS §4.8.8），第 99/732 行同步。
5. S2 原生 USB：`有（无 OTG）` → `有（全速 OTG）`（S2 DS §4.2.1.11）。
6. C3/C6 原生 USB：`无` → `Serial/JTAG（无 OTG）`（C3/C6 DS）。
7. C6 LEDC：`14 位` → `20 位`（C6 DS §4.2.1.9；soc_caps）。
8. GPIO2：`启动模式第二位/别被拉低` → `下载模式附加条件（GPIO0=0 且 GPIO2=0，Table 3-3）/别在复位瞬间被拉高`。
9. ADC 衰减档表：补 `校准后总误差 ±23/±30/±40/±60 mV`，表号改为 DS Table 4-4（原写“官方 ADC 文档”），并补 Table 4-3 的 2450 mV 注。
10. ADC2+WiFi：补“oneshot 驱动仲裁、通常读失败、也可能被干扰”，顶表与坑 4 同步。
11. 第 10 节章节号：`5.2 推荐工作条件` → `5.2 Recommended Power Supply Characteristics`；`5.4 DC 特性` → `5.3 DC Characteristics`；`5.4/5.6 电流` → `5.4 RF Current Consumption`。
12. 睡眠电流：`Light Sleep 百 µA / Deep Sleep 十 µA，具体以 5.4 节` → `0.8 mA / 10 µA（DS Table 4-2）`，并改“查第 5 章”为“第 4 章 Table 4-2 + 第 5 章 Table 5-4”。
13. LDO：`额定约 800 mA` → `标称 1 A 级，SOT-223 保证功耗 1.2 W，5→3.3 V 持续电流远低于 1 A`（AMS1117 DS Note 2）。
14. GPIO36/39：`RTC 模拟子系统上电 80 ns 下拉、中断有缺陷、霍尔也占用` → `Errata GPIO-3.11：SAR ADC1/ADC2/AMP 上电时 80 ns 下拉；忽略输入；霍尔功能已从 TRM v4.8 移除`。
15. 版本：`本机 IDF v5.5.6` → `ESP-IDF v5.5.x（本步按 v5.5.1 复核）`（3 处）；`Arduino core 3.x 底层 IDF 5.5.x` → `IDF 5.x 一代，具体小版本以发布说明为准`。
16. 新增 `## 参考资料` 6 条 URL（DS v5.3、TRM v5.9、DevKitC V4 UG、Errata GPIO-3.11、WROVER-E DS、IDF ADC/DAC 文档）。

## 6. 无法核实并降级（5 条）

1. **逻辑分析仪采样率经验值**（current-logic #26）：5～10 倍、400 kHz I2C 2～10 MSa/s、10 MHz SPI 50～100 MSa/s 无标准可依；页面原文已明确写“这是工程经验，不是标准”，保留限定。
2. **逻辑分析仪门限约 1.5 V**（current-logic #27）：各机型门限不同；页面原文已写“以你的型号规格为准”，保留限定。
3. **温升稳态判据**（thermal/02 #30）：10 min/3 次 ≤1 ℃ 是工程判据；页面原文已标注“这是工程判据，不是标准”，保留限定。
4. **ESP32 片内霍尔传感器**（esp32-classic #8）：TRM v4.8 起按 PCN20221202 移除 hall 章、DS v5.3 Features 未列；已改为“不再作为可用外设”，需要磁场检测请外置霍尔器件。
5. **ESP32-P4 2023 年**（esp32-classic #45）：无数据手册级来源；页面原文已注明“年份是产品大类推出的先后，具体批次见官网”，保留限定。

## 7. 给复核 / 发布步骤的事实

1. 本步只改 4 个 docs 页 + `_ops/rounds/round-013.json`（verify 段）+ 本文件；未动 `sidebars.ts`、未新增/删除页面、未改其他线页面。
2. `gate --round round-013.json --strict` 仍有 11 条错误，全部来自 E1/E2 未完成（三页篇幅/mermaid/来源、BMS 三页未建、Q 未改），**V 四页 0 错 0 警**；V 四页单独 `gate --page --strict` 为 4 页 0 错 0 警。
3. `sources --page` 四页 20 个 URL 全 200；整轮 `sources --round` 等 E1/E2 完成后由复核步复跑。
4. 行数（gate 口径：frontmatter 之后非空行）：current-logic 289、thermal/01 304、thermal/02 303、esp32-classic 806；四页 description 均在 40～160 内。
5. 本 worktree 无 `node_modules`，`npm run build` 与 `check_sidebar.js` 留给复核步；本步用主工作区 node_modules 的等价检查除外（未跑 sidebar，因为未改 sidebars.ts）。
6. 环境：跑 git 前清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`；ST 需浏览器 UA；JEDEC 站点 403，热阻定义按 TI SPRA953D 转述；Espressif 文档部分旧 URL 会 302/meta refresh 到 `/adc/adc_oneshot.html` 等新路径，本轮引的是新路径。
