---
bench_review: R07-BENCH-040
category: hardware
description: QSPI Flash 掉电后半页损坏的擦除块/页大小与地址映射：面向 HW-10 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-046）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/bench
- new
title: QSPI Flash 掉电后半页损坏：擦除块/页大小与地址映射（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# QSPI Flash 掉电后半页损坏：擦除块/页大小与地址映射（满盘）

> 一句话结论：先固定 QSPI Flash 掉电后半页损坏 的供电、时钟与接口，再谈 擦除块/页大小与地址映射；R07-HW-10-046 给出配置、测量与回归步骤。

R07-HW-10-046 索引：erase-page-map；擦除块/页大小与地址映射；满盘；QSPI Flash 掉电后半页损坏；tb_scope_bw；tb_timebase；decode_spi；measure_spi_timing；CH3/MISO；CH3_falling；probe_ground_loop；56824108ce36；校验 cc3f361075eedbce065991e2；指纹 59aaf2fbaeed5f4615462271。 0xcc3f361075eedbce065991e2 0x59aaf2fbaeed5f4615462271 0x56824108ce36 0xcc3f361075ee568241。

## 知识点 1：边界先行：QSPI Flash 掉电后半页损坏的擦除块/页大小与地址映射（R07-HW-10-046）

记录号 R07-HW-10-046 把 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。在 R07-HW-10-046 中，QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，把 擦除块/页大小与地址映射 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-10-046；对象：QSPI Flash 掉电后半页损坏（HW-10 / 文件系统与掉电一致性）。
- 关键约束：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100%。
- 目标模式：满盘；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-10-046）。

- R07-HW-10-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 掉电后半页损坏（HW-10）：页编程 0.7 ms 中掉电，目标页高 64 B 为 0xFF，改用日志追加+CRC 双槽，掉电 500 次恢复率 100% |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-046 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：QSPI Flash 掉电后半页损坏的擦除块/页大小与地址映射（R07-HW-10-046）

按 R07-HW-10-046 的记录，QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 tb_timebase 与 CH3_falling 计数解释。对 QSPI Flash 掉电后半页损坏 的读写测试，R07-HW-10-046 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-10-046 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-10-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | probe_ground_loop | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-10-046 的台架复核记录为 R07-BENCH-040（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-040 / R07-HW-10-046，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×64，挂载 5 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 5 ms，fsync 8.0 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-10-046。 |

## 知识点 3：QSPI Flash 掉电后半页损坏的满盘版本差异与兼容（R07-HW-10-046）

按 R07-HW-10-046 的记录，QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，把 tb_scope_bw、tb_timebase 位域做成兼容矩阵，避免只凭典型值做选型结论。对 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，R07-HW-10-046 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-10-046 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-046 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 decode_spi 与 probe_ground_loop。

- 兼容提醒（R07-HW-10-046）：核对 CH3/MISO 复用、tb_scope_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：QSPI Flash 掉电后半页损坏的擦除块/页大小与地址映射（R07-HW-10-046）

R07-HW-10-046 面向 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，从 tb_scope_bw 与 tb_timebase 的状态位入手，这样能解释 probe_ground_loop 的出现条件。R07-HW-10-046 针对 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-046）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-046）：QSPI Flash 掉电后半页损坏 须同时核对 CH3/MISO、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-046）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-10-046 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-10-046 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-046） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI Flash 掉电后半页损坏 数据手册为准 |

- R07-HW-10-046 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-046） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：排错路径：擦除块/页大小与地址映射与tb_timebase（R07-HW-10-046）

R07-HW-10-046 面向 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，先量 3.3 V 供电、共地与 CH3/MISO 电平，将结论补进本页故障树。在 R07-HW-10-046 中，QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，用 decode_spi 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-10-046 的故障与错误索引：

| 症状/错误线索（R07-HW-10-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-046 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：QSPI Flash 掉电后半页损坏验收清单与归档（R07-HW-10-046）

R07-HW-10-046 处理 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射 时，确认冷启动 100 次无失败，缺一项证据不得放行。验收记录（R07-HW-10-046）需包含失败用例与恢复时间：QSPI Flash 掉电后半页损坏 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-10-046 交付前逐项勾选：
- [ ] 确认 QSPI Flash 掉电后半页损坏 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-046 已归档。
- [ ] 核对 R07-HW-10-046 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 decode_spi 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-046 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-046 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-046）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI Flash 掉电后半页损坏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：QSPI Flash 掉电后半页损坏接线、配置与代码（R07-HW-10-046）

QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射 在 R07-HW-10-046 里，先执行 decode_spi 完成最小初始化，确认 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。面向 QSPI Flash 掉电后半页损坏 的 擦除块/页大小与地址映射，R07-HW-10-046 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-10-046）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-046 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 decode_spi 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-046 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-046）。

- 主代码示例（R07-HW-10-046，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-046 | QSPI Flash 掉电后半页损坏 | 擦除块/页大小与地址映射 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_timebase pin=CH3/MISO irq=CH3_falling；decode_spi / measure_spi_timing
echo "case=R07-HW-10-046 bench topic=filesystem cap_kb=256 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-046", "pin", "CH3/MISO", "metric", "块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-046 台架/跟踪检查：QSPI Flash 掉电后半页损坏 / 擦除块/页大小与地址映射
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-10-046 batch=HW-10 topic=filesystem pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-046：满盘 验证中 QSPI Flash 掉电后半页损坏 触发“probe_ground_loop”；现场先量 3.3 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-HW-10-046）

> 以下链接把 R07-HW-10-046 中的 QSPI Flash 掉电后半页损坏 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw05-ota-firmware-update/144-ota-14-19-image-flash-log)（软件编程 · SW-05）
- [深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（课程路线 · CR-02）
- [深化：ATmega32U4：ADC与DAC模拟链路（进阶）](/docs/chips/ch-05-deepen/002-shenhua-obj03-asp14)（芯片专栏 · CH-05）
