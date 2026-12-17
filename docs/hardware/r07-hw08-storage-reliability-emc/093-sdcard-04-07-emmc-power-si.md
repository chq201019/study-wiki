---
category: hardware
description: eMMC HS400 信号完整性与眼图的eMMC 供电去耦与信号完整性：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-130）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/emc
- emc
- platform/bench
- new
title: eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（清单）

> 一句话结论：先固定 eMMC HS400 信号完整性与眼图 的供电、时钟与接口，再谈 eMMC 供电去耦与信号完整性；R07-HW-08-130 给出配置、测量与回归步骤。

R07-HW-08-130 索引：emmc-power-si；eMMC 供电去耦与信号完整性；清单；eMMC HS400 信号完整性与眼图；tb_current_range；tb_scope_bw；measure_spi_timing；decode_spi；CH3/MISO；CH1_rising；trigger_missed；38c5a8e57ded；校验 c9781db255b742f8d7a60089；指纹 b2379ea5f2e39706f3b4931a。 0xc9781db255b742f8d7a60089 0xb2379ea5f2e39706f3b4931a 0x38c5a8e57ded 0xc9781db255b738c5a8。

## 知识点 1：eMMC HS400 信号完整性与眼图：清单场景下的eMMC 供电去耦与信号完整性结论（R07-HW-08-130）

就 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 而言，R07-HW-08-130，把 eMMC 供电去耦与信号完整性 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。在 R07-HW-08-130 中，eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 被量化为 8 GB、8-bit、200 MHz、288 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-HW-08-130；对象：eMMC HS400 信号完整性与眼图（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：200 MHz DDR，CLK 与 DS 等长 ±2 mm，走线 50 Ω，串阻 22 Ω，眼图眼高 300 mV、眼宽 1.2 ns，BER＜1e-12。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 同时成立（R07-HW-08-130）。

- R07-HW-08-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC HS400 信号完整性与眼图（HW-08）：200 MHz DDR，CLK 与 DS 等长 ±2 mm，走线 50 Ω，串阻 22 Ω，眼图眼高 300 mV、眼宽 1.2 ns，BER＜1e-12 |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-08-130 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的eMMC HS400 信号完整性与眼图（R07-HW-08-130）

R07-HW-08-130 处理 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 8 GB、8-bit、200 MHz、288 MB/s、块 512 B，误差超过 2% 时按故障树复测。eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 在 R07-HW-08-130 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-08-130 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，288 MB/s | 512 B 块读 1.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-130 的数值口径为 datasheet，在 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 3：eMMC HS400 信号完整性与眼图的eMMC 供电去耦与信号完整性边界与恢复（R07-HW-08-130）

当 eMMC HS400 信号完整性与眼图 读数跳动或挂载失败，R07-HW-08-130 优先检查去耦与地回流，再核对 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 是否越界。按 R07-HW-08-130 的记录，eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，先量 3.3 V 供电、共地与 CH3/MISO 电平，记录恢复时间与损失数据范围。

- R07-HW-08-130 的故障与错误索引：

| 症状/错误线索（R07-HW-08-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-130 的边界测试覆盖 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-130）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：eMMC HS400 信号完整性与眼图与相邻存储方案对照（R07-HW-08-130）

若把 eMMC HS400 信号完整性与眼图 迁移到其他平台，R07-HW-08-130 要求复用同一组 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 用例，比较 CH3/MISO 时序与 trigger_missed 处理差异。与裸机轮询方案相比，R07-HW-08-130 指出 eMMC HS400 信号完整性与眼图 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-08-130 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、8-bit、200 MHz、288 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-130 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-08-130）：核对 CH3/MISO 复用、tb_current_range/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：eMMC HS400 信号完整性与眼图的eMMC 供电去耦与信号完整性（R07-HW-08-130）

就 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 而言，R07-HW-08-130，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 做复盘，R07-HW-08-130 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-08-130 交付前逐项勾选：
- [ ] 确认 eMMC HS400 信号完整性与眼图 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-08-130 已归档。
- [ ] 核对 R07-HW-08-130 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-130 的 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、288 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-08-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-130）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；寄存器、引脚、存储参数均为面向 eMMC HS400 信号完整性与眼图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：eMMC 供电去耦与信号完整性如何作用于eMMC HS400 信号完整性与眼图（R07-HW-08-130）

R07-HW-08-130 处理 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 时，结合 8-bit@200 MHz、288 MB/s、块 512 B 理解介质行为，这样能解释 trigger_missed 的出现条件。就 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 而言，R07-HW-08-130，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-08-130）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-08-130）：eMMC HS400 信号完整性与眼图 须同时核对 CH3/MISO、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-08-130）：8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 8 GB。

- R07-HW-08-130 的公式口径按 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-130 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-130） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 8 GB，8-bit DDR，200 MHz；带宽与块 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC HS400 信号完整性与眼图 数据手册为准 |

- R07-HW-08-130 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-08-130） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit DDR，200 MHz |
| 带宽与块 | 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：eMMC HS400 信号完整性与眼图的清单实现与代码（R07-HW-08-130）

代码按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 的 measure_spi_timing 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-08-130）。就 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 而言，R07-HW-08-130，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-130）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-08-130 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 8 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-08-130 记录 8 GB、8-bit、200 MHz、288 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-130）。

- 主代码示例（R07-HW-08-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-08-130 | eMMC HS400 信号完整性与眼图 | eMMC 供电去耦与信号完整性 | 8 GB、8-bit、200 MHz、288 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH3/MISO irq=CH1_rising；measure_spi_timing / decode_spi
echo "case=R07-HW-08-130 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-08-130", "pin", "CH3/MISO", "metric", "8 GB、8-bit、200 MHz、288 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-08-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-130 台架/跟踪检查：eMMC HS400 信号完整性与眼图 / eMMC 供电去耦与信号完整性
# 期望：8 GB、8-bit、200 MHz、288 MB/s、块 512 B；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-130 batch=HW-08 topic=sdcard pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-08-130：eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 出现 trigger_missed，复现条件 8 GB、8-bit、200 MHz、288 MB/s、块 512 B；保存 tb_scope_bw 状态与 CH3/MISO 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-08-130）

> 以下链接把 R07-HW-08-130 中的 eMMC HS400 信号完整性与眼图 与 eMMC 供电去耦与信号完整性 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [保留块与双副本元数据：二进制格式与序列化落盘（回滚）](/docs/software/r07-sw04-fs-powerloss-principles/145-filesystem-10-02-binary-format-persist)（软件编程 · SW-04）
- [Rust 路线第 6 站 OTA 状态机：页/扇区/块边界实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/071-ota-06-06-page-sector-lab)（课程路线 · CR-06）
- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/011-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
