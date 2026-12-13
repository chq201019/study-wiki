# 第 17 轮校验线 V 报告

范围：`_ops/rounds/round-017.json` 的 4 个 V 任务（全部是第 15/16 轮新建或扩写、首次过 V 的页）：

| 任务 | 页面 | 行数（gate 口径） |
| --- | --- | --- |
| V-eth-phy | `docs/hardware/ethernet/01-phy-rmii.mdx` | 319 |
| V-eth-magnetics | `docs/hardware/ethernet/02-magnetics-poe.mdx` | 304 |
| V-adc-esp | `docs/hardware/esp-basics/35-adc-esp.mdx` | 327 |
| V-choose-board | `docs/hardware/esp-basics/02-choose-board.mdx` | 288 |

结论口径：一条「可核查断言」= 一个引脚/位/电压/电流/时序/型号/API 名/版本号，或一句能证伪的因果关系。同一段里并列的多个数字若来自同一张表，合并为一条。共 **184 条**：

| 页面 | 断言 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- |
| 01-phy-rmii | 50 | 47 | 3 | 0 |
| 02-magnetics-poe | 52 | 48 | 4 | 0 |
| 35-adc-esp | 42 | 42 | 0 | 0 |
| 02-choose-board | 40 | 39 | 1 | 0 |
| 合计 | 184 | 176 | 8 | 0 |

降级为 0 的原因：四页的数字全部能指到「型号 + 文档 + 章节/表号」；少数布局/工程建议（如串阻位置、源阻抗影响）在报告里标为「工程惯例，非手册数值」，页面本身已写成方法而非数据。

核对用的文档与 URL（本步全部下载到 `_ops/rounds/v17/` 抽文本核对，核对完已删除）：

| 文档 | URL | 用途 |
| --- | --- | --- |
| TI DP83848C/DP83848I/DP83848VYB/DP83848YB DS（SNLS266E，2015-03） | https://www.ti.com/lit/ds/symlink/dp83848c.pdf | 01、02 两页的 PHY 侧全部数字 |
| TI DP83867IR/DP83867CR DS（SNLS484J，2026-06 修订） | https://www.ti.com/lit/ds/symlink/dp83867ir.pdf | RGMII/终端/ESD/布局 |
| TI TPS2375 DS（SLVS525B） | https://www.ti.com/lit/ds/symlink/tps2375.pdf | UVLO/分级表/DET |
| TI TPS2378 DS（SLVSB99C） | https://www.ti.com/lit/ds/symlink/tps2378.pdf | af/at 限值/分级/检测 |
| TI AN-1469 PHYTER Design & Layout Guide（SNLA079D） | https://www.ti.com/lit/an/snla079/snla079.pdf | 变压器/Bob Smith/机壳地 |
| Espressif ESP32 DS v5.3 | https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf | EMAC/ADC/型号状态表 |
| Espressif ESP32-S2 DS v1.9 | https://www.espressif.com/sites/default/files/documentation/esp32-s2_datasheet_en.pdf | S2 参数与 ADC |
| Espressif ESP32-S3 DS v2.2 | https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf | S3 GPIO/ADC |
| Espressif ESP32-C3 DS v2.5 | https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf | C3 参数/ADC |
| Espressif ESP32-C5 DS v1.5 | https://www.espressif.com/sites/default/files/documentation/esp32-c5_datasheet_en.pdf | C5 参数 |
| Espressif ESP32-C6 DS v1.6 | https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf | C6 参数/ADC |
| Espressif ESP32-C61 DS v1.1 | https://www.espressif.com/sites/default/files/documentation/esp32-c61_datasheet_en.pdf | C61 参数 |
| Espressif ESP32-H2 DS v1.3 | https://www.espressif.com/sites/default/files/documentation/esp32-h2_datasheet_en.pdf | H2 参数 |
| Espressif ESP32-P4 DS v0.7 | https://www.espressif.com/sites/default/files/documentation/esp32-p4_datasheet_en.pdf | P4 参数 |
| Espressif ESP32-S3-WROOM-1 v1.8 | https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf | 订购表/温度/ECC |
| Espressif ESP32-WROOM-32 v3.8 | https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32_datasheet_en.pdf | NRND 水印 |
| ESP-IDF esp_eth 文档 | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_eth.html | RMII 时钟/引脚/ioctl/枚举 |
| ESP-IDF ADC oneshot（正文页，带 `/adc/`） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/adc_oneshot.html | ADC2/Wi-Fi、TIMEOUT |
| ESP-IDF ADC calibration（ESP32 与 S3 两版） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/adc_calibration.html | Vref/方案/降噪 |
| ESP-IDF ADC continuous | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/adc_continuous.html | I2S0/pool/TYPE |
| ESP-IDF build-system | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html | `idf.py --list-targets` |
| ESP-IDF v5.3.5 `components/soc` 目录 | https://github.com/espressif/esp-idf/tree/v5.3.5/components/soc | 十个目标 |
| ESP-IDF v5.3.5 `adc_types.h` | https://github.com/espressif/esp-idf/blob/v5.3.5/components/hal/include/hal/adc_types.h | 衰减枚举/TYPE1/2 |
| ESP-IDF v5.3.5 `adc_cali.h` | https://github.com/espressif/esp-idf/blob/v5.3.5/components/esp_adc/include/esp_adc/adc_cali.h | 校准方案位掩码 |
| IEEE 802.3 | https://standards.ieee.org/ieee/802.3/ | Clause 40 线对定义 |

---

## 1. `01-phy-rmii.mdx`（50 条）

| # | 断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | MAC 负责成帧/CRC/地址过滤/DMA/半双工 CSMA-CD | 正确 | ESP32 DS §4.8.13 Feature List |
| 2 | PHY 做 4B/5B + MLT-3（100M）、PAM-5（1000M） | 正确 | DP83848C §6.5；DP83867 §7.1 |
| 3 | 变压器四作用（隔离/共模/匹配/中心抽头供电） | 正确 | AN-1469 §2.3；DP83848C §7.2.1.4 |
| 4 | 没有 MAC 就接不了 RMII PHY | 正确 | ESP32 DS §4.8.13 |
| 5 | ESP32 需外部 PHY，17 根 MII 或 9 根 RMII | 正确 | ESP32 DS §4.8.13 原文 |
| 6 | ESP32-S3 特性列表与框图里没有 EMAC | 正确 | S3 DS v2.2 全文检索无 Ethernet/EMAC |
| 7 | MII 4 bit，100M 用 25 MHz、10M 用 2.5 MHz | 正确 | DP83848C §4.4 TX_CLK/RX_CLK |
| 8 | MII 15（含 TX_ER 16）/ 17（含 TX_ER 18）根 | 正确 | ESP32 DS「17 signals of MII」；含 TX_ER 与 MDC/MDIO 为 18（ESP-IDF 文档亦称 MII up to 18） |
| 9 | RMII 2 bit @ 50 MHz，100M = 2 × 50 | 正确 | DP83848C §6.4.2 |
| 10 | RMII 10M 时每 10 个时钟采一次 | 正确 | DP83848C §6.4.2 原文 |
| 11 | RMII 7 数据 + 2 管理 = 9 | 已改正（计数口径） | ESP-IDF esp_eth「RMII … 9」；DP83848C §6.4.2 列 7 个 + RX_ER(optional)。原表「7（RX_ER 可选）」易被读成 7 含 RX_ER，已改「另计」 |
| 12 | GMII 8 bit @125 MHz，24 / 26 根 | 正确 | DP83867 §7.4.1.1「24 pins for GMII」 |
| 13 | RGMII 4 bit 双沿 @125 MHz，12 / 14 根 | 正确 | DP83867 §7.4.1.1「12 pins for RGMII」 |
| 14 | RGMII 16 档可编程延迟、每档 0.25 ns、收发独立 | 正确 | DP83867 §7.4.1.1.2；RGMIIDCTL(0x0086) 0.25～4.00 ns |
| 15 | ESP-IDF 只支持 RMII | 正确 | esp_eth Note 原文 |
| 16 | RMII 数据面引脚 GPIO0/21/19/22/25/26/27 | 正确 | ESP32 DS Table 6-3 |
| 17 | RX_ER 在 GPIO13(MTCK)；MDC/MDIO 可任意 GPIO | 正确 | ESP32 DS Table 6-3 |
| 18 | 引脚表出处「§4.10 的 IO_MUX 表（第 49 页）」 | 已改正（出处） | EMAC 表是附录 A.3 的 Table 6-3（第 68 页）；§4.10 是 Peripheral Pin Configurations（第 46 页起） |
| 19 | MAC TX/RX 与 PHY 同名相连，不交叉 | 正确 | DP83848C §4.4（TX_EN/TXD 为输入、RXD 为输出） |
| 20 | CRS_DV 是载波与接收有效复用 | 正确 | DP83848C §4.4 CRS/CRS_DV |
| 21 | REF_CLK 走线尽量短、远离射频与电感 | 正确 | esp_eth 原文 |
| 22 | 50 MHz 时钟精度 0.005%（±50 ppm） | 正确 | DP83848C Table 7-2；§4.5 CLK_OUT 说明 |
| 23 | RMII 必须 50 MHz 振荡器接 X1，不支持 50 MHz 晶振 | 正确 | DP83848C §6.4.2 原句 |
| 24 | 三种 REF_CLK 来源与 ESP-IDF 配置项 | 正确 | esp_eth 三个 bullet + EMAC_CLK_EXT_IN/OUT |
| 25 | 对 DP83848C 方案 A（PHY 倍频 50M）不成立 | 正确 | §4.5/§6.4.2：X1 必须 50 MHz，25 MHz 晶振只用于 MII |
| 26 | GPIO0 是 strapping，需硬件默认关 REF_CLK | 正确 | esp_eth 原文与三种解法 |
| 27 | Wi-Fi/蓝牙同时工作时不要让 ESP32 出 REF_CLK | 正确 | esp_eth Warning 原文 |
| 28 | EMAC_CLK_OUT 用内部 Audio PLL，与 I2S 冲突 | 正确 | esp_eth Warning 原文 |
| 29 | MDIO 可访问 32 个 16 位寄存器、总线上 32 颗 PHY | 正确 | DP83848C §6.4.3.2 |
| 30 | MDIO 帧 7 字段（前导/起始/操作码/PHY 地址/寄存器/转向/数据） | 正确 | DP83848C Table 6-4 + §6.4.3.2（前导 32 bit） |
| 31 | MDIO 需 1.5 kΩ 上拉 | 正确 | §4.3 MDIO 引脚说明、§6.4.3.2 |
| 32 | MDC 最高 25 MHz，无最低；T2.3.4 给 2.5～25 MHz | 正确 | §4.3；§5.6 T2.3.4（手册正文与 AC 表本身不一致，页已如实并列） |
| 33 | MDC→MDIO 输出延迟 0～30 ns，输入建立/保持 10 ns | 正确 | T2.3.1～T2.3.3 |
| 34 | 上电 167 ms 才能访问；RMII 最小 84 ms | 正确 | T2.1.1 与脚注 (1) |
| 35 | 寄存器地图 0x00/0x01/0x02/0x03/0x04/0x05/0x19 | 正确 | DP83848C Table 6-7 |
| 36 | BMCR bit15 复位、bit12 自协商使能、bit9 重启；BMSR bit2 为 latched-low | 正确 | Table 6-9、Table 6-10 |
| 37 | 读回 0xFFFF / 0x0000 的判据 | 正确（工程判据，非手册数值） | MDIO 上拉与短路语义 |
| 38 | 重启自协商后等 2～3 s | 正确 | §6.3.1.6 原文 |
| 39 | PHY 地址 5 根 strap（RXD[3:0]+COL）、默认 0x01、地址 0 进 Isolate、2.2 kΩ | 正确 | §4.9、§6.4.5、引脚说明（PHYAD0 弱上拉、PHYAD[4:1] 弱下拉） |
| 40 | ESP-IDF `phy_addr` 0～15，单 PHY 可填 -1 自动探测 | 正确 | esp_eth 原文（ioctl 侧另说 0～31） |
| 41 | RESET_N ≥1 µs；复位后 3 µs 才可访问 MDIO；复位超时 100 ms | 正确 | T2.2.4、T2.2.1、§6.4.7.1、esp_eth |
| 42 | AN_EN/AN1/AN0 默认 111 时广告 10/100 半双工与全双工 | 正确 | Table 6-1；引脚说明「default is 111」 |
| 43 | Auto-MDIX 默认开启，强制模式不工作 | 正确 | §6.3.2 原文与 NOTE |
| 44 | 选型表 8 行（速率/接口/供电/功耗/封装/温度/时钟/终端） | 正确 | DP83848C Features、§5.3、Table 3-1、§7.2.2.1.1；DP83867 Features、订购表、§9.2.1.1 |
| 45 | 布局表 10 行（100 Ω/68 Ω/50 Ω/6 in/2 in/11 ps/挖空/1206） | 正确 | DP83848C §7.2.2.1、§7.2.1.4；DP83867 §9.2.2.1.1、§9.2.2.2.1；AN-1469 §2.4。「靠近 PHY 放」是布局惯例，该节只给 50 Ω 数值 |
| 46 | DP83867 MDI ±8000 V、其他 ±2500 V；DP83848C 全引脚 ±4000 V | 正确 | DP83867 §6.2；DP83848C §5.2 |
| 47 | `esp_eth_ioctl(ETH_CMD_G_SPEED/G_DUPLEX_MODE)`、`ETHERNET_EVENT_*`、`ETH_EVENT` | 正确 | esp_eth 命令表与事件示例 |
| 48 | `ETH_LINK_FULL_DUPLEX` 枚举名 | 已改正 | esp_eth 只有 `eth_duplex_t { ETH_DUPLEX_HALF, ETH_DUPLEX_FULL }`；原名不存在，示例代码编不过 |
| 49 | `ethtool` / `ip -s link` / `dmesg` 三行判据 | 正确（工具输出，非手册数值） | 内核工具常规输出 |
| 50 | MDI 单端 50 Ω / 差分 100 Ω、走同一层 | 正确 | DP83867 §9.2.2.2.1 |

## 2. `02-magnetics-poe.mdx`（52 条）

| # | 断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | 变压器四作用 | 正确 | AN-1469 §2.3；DP83848C §7.2.1.4 |
| 2 | DP83848C：磁性件影响大，建议隔离变压器 + 集成共模扼流圈 | 正确 | §7.2.1.4 原文 |
| 3 | 中心抽头经 75 Ω + 1000 pF 接机壳地，电容耐压 ≥2 kV | 正确 | AN-1469 §2.3 原文 |
| 4 | 磁件四要素（变压器/扼流圈/中心抽头/屏蔽壳） | 正确（定性） | AN-1469 §2.3、§10.2 |
| 5 | 布局三规则（下方不走线/挖空平面/靠近 RJ45） | 正确 | DP83848C §7.2.1.4；AN-1469 §2.4 |
| 6 | Table 7-4 九行参数（1:1 ±2%、-1 dB、-16/-12/-10 dB、-30/-20 dB、-35 dB、1500 Vrms） | 正确 | DP83848C Table 7-4 逐行（原文另有一行串扰 -30 dB@60 MHz，页面未列） |
| 7 | 1500 Vrms 是 Hi-Pot 试验值，不是工作电压 | 正确 | Table 7-4 的 HPOT 条件 |
| 8 | 回波损耗分 1～30/30～60/60～80 MHz 三段 | 正确 | Table 7-4 |
| 9 | 千兆四对，PHY 侧四个中心抽头各自 0.1 µF 下地、互不连通 | 正确 | DP83867 Figure 9-2 注 A |
| 10 | 1000BASE-T 八根全用，PoE 只能幻象供电 | 正确 | TPS2378 Table 2 正文；IEEE 802.3 Clause 40 |
| 11 | 两对磁件接千兆最多跑百兆 | 正确（工程结论） | 1000BASE-T 需四对 |
| 12 | 中心抽头两种接法相反 | 正确 | DP83848C Figure 7-2「CENTER TAP IS PULLED TO VDD」；DP83867 Figure 9-2 注 A |
| 13 | 49.9 Ω ±1% 拉到 VDD | 正确 | Figure 7-2 与「All values are typical and are +/- 1%」 |
| 14 | DP83848C 0.1 µF 到 VDD；DP83867 每抽头 0.1 µF 下地 | 正确 | 同上 |
| 15 | 中心抽头接错的后果 | 正确（定性） | 驱动器偏置/共模回路 |
| 16 | 抄图三步自检 | 正确（方法） | 无手册数值 |
| 17 | Bob Smith：75 Ω + 1000 pF 到机壳地，抑制共模与空闲对噪声 | 正确 | AN-1469 §2.3 原文 |
| 18 | PoE 不适用 Bob Smith（原文引文） | 正确 | AN-1469 §2.3 Note 原文 |
| 19 | 「75 Ω 对 48 V 约 0.6 A」 | 已改正 | 百兆一去一回各一只 75 Ω（共 150 Ω）→ 48 V ÷ 150 Ω ≈ 0.32 A；原文忽略了回流那只。千兆四对并联时才 0.64 A。两处（正文与 Q&A）都已改 |
| 20 | 场景表：普通 10/100 与千兆要、PoE 不要 | 正确 | AN-1469 §2.3；DP83867 Figure 9-2 |
| 21 | 布局注意（75 Ω/1 nF 靠近 RJ45、机壳地与信号地留缝、屏蔽壳接地） | 正确 | AN-1469 §2.4 |
| 22 | RJ45 八针 × 线对 × 10/100/1000 × PoE A/B 表 | 正确 | IEEE 802.3 Clause 40（BI_DA～BI_DD）；TPS2378 Table 2 正文（1–2/3–6 与 4–5/7–8） |
| 23 | 10/100 只用 1、2、3、6 | 正确 | 同上 |
| 24 | 1000BASE-T 八根全用，无空闲对 | 正确 | 同上 |
| 25 | 方式 A/B 由 PSE 决定，PD 需整流桥 | 正确 | TPS2378 Table 2 正文；TPS2375 DET 说明「two silicon rectifiers」 |
| 26 | 集成磁性件与分立的取舍 | 正确（定性） | — |
| 27 | 屏蔽壳接机壳地、不接信号地 | 正确 | AN-1469 §2.4 |
| 28 | af/at 五参数表（15.4/30 W、44/50 V、12.95/25.5 W、37～57/42.5～57 V、Class 0～3/4） | 正确 | TPS2378 Table 2、Table 1 |
| 29 | 42.5 V 下限只适用于 >13 W 的 Type 2 | 正确 | TPS2378 Table 2「POWER > 13 W」列 |
| 30 | 检测电压 2.7～10.1 V | 正确 | TPS2378 Figure 17；TPS2375 Figure 18 |
| 31 | 签名 25 kΩ；23.75～26.25 kΩ；TI 建议 24.9 kΩ ±1% | 正确 | TPS2378 §7.3.4 正文原文（该文件修订记录称已改为 23.7～26.3 kΩ，但正文未同步，页按正文与 802.3at 写） |
| 32 | 分级电压 14.5～20.5 V | 正确 | Figure 17 的 Classify 区间 |
| 33 | TPS2375 UVLO 39.3 V 开、30.5 V 关 | 正确 | TPS2375 AVAILABLE OPTIONS 表 |
| 34 | 浪涌限流与 PG 释放 | 正确 | TPS2375 Description |
| 35 | TPS2375 分级表（4420/953/549/357/255 Ω，0～4/9～12/17～20/26～30/36～44 mA） | 正确 | TPS2375 Table 1（PDF 文本列有错位，已按行还原核对） |
| 36 | Class 4 的 PD 功率 25.5 W 与 63.4 Ω | 已改正（出处） | TPS2378 Table 1；TPS2375 Table 1 该行 PD 功率为「—」，原注只写 TPS2375 Table 1 |
| 37 | TPS2378 在 CLS 上加约 2.5 V 量电流 | 正确 | TPS2378 §7.3.3 |
| 38 | 方式 A/B 线对表 | 正确 | TPS2378 Table 2 正文 |
| 39 | 48 V vs 24 V 复算（11.52/50.0/64.98 W；0.600/0.503 A；4.5/3.16 W） | 正确 | 本机复算 P=V²/(4R) 与 (V−IR)I=25.5；与 TPS2378 Table 2 的 42.5 V/30 W/25.5 W 对上 |
| 40 | 最大传输功率公式 P=V²/(4R) | 正确 | 数学 |
| 41 | PoE 与非 PoE 的物料差异 7 条 | 正确（定性） | — |
| 42 | 隔离/浪涌/EMC 的处置 | 正确（定性） | 认证要求 |
| 43 | DP83867 MDI ±8000 V（IRPAP/IRRGZ，按 IEC 61000-4-2）、其他 ±2500 V | 正确 | DP83867 §6.2 与脚注 (2) |
| 44 | DP83848C 全引脚 HBM ±4000 V | 正确 | DP83848C §5.2 |
| 45 | 整机 EMC 整改顺序 6 步 | 正确（方法） | — |
| 46 | 排查表 8 行 | 正确（方法） | — |
| 47 | 三类故障测量顺序 | 正确（方法） | — |
| 48 | BMSR 用 bit14/13/11/10 解速率与双工 | 已改正 | DP83848C Table 6-10：bit14=100TX 全、13=100TX 半、12=10T 全、11=10T 半。原文把 bit11 当全双工，代码会在 10M 半双工时误报 full；已改 bit12 并补文字 |
| 49 | BMSR bit2 是 latched-low | 正确 | Table 6-10（RO/LL） |
| 50 | 无差错传输 150 米 | 正确 | DP83848C Features |
| 51 | PoE 预算输出 4 个数（0.600 A / 42.5 V / 4.5 W / 30.0 W） | 正确 | 本机复算并与 Table 2 对照 |
| 52 | 「TPS2375 的检测电阻范围按两个硅整流器留余量」 | 已改正 | 手册说的是 DET 检测**电压窗口**（1.4～11.3 V）为两个硅整流器留余量，不是电阻容差；已改表述 |

## 3. `35-adc-esp.mdx`（42 条）

| # | 断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | S3/ESP32 均为 12 位 SAR | 正确 | S3 DS Table 5-5；ESP32 DS §4.9.1 |
| 2 | S3 DNL ±4 LSB、INL ±8 LSB | 正确 | S3 DS Table 5-5 |
| 3 | ESP32 DNL ±7 LSB、INL ±12 LSB | 正确 | ESP32 DS Table 4-3 |
| 4 | S3 采样率 100 kSPS | 正确 | S3 DS Table 5-5 |
| 5 | ESP32 RTC 200 ksps / DIG 2 Msps | 正确 | ESP32 DS Table 4-3 |
| 6 | S3 12 dB 档 0～2900 mV、±50 mV | 正确 | S3 DS Table 5-6 |
| 7 | ESP32 12 dB 档 150～2450 mV、±60 mV | 正确 | ESP32 DS Table 4-4 |
| 8 | ±50 mV 在 2900 mV 上约 1.7% | 正确 | 本机复算 50/2900 = 1.72% |
| 9 | S3 四档（0～850/±5、0～1100/±6、0～1600/±10、0～2900/±50） | 正确 | S3 DS Table 5-6 逐行 |
| 10 | ESP32 四档（100～950/±23、100～1250/±30、150～1750/±40、150～2450/±60） | 正确 | ESP32 DS Table 4-4 逐行 |
| 11 | Vref 设计 1100 mV，实际 1000～1200 mV | 正确 | adc_calibration 文档 Introduction 原文 |
| 12 | 衰减 k = 1 / 0.75 / 0.5 / 0.25 | 正确 | 10^(−dB/20) 复算 |
| 13 | 理论满量程 1100 / 1467 / 2200 / 4400 mV | 正确 | Vref/k 复算 |
| 14 | 4400 mV 只是外推，S3 只保证到 2900 mV | 正确 | S3 Table 5-6 |
| 15 | ESP32 12 dB 档低于 150 mV 非线性 | 正确 | Table 4-4 有效范围下限 150 mV |
| 16 | `ADC_ATTEN_DB_11` 已废弃、等同 `ADC_ATTEN_DB_12` | 正确 | ESP-IDF v5.3.5 `adc_types.h`（deprecated = DB_12） |
| 17 | 12 dB 档 1 LSB = 1.07 mV | 正确 | (1100/0.25)/4095 复算 |
| 18 | 0 dB 档 0.27 mV/LSB | 正确 | 1100/4095 = 0.2686 |
| 19 | 误差来源表 6 行 | 正确 | 数据手册 + 复算 |
| 20 | 旧 `esp_adc_cal` / 新 `adc_cali` 对照 | 正确 | adc_calibration 文档、`esp_adc_cal.h` |
| 21 | 两代都用 eFuse 校准参数 | 正确 | adc_calibration 文档 |
| 22 | line fitting 两点、curve fitting 多点；ESP32 只支持 line fitting | 正确 | ESP32 版文档「ESP32 supports LINE_FITTING」；S3 版「supports CURVE_FITTING」 |
| 23 | `adc_oneshot_*`、`adc_cali_*` 的 API 名与结构体字段 | 正确 | adc_oneshot / adc_calibration 文档 API 段 |
| 24 | `adc_cali_check_scheme` + `scheme & ADC_CALI_SCHEME_VER_CURVE_FITTING` | 正确 | `adc_cali.h`：LINE_FITTING=BIT(0)、CURVE_FITTING=BIT(1) |
| 25 | 校准救不了 INL/DNL、噪声、分压误差 | 正确 | 数据手册 + 文档 |
| 26 | oneshot 与 continuous 的分工表 | 正确 | adc_continuous 文档 |
| 27 | continuous 占用 I2S0 | 正确 | adc_continuous 文档（ESP_ERR_NOT_FOUND 表示 I2S0 被占用） |
| 28 | `ESP_ERR_INVALID_STATE` = pool 满、新数据丢失 | 正确 | adc_continuous 文档 Read Conversion Result |
| 29 | TYPE2 用于 S3/C3，经典 ESP32 只有 TYPE1 | 正确 | `adc_types.h`（ESP32 注「Only type1 is valid」；S3/C3 结构体只有 type2） |
| 30 | 并 100 nF、多采样平均（示意 64 次） | 正确 | adc_calibration「Minimize Noise」 |
| 31 | 过采样 1/√N、样本 ×4 噪声减半、+1 位 | 正确 | 数学 |
| 32 | 分压公式与三行表（2.10 V/21 µA/50 kΩ；210 µA/5 kΩ） | 正确 | 本机复算 |
| 33 | 50 kΩ 源阻抗会让 SAR 采样电容充不满 | 正确（工程结论） | 无手册数值 |
| 34 | 串 1 kΩ + 100 nF 做输入保护 | 正确（工程建议） | — |
| 35 | ADC2 也被 Wi-Fi 使用，驱动做了互斥 | 正确 | adc_oneshot 文档 Hardware Limitations 原文 |
| 36 | `adc_oneshot_read` 可能返回 `ESP_ERR_TIMEOUT` 且结果无效 | 正确 | adc_oneshot 文档与 API 返回说明 |
| 37 | 通道表：ESP32 8+10、S2 10+10、S3 10+10、C3 5+1、C6 7+0 | 正确 | 各 DS（18/20/20/6/7 通道）+ 引脚表（ADC1_CH9=GPIO10/ADC2_CH0=GPIO11 等） |
| 38 | ADC1 不受占用影响，但电源/地弹跳仍会串入 | 正确（定性） | — |
| 39 | 换方案判据表 6 行 | 正确 | 数据手册 + 定性 |
| 40 | 三步验证（比对/噪声/线性） | 正确（方法） | — |
| 41 | numpy 统计脚本 | 正确 | numpy API |
| 42 | 坑表 8 行 | 正确 | 数据手册/文档 |

## 4. `02-choose-board.mdx`（40 条）

| # | 断言 | 结论 | 证据 |
| --- | --- | --- | --- |
| 1 | 推荐 N16R8：S3 原生 USB、双核 240 MHz、45 GPIO | 正确 | S3 DS；WROOM-1 Table 1-1 |
| 2 | C3：单核 RISC-V 160 MHz、22 GPIO | 正确 | C3 DS |
| 3 | 价格口径为站内量级、非官方报价 | 正确（已声明） | 页面自述 |
| 4 | 决策树（H2/C5/C6/C3/S3/P4 的分支条件） | 正确 | 各 DS 的无线能力 |
| 5 | 五个问题（H2 无 Wi-Fi、C5 双频、R8 65 ℃、C3 22 GPIO、S2/S3/P4 有 OTG） | 正确 | 各 DS + WROOM-1 |
| 6 | 全家族表 9 行 × 6 列 | 正确 | 逐格核对：GPIO 34/43/45/22/29/30-22/30/19/55；SRAM 520/320/512/400(含 16 cache)/384+16/512+16/320/320/768+32 KB；主频 240/240/240/160/240/160/160/96/400 MHz；无线/USB 逐项 |
| 7 | C3 的 400 KB 含 16 KB cache | 正确 | C3 DS |
| 8 | C6 GPIO 30（QFN40）/ 22（QFN32） | 正确 | C6 DS 封面 |
| 9 | P4 没有无线 | 正确 | P4 DS |
| 10 | S2 没有蓝牙 | 正确 | S2 DS |
| 11 | 系列定位表 9 行 | 正确（定性） | — |
| 12 | 产品线字母 S/C/H/P 的含义 | 正确（定性） | 命名规律 |
| 13 | ESP-IDF v5.3.5 支持十个目标（esp32/s2/s3/c2/c3/c5/c6/c61/h2/p4） | 正确 | GitHub v5.3.5 `components/soc` 目录正好这 10 个 |
| 14 | `idf.py --list-targets` 可查目标 | 正确 | build-system 文档原文 |
| 15 | C2/C5/C61/H2/P4 属偏门型号 | 正确（定性） | — |
| 16 | 后缀 N4/N8/N16、R2、R8、R16V、H4、U | 正确 | WROOM-1 Table 1-1/1-2 与注释 7 |
| 17 | N16R8 = 16 MB Flash + 8 MB Octal PSRAM + PCB 天线 | 正确 | WROOM-1 订购表 |
| 18 | R8/R16V 为 −40～65 ℃，其余（含 R2）−40～85 ℃ | 正确 | WROOM-1 §1 原文 |
| 19 | ECC 后可到 85 ℃，可用 PSRAM 少 1/16 | 正确 | WROOM-1 §1 原文 |
| 20 | H4 为 4 MB Flash、上限 105 ℃ | 正确 | WROOM-1 §1 原文 |
| 21 | N16R16V 存在，VDD_SPI 为 1.8 V | 正确 | 订购表 N16R16VA + 注 7 |
| 22 | 分区表 5 行（nvs/phy_init/app/ota_1/storage） | 正确 | ESP-IDF 分区表通用定义 |
| 23 | 双分区 OTA 要存两份固件 | 正确（推算） | 逻辑 |
| 24 | `esp_flash_get_size`/`esp_psram_get_size`/`heap_caps_get_total_size` | 正确 | ESP-IDF API |
| 25 | PSRAM 未开启时 `esp_psram_get_size()` 返回 0 | 正确（工程结论） | — |
| 26 | `esptool.py flash_id` 查 Flash | 正确 | esptool 命令 |
| 27 | 开发板形态表 4 行 | 正确（定性） | — |
| 28 | 商品页话术表 6 行 | 正确（定性） | 数据手册对照 |
| 29 | 量产关注点表 5 行 | 正确（定性） | — |
| 30 | ESP32-WROOM-32 数据手册封面标 NRND | 正确 | WROOM-32 DS v3.8 每页页脚「Not Recommended For New Designs (NRND)」 |
| 31 | ESP32-D0WDR2-V3 已 EOL | 正确 | ESP32 DS v5.3 封面型号状态表「EOL, upgraded to ESP32-D0WDRH2-V3」 |
| 32 | 配件价格表 | 正确（站内口径） | 页面已声明 |
| 33 | 不建议买表 4 行 | 正确（定性） | — |
| 34 | 常见坑 7 行 | 正确（定性） | — |
| 35 | 选错的三条路 | 正确（定性） | — |
| 36 | 五问表 5 行 | 正确（定性） | — |
| 37 | 采购清单 | 正确（定性） | — |
| 38 | 自检 8 条 | 正确（汇总） | 与正文一致 |
| 39 | 参考资料 11 条的版本号 | 正确 | 逐份 PDF 页脚：S3 v2.2、ESP32 v5.3、C3 v2.5、C6 v1.6、C5 v1.5、C61 v1.1、H2 v1.3、P4 v0.7 |
| 40 | S2 行没有对应来源 | 已改正（补来源） | 表中 S2 行的 43 GPIO/320 KB/240 MHz 原无出处，已补 S2 DS v1.9 |

---

## 5. 本步改动（8 处改正 + 出处/来源补齐，全部定点改，不重写段落）

### 01-phy-rmii.mdx

1. 接口表 RMII 行：`7（RX_ER 可选）` → `7（RX_ER 另计，可选）`。
2. 引脚表出处：`§4.10 的 IO_MUX 表（第 49 页）` → `附录 A.3 的 Table 6-3 Ethernet_MAC（第 68 页的 RMII 两列）与 §2 的 Pin Overview`。
3. 示例代码：`ETH_LINK_FULL_DUPLEX` → `ETH_DUPLEX_FULL`。
4. 参考资料 3/4 条：补 `eth_duplex_t` 与 Table 6-3 的定位。

### 02-magnetics-poe.mdx

5. Bob Smith 泄放电流两处：`约 0.6 A` → `百兆一去一回各一只 75 Ω（共 150 Ω），48 V ÷ 150 Ω ≈ 0.32 A；千兆四对并联时才接近 0.6 A`。
6. 检测/分级两条：补 `TPS2378 Figure 17` 的 PI 电压分区；参考资料 3/4 补 Figure 17/18。
7. TPS2375 Table 1 注：补「Class 4 的 25.5 W 与 63.4 Ω 见 TPS2378 Table 1，TPS2375 该行为「—」」；af/at 表下补「TPS2378 Table 2 把 Type 1 PD 最大输入功率写作 13 W（Rev C 取整）」。
8. BMSR 解码：文字 `bit14/13/11/10` → `bit14/13/12/11`；代码 `(bmsr >> 11)` → `(bmsr >> 12)`。
9. RJ45 表下补线对编号出处（IEEE 802.3 Clause 40 与 TPS2378 Table 2），参考资料新增 IEEE 802.3；DET 说明改为「检测电压窗口 1.4～11.3 V 按两个硅整流器留余量」；参考资料 1 补 Table 6-10。

### 35-adc-esp.mdx

10. 参考资料新增第 6 条：ESP-IDF v5.3.5 `adc_types.h`（`ADC_ATTEN_DB_11` 废弃、`type1`/`type2`）。

### 02-choose-board.mdx

11. NRND/EOL 段：改成「WROOM-32 数据手册 v3.8 每页页脚都印着 NRND」「D0WDR2-V3 在 ESP32 数据手册封面型号状态表里标为 EOL（升级到 D0WDRH2-V3）」。
12. 参考资料：ESP32 条补「封面的 NRND/EOL 型号状态表」，新增 WROOM-32 v3.8 与 S2 v1.9 两份数据手册。

## 6. 核对中发现、但没改的（写给复核与后续轮）

1. **DP83848C 正文与 AC 表自相矛盾**：§4.3 与 §6.4.3.2 说 MDC「no minimum clock rate」，而 §5.6 的 T2.3.4 给最小值 2.5 MHz。页面已如实并列，未改。
2. **TPS2378 修订记录与正文不一致**：Rev C 修订记录称检测签名范围由 23.75～26.25 kΩ 改为 23.7～26.3 kΩ，但 §7.3.4 正文仍写 23.75～26.25 kΩ 与 24.9 kΩ ±1%。页面按正文与 IEEE 802.3at 写，未改。
3. **DP83848C Table 7-4 的 PDF 文本层列错位**：`pdftotext` 抽出的值列整体上移一行（-1/-16/-12/10 与条件列错开）。已用 `-raw` 按页重抽并逐行还原；页面数值与还原结果一致。残留一处：表中还有一行「串扰 -30 dB @60 MHz」，页面未列（属省略，不是错）。
4. **TPS2375 Table 1 的 PDF 文本层同样错位**：电流列整体下移一行；按 Class 0～4 的行顺序还原后与页面一致。
5. **「靠近 PHY 放」**（01 布局表的 50 Ω 串阻）：手册该节只给 50 Ω 数值，位置建议属布局惯例；页面保留，报告标注。
6. **50 kΩ 源阻抗/SAR 采样电容**（35-adc）：属工程结论，手册无对应数字；页面已写成「会让采样电容充不满」的定性表述，可保留。

## 7. 资料可达性（本步实测）

- 下载并解析 15 份 PDF（TI 5 份、Espressif 10 份），全部 200；`pdftotext` 均可抽文本。
- ESP-IDF 文档：`api-reference/peripherals/adc/adc_oneshot.html` 等 **带 `/adc/` 的路径才是正文页**（约 73 KB），不带 `/adc/` 的路径返回 351 字节的跳转页（HTTP 200，但内容是 `<meta refresh>`）。`35-adc-esp` 现有 URL 用的是带 `/adc/` 的正确形式，`round-017.json` 的 `sources` 列表里不带 `/adc/` 的三条会跟到跳转页——两条都能打开，但引用时以页面里的为准。
- `gate --round`（只含 4 个 V 任务的临时 round）：4 页，错误 0，告警 0，退出码 0。
- `sources --round`（同一临时 round）：25 个 URL，失败 0 / 25。
- 六项固定检查与构建不在本步执行（本 worktree 无 node_modules，规矩同第 16 轮），留给复核步骤。

## 8. 给复核步骤的事实

1. 本步只改 4 个 docs 文件；未新增/删除页面；未碰 `sidebars.ts`；未改 E1/E2 页。
2. docs 仍 718 页（V 不改页数）；四页行数按 gate 口径 319 / 304 / 327 / 288，均不小于改动前（319 / 302 / 326 / 286）。
3. `_ops/rounds/round-017.json` 只在四个 V 任务里追加 `verify` 摘要，并在 notes 追加一条；详细逐条证据在本文件。
4. 临时下载目录 `_ops/rounds/v17/`（PDF/HTML/脚本，约 40 MB）与临时 round 文件已删除，未入库。
