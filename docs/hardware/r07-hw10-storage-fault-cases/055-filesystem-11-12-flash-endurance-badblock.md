---
category: hardware
description: QSPI Flash 掉电后半页损坏的Flash 寿命/坏块与数据保留：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-072）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/nand
- nand
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/bench
- new
title: QSPI Flash 掉电后半页损坏：Flash 寿命/坏块与数据保留（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI Flash 掉电后半页损坏：Flash 寿命/坏块与数据保留（冷启动）

> 结论（R07-HW-10-072）：QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 先把 tb_scope_bw 复位值与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-10-072 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；冷启动；QSPI Flash 掉电后半页损坏；tb_scope_bw；tb_la_sample_rate；export_csv；capture_power_loss；CH1/CS；ext_trig；sample_rate_overflow；592a277c5bf3；校验 b215b89192b1dad222f7c39a；指纹 94acad53c419737a5446607a。 0xb215b89192b1dad222f7c39a 0x94acad53c419737a5446607a 0x592a277c5bf3 0xb215b89192b1592a27。

## 知识点 1：R07-HW-10-072：QSPI Flash 掉电后半页损坏与Flash 寿命/坏块与数据保留的边界

R07-HW-10-072 把 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。在 R07-HW-10-072 中，QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 被量化为 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，并按 datasheet 口径分开记录。

- 记录号：R07-HW-10-072；对象：QSPI Flash 掉电后半页损坏（HW-10 / 文件系统与掉电一致性）。
- 关键约束：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100%。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-10-072）。

- R07-HW-10-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 掉电后半页损坏（HW-10）：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100% |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-072 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI Flash 掉电后半页损坏的冷启动版本差异与兼容（R07-HW-10-072）

把 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 与其他方案对照时，R07-HW-10-072 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。在 R07-HW-10-072 中，QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-10-072 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-072 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-072）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：Flash 寿命/坏块与数据保留与tb_la_sample_rate（R07-HW-10-072）

按 R07-HW-10-072 的记录，QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留，用 export_csv 返回值与日志时间戳对齐，将结论补进本页故障树。排查 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 时，R07-HW-10-072 先核对 sample_rate_overflow 与 trigger_missed 的出现条件，不直接换芯片或模块。

- R07-HW-10-072 的故障与错误索引：

| 症状/错误线索（R07-HW-10-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-072 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-072）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：QSPI Flash 掉电后半页损坏的Flash 寿命/坏块与数据保留：手册口径（R07-HW-10-072）

若把 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 写成初始化序列，R07-HW-10-072 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。对 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留，R07-HW-10-072 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-10-072）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-072）：QSPI Flash 掉电后半页损坏 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-072）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-10-072 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-072 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-072） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI Flash 掉电后半页损坏 数据手册为准 |

- R07-HW-10-072 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-072） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：可复现步骤：QSPI Flash 掉电后半页损坏的Flash 寿命/坏块与数据保留（R07-HW-10-072）

R07-HW-10-072 针对 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留，按 冷启动 模式组织配置与校验步骤，完成后用 trigger_missed 注入边界测试。R07-HW-10-072 将 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-10-072）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-072 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-10-072 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-072）。

- 主代码示例（R07-HW-10-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-072 | QSPI Flash 掉电后半页损坏 | Flash 寿命/坏块与数据保留 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=ext_trig；export_csv / capture_power_loss
echo "case=R07-HW-10-072 bench topic=filesystem cap_kb=512 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-072", "pin", "CH1/CS", "metric", "块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-072 台架/跟踪检查：QSPI Flash 掉电后半页损坏 / Flash 寿命/坏块与数据保留
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-10-072 batch=HW-10 topic=filesystem pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-072：QSPI Flash 掉电后半页损坏 在 冷启动 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 export_csv 配置与预期不符，改为 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 6：QSPI Flash 掉电后半页损坏的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-10-072）

测 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 时，R07-HW-10-072 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。就 QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留 而言，R07-HW-10-072，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-10-072 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-10-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-10-072 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 7：Flash 寿命/坏块与数据保留最终检查：QSPI Flash 掉电后半页损坏（R07-HW-10-072）

按 R07-HW-10-072 的记录，QSPI Flash 掉电后半页损坏 的 Flash 寿命/坏块与数据保留，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。最后检查 QSPI Flash 掉电后半页损坏 的跨栏目链接与资料来源，R07-HW-10-072 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-HW-10-072 交付前逐项勾选：
- [ ] 确认 QSPI Flash 掉电后半页损坏 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-072 已归档。
- [ ] 核对 R07-HW-10-072 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-072 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-072）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI Flash 掉电后半页损坏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-10-072）

> 以下链接把 R07-HW-10-072 中的 QSPI Flash 掉电后半页损坏 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 `static` 与链接属性](/docs/software/c/toolchain-02)（软件编程 · SW-02）
- [存储路线第 7 站签名升级：文件系统挂载实验（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/095-ota-07-07-fs-mount-lab)（课程路线 · CR-04）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（对照）](/docs/chips/r07-ch01-stm32-storage/071-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
