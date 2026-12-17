---
bench_review: R07-BENCH-176
category: reference
description: 产线存储一致性检查清单的资料版本与勘误入口：面向 RF-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-015）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- platform/bench
- new
title: 产线存储一致性检查清单：资料版本与勘误入口（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 产线存储一致性检查清单：资料版本与勘误入口（对照）

> 范围声明：R07-RF-08-015 只覆盖 产线存储一致性检查清单 的 资料版本与勘误入口，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-RF-08-015 索引：version-errata-entry；资料版本与勘误入口；对照；产线存储一致性检查清单；tb_timebase；tb_scope_bw；measure_spi_timing；capture_power_loss；CH3/MISO；CH1_rising；probe_ground_loop；31668fb0744c；校验 e52dd69ce33239ea969bad03；指纹 dde4060a32339f4c8025bc3c。 0xe52dd69ce33239ea969bad03 0xdde4060a32339f4c8025bc3c 0x31668fb0744c 0xe52dd69ce33231668f。

## 知识点 1：产线存储一致性检查清单 · 资料版本与勘误入口：对照结论与边界（R07-RF-08-015）

在 R07-RF-08-015 中，产线存储一致性检查清单 的 资料版本与勘误入口 被量化为 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，并按 bench 口径分开记录。在 R07-RF-08-015 中，产线存储一致性检查清单 的 资料版本与勘误入口，以 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-08-015；对象：产线存储一致性检查清单（RF-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：Flash ID、容量、坏块、SD 卡兼容、EEPROM 读写、序列号、固件版本、SHA 校验、良率统计 12 项。
- 目标模式：对照；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-RF-08-015）。

- R07-RF-08-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 产线存储一致性检查清单（RF-08）：Flash ID、容量、坏块、SD 卡兼容、EEPROM 读写、序列号、固件版本、SHA 校验、良率统计 12 项 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-08-015 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：资料版本与勘误入口最终检查：产线存储一致性检查清单（R07-RF-08-015）

R07-RF-08-015 针对 产线存储一致性检查清单 的 资料版本与勘误入口，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-RF-08-015 处理 产线存储一致性检查清单 的 资料版本与勘误入口 时，核对 CH3/MISO 波形、tb_timebase 读回与 CH1_rising 计数，把失败用例与恢复时间附在报告后。

- R07-RF-08-015 交付前逐项勾选：
- [ ] 确认 产线存储一致性检查清单 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-08-015 已归档。
- [ ] 核对 R07-RF-08-015 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-015 的 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-RF-08-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-015 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-015）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 产线存储一致性检查清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：产线存储一致性检查清单常见失败模式与sample_rate_overflow（R07-RF-08-015）

R07-RF-08-015 处理 产线存储一致性检查清单 的 资料版本与勘误入口 时，注入 sample_rate_overflow 检查保护与恢复动作，修复后追加一条回归测试。在 R07-RF-08-015 中，产线存储一致性检查清单 的 资料版本与勘误入口，先量 5.0 V 供电、共地与 CH3/MISO 电平，将结论补进本页故障树。

- R07-RF-08-015 的故障与错误索引：

| 症状/错误线索（R07-RF-08-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-015 的边界测试覆盖 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-015）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：移植视角：资料版本与勘误入口的另一种实现（R07-RF-08-015）

在 R07-RF-08-015 的对照表中，产线存储一致性检查清单 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-RF-08-015 中，产线存储一致性检查清单 的 资料版本与勘误入口，用同一组 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 用例做移植回归，条件变化后重新核算余量。

- R07-RF-08-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-015 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-RF-08-015）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：资料版本与勘误入口背后的tb_timebase与64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次（R07-RF-08-015）

就 产线存储一致性检查清单 的 资料版本与勘误入口 而言，R07-RF-08-015，按 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 估算余量与耗时，必要时回退到最小读写验证。理解 产线存储一致性检查清单 的 资料版本与勘误入口 可先画时序（R07-RF-08-015）：measure_spi_timing 触发→CH3/MISO 变化→CH1_rising 置位→capture_power_loss 处理并回读 tb_timebase。

- 平台事实（R07-RF-08-015）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-08-015）：产线存储一致性检查清单 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-08-015）：页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-RF-08-015 的公式口径按 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-08-015 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-015） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与页写 64 KB，页写 256 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 产线存储一致性检查清单 数据手册为准 |

- R07-RF-08-015 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-08-015） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：台架复核：产线存储一致性检查清单的资料版本与勘误入口（R07-RF-08-015）

对 产线存储一致性检查清单 的 资料版本与勘误入口，R07-RF-08-015，记录仪器带宽、采样率与触发电平，结果对着 tb_scope_bw 与 CH1_rising 计数解释。R07-RF-08-015 针对 产线存储一致性检查清单 的 资料版本与勘误入口，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-RF-08-015 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-08-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | probe_ground_loop | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-08-015 的台架复核记录为 R07-BENCH-176（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-176 / R07-RF-08-015，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 256 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 64 KB，页 256 B，写周期 6 ms，I2C 1000 kHz |
| 台架复核读数（基线） | 实测写周期 6.10 ms，页写 256 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-08-015。 |

## 知识点 7：产线存储一致性检查清单的对照实现与代码（R07-RF-08-015）

按 R07-RF-08-015 的记录，产线存储一致性检查清单 的 资料版本与勘误入口，按 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 写入 tb_timebase 与 tb_scope_bw，将结果写入验收记录与归档。在 R07-RF-08-015 的 对照 版本里，参数按 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-RF-08-015）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-08-015 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-RF-08-015 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-015）。

- 主代码示例（R07-RF-08-015，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-08-015 | 产线存储一致性检查清单 | 资料版本与勘误入口 | 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=CH1_rising；measure_spi_timing / capture_power_loss
echo "case=R07-RF-08-015 bench topic=eeprom cap_kb=64 page_b=256 block_b=512"
python3 - <<'PY'
print("R07-RF-08-015", "pin", "CH3/MISO", "metric", "页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-RF-08-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-015 台架/跟踪检查：产线存储一致性检查清单 / 资料版本与勘误入口
# 期望：64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 64 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年
echo "case=R07-RF-08-015 batch=RF-08 topic=eeprom pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-08-015：产线存储一致性检查清单 在 64 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-08-015）

> 以下链接把 R07-RF-08-015 中的 产线存储一致性检查清单 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡检测与写保护开关：存储测试点与仪器探头（双分区）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-048)（硬件开发 · HW-04）
- [版本迁移与配置升级：A/B 双分区与 OTA 状态机（低功耗）](/docs/software/r07-sw06-storage-reliability/064-filesystem-08-07-ab-ota-state)（软件编程 · SW-06）
- [故障 3 掉电后设备重启：故障树与排错记录（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/039-filesystem-06-17-storage-fault-tree)（课程路线 · CR-09）
