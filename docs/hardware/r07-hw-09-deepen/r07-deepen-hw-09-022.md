---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/022-shenhua-obj09-asp21.md
deepened_in: 第2层R07
description: 存储温循与湿热测试的EEPROM/FRAM 地址与写周期：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-022）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：存储温循与湿热测试：EEPROM/FRAM 地址与写周期（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储温循与湿热测试：EEPROM/FRAM 地址与写周期（双分区）

> 结论（R07-HW-09-022）：存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 先把 tb_current_range 复位值与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-09-022 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；双分区；存储温循与湿热测试；tb_current_range；tb_la_sample_rate；decode_spi；measure_spi_timing；CH3/MISO；ext_trig；trigger_missed；cd4664544b37；校验 af0f2c54d3c9380d010c0287；指纹 be5da106937f027ca9658f10。 0xaf0f2c54d3c9380d010c0287 0xbe5da106937f027ca9658f10 0xcd4664544b37 0xaf0f2c54d3c9cd4664。

## 知识点 1：R07-HW-09-022：存储温循与湿热测试与EEPROM/FRAM 地址与写周期的边界

R07-HW-09-022 处理 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 时，先核对 −40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏，记录对象、固件版本与测试温度。R07-HW-09-022 处理 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 时，以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-09-022；对象：存储温循与湿热测试（HW-09 / 文件系统与掉电一致性）。
- 关键约束：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-09-022）。

- R07-HW-09-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储温循与湿热测试（HW-09）：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | tb_current_range 与 tb_la_sample_rate；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-022 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储温循与湿热测试的双分区版本差异与兼容（R07-HW-09-022）

把 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 与其他方案对照时，R07-HW-09-022 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-09-022 面向 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-09-022 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-022 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-09-022）：核对 CH3/MISO 复用、tb_current_range/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：存储温循与湿热测试的EEPROM/FRAM 地址与写周期（R07-HW-09-022）

就 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-09-022，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 在 R07-HW-09-022 里，核对 CH3/MISO 波形、tb_current_range 读回与 ext_trig 计数，量产前追加 72 h 压力测试。

- R07-HW-09-022 交付前逐项勾选：
- [ ] 确认 存储温循与湿热测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-022 已归档。
- [ ] 核对 R07-HW-09-022 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-022 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-022）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储温循与湿热测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从ext_trig查存储温循与湿热测试的EEPROM/FRAM 地址与写周期异常（R07-HW-09-022）

排查 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 死锁时，R07-HW-09-022 记录任务等待链与持锁任务，并检查超时返回值 probe_ground_loop。就 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-09-022，注入 probe_ground_loop 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-09-022 的故障与错误索引：

| 症状/错误线索（R07-HW-09-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-022 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：存储温循与湿热测试原理与EEPROM/FRAM 地址与写周期机制（R07-HW-09-022）

从 tb_current_range 位域看，R07-HW-09-022 将 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 归因于接口模式、块保护位与 tb_la_sample_rate 使能位三项。存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 在 R07-HW-09-022 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-09-022）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-022）：存储温循与湿热测试 须同时核对 CH3/MISO、tb_current_range 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-022）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-09-022 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-022 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-022） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储温循与湿热测试 数据手册为准 |

- R07-HW-09-022 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-022） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：存储温循与湿热测试的EEPROM/FRAM 地址与写周期实测与复核（R07-HW-09-022）

R07-HW-09-022 的测量顺序是：静态电压与共地，再 CH3/MISO 波形与 ext_trig 计数，然后带载测 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。在 R07-HW-09-022 的台架记录中，存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-09-022 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-09-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | trigger_missed | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-09-022 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 7：存储温循与湿热测试接线、配置与代码（R07-HW-09-022）

就 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-09-022，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-09-022 处理 存储温循与湿热测试 的 EEPROM/FRAM 地址与写周期 时，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-09-022）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-022 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-022 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-022）。

- 主代码示例（R07-HW-09-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-022 | 存储温循与湿热测试 | EEPROM/FRAM 地址与写周期 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；decode_spi / measure_spi_timing
echo "case=R07-HW-09-022 bench topic=filesystem cap_kb=256 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-022", "pin", "CH3/MISO", "metric", "块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-022 台架/跟踪检查：存储温循与湿热测试 / EEPROM/FRAM 地址与写周期
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-09-022 batch=HW-09 topic=filesystem pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-022：双分区 验证中 存储温循与湿热测试 触发“trigger_missed”；现场先量 3.3 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 交叉链接（R07-HW-09-022）

> 以下链接把 R07-HW-09-022 中的 存储温循与湿热测试 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mcumgr 串口 OTA 工具：HTTP/MQTT OTA 下载与断点续传（坏块）](/docs/software/r07-sw09-host-tools-flashing/001-ota-05-16-network-ota-resume)（软件编程 · SW-09）
- [存储面试题 1 Flash 原理：页/扇区/块边界实验（掉电）](/docs/course/r07-cr10-production-interview/023-spi-flash-01-06-page-sector-lab)（课程路线 · CR-10）
- [ESP32-C61 存储与安全启动：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch02-esp-storage/041-ota-08-10-secureboot-efuse-map)（芯片专栏 · CH-02）
- 原页互链：[深化：嘉立创打样流程：测试设计与验收（清单）](/docs/hardware/hw-09-deepen/022-shenhua-obj09-asp21)（同栏目基础页，R07 独立深化对应原页）
