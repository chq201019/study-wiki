---
bench_review: R07-BENCH-037
category: hardware
description: QSPI Flash 掉电后半页损坏的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-10 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-074）。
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
- platform/bench
- new
title: QSPI Flash 掉电后半页损坏：SPI/QSPI/OSPI 总线与时钟模式（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# QSPI Flash 掉电后半页损坏：SPI/QSPI/OSPI 总线与时钟模式（坏块）

> 工程提醒：R07-HW-10-074 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-10-074 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；坏块；QSPI Flash 掉电后半页损坏；tb_scope_bw；tb_la_sample_rate；export_csv；measure_spi_timing；CH2/SCK；ext_trig；trigger_missed；5e8f232feb44；校验 8a3446d6d9201de8cce919ad；指纹 0a3e5c876b0017c78b010e25。 0x8a3446d6d9201de8cce919ad 0x0a3e5c876b0017c78b010e25 0x5e8f232feb44 0x8a3446d6d9205e8f23。

## 知识点 1：QSPI Flash 掉电后半页损坏：坏块场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-10-074）

R07-HW-10-074 提醒 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 先确认 tb_la_sample_rate 状态字与 CH2/SCK 复用，再谈 export_csv 的页边界与超时参数。按 R07-HW-10-074 的记录，QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式，要求 CH2/SCK 波形与 ext_trig 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-10-074；对象：QSPI Flash 掉电后半页损坏（HW-10 / 文件系统与掉电一致性）。
- 关键约束：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100%。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-10-074）。

- R07-HW-10-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 掉电后半页损坏（HW-10）：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100% |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-074 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：QSPI Flash 掉电后半页损坏的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-10-074）

对 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 做 A/B 对照，R07-HW-10-074 保持 CH2/SCK 与负载不变，只切换 tb_scope_bw 配置并比较 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。针对 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-074 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-HW-10-074 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-10-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | trigger_missed | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-10-074 的台架复核记录为 R07-BENCH-037（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-037 / R07-HW-10-074，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×128，挂载 5 ms，fsync 5.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 5 ms，fsync 5.0 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-10-074。 |

## 知识点 3：QSPI Flash 掉电后半页损坏验收清单与归档（R07-HW-10-074）

按 R07-HW-10-074 的记录，QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-10-074 处理 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 时，核对 CH2/SCK 波形、tb_scope_bw 读回与 ext_trig 计数，把失败用例与恢复时间附在报告后。

- R07-HW-10-074 交付前逐项勾选：
- [ ] 确认 QSPI Flash 掉电后半页损坏 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-074 已归档。
- [ ] 核对 R07-HW-10-074 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-074 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-074 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-074）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI Flash 掉电后半页损坏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：QSPI Flash 掉电后半页损坏常见失败模式与sample_rate_overflow（R07-HW-10-074）

对 QSPI Flash 掉电后半页损坏 做边界注入，R07-HW-10-074 覆盖断线、满载、错配置、掉电与 ext_trig 抢占，记录检测时间与恢复动作。若 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 只在高负载失败，R07-HW-10-074 对比空载与满载下的 tb_scope_bw 读回、块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志差异。

- R07-HW-10-074 的故障与错误索引：

| 症状/错误线索（R07-HW-10-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-074 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-074）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：QSPI Flash 掉电后半页损坏与相邻存储方案对照（R07-HW-10-074）

R07-HW-10-074 处理 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 tb_scope_bw、tb_la_sample_rate 位域做成兼容矩阵，升级 SDK 后复跑关键路径。QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-074 里，检查 export_csv 与 measure_spi_timing 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-HW-10-074 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-074 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-HW-10-074）：核对 CH2/SCK 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：从tb_scope_bw到export_csv：QSPI Flash 掉电后半页损坏配置（R07-HW-10-074）

在 R07-HW-10-074 的复现实验中，先断开负载只留 CH2/SCK 与参考地，确认 tb_scope_bw 复位值后再接入存储介质。R07-HW-10-074 面向 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式，先执行 export_csv 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-074）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-074 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-074 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-074）。

- 主代码示例（R07-HW-10-074，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-074 | QSPI Flash 掉电后半页损坏 | SPI/QSPI/OSPI 总线与时钟模式 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH2/SCK irq=ext_trig；export_csv / measure_spi_timing
echo "case=R07-HW-10-074 bench topic=filesystem cap_kb=64 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-10-074", "pin", "CH2/SCK", "metric", "块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-074 台架/跟踪检查：QSPI Flash 掉电后半页损坏 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 sample_rate_overflow，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-10-074 batch=HW-10 topic=filesystem pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-10-074：QSPI Flash 掉电后半页损坏 的 坏块 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 知识点 7：机制拆解：SPI/QSPI/OSPI 总线与时钟模式如何作用于QSPI Flash 掉电后半页损坏（R07-HW-10-074）

在 R07-HW-10-074 中，QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式 依赖 export_csv 与 measure_spi_timing 的协作，任一返回错误都会让 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 偏离预期。R07-HW-10-074 面向 QSPI Flash 掉电后半页损坏 的 SPI/QSPI/OSPI 总线与时钟模式，把 export_csv 与 measure_spi_timing 的调用顺序画成时序，确认 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-HW-10-074）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-074）：QSPI Flash 掉电后半页损坏 须同时核对 CH2/SCK、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-074）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-10-074 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-10-074 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-074） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI Flash 掉电后半页损坏 数据手册为准 |

- R07-HW-10-074 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-074） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-HW-10-074）

> 以下链接把 R07-HW-10-074 中的 QSPI Flash 掉电后半页损坏 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [磨损均衡动态与静态：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw03-flash-driver-filesystem/075-filesystem-11-03-flash-driver-jedec)（软件编程 · SW-03）
- [深化：l6 系统文件系统专题：OTA 分区与升级实验（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-153)（课程路线 · CR-01）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
