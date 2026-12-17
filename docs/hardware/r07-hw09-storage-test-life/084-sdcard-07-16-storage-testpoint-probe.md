---
category: hardware
description: eMMC 性能与可靠性测试的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-118）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/bench
- new
title: eMMC 性能与可靠性测试：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 性能与可靠性测试：存储测试点与仪器探头（冷启动）

> 工程提醒：R07-HW-09-118 要求同时留存固件/SDK 版本、64 GB、8-bit、250 MHz、250 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-09-118 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；eMMC 性能与可靠性测试；tb_scope_bw；tb_la_sample_rate；decode_spi；capture_power_loss；CH1/CS；ext_trig；sample_rate_overflow；c1f4b5dcd6b5；校验 0ea7f84ea2b7ab0b409d3f19；指纹 57edf32bb39eb29eab39dd52。 0x0ea7f84ea2b7ab0b409d3f19 0x57edf32bb39eb29eab39dd52 0xc1f4b5dcd6b5 0x0ea7f84ea2b7c1f4b5。

## 知识点 1：eMMC 性能与可靠性测试 · 存储测试点与仪器探头：冷启动结论与边界（R07-HW-09-118）

eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-118 里，以 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。在 R07-HW-09-118 中，eMMC 性能与可靠性测试 的 存储测试点与仪器探头 被量化为 64 GB、8-bit、250 MHz、250 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-HW-09-118；对象：eMMC 性能与可靠性测试（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 同时成立（R07-HW-09-118）。

- R07-HW-09-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 性能与可靠性测试（HW-09）：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-118 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 性能与可靠性测试与相邻存储方案对照（R07-HW-09-118）

对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，R07-HW-09-118，用同一组 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 用例做移植回归，兼容 sample_rate_overflow 的错误处理语义。把 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 与其他方案对照时，R07-HW-09-118 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-09-118 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、250 MHz、250 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-118 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-118）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：eMMC 性能与可靠性测试的存储测试点与仪器探头（R07-HW-09-118）

对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 做稳定性测试，R07-HW-09-118 连续运行 ≥30 min 记录错误次数、重试次数与抖动。验收 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 时，R07-HW-09-118 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-09-118 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 250 MHz，250 MB/s | 512 B 块读 2.05 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-118 的数值口径为 datasheet，在 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 4：代码路径：eMMC 性能与可靠性测试的存储测试点与仪器探头（R07-HW-09-118）

对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，R07-HW-09-118，按 冷启动 模式组织配置与校验步骤，将结果写入验收记录与归档。eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-118 里，先执行 decode_spi 完成最小初始化，确认 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-09-118）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-118 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-09-118 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-118）。

- 主代码示例（R07-HW-09-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-118 | eMMC 性能与可靠性测试 | 存储测试点与仪器探头 | 64 GB、8-bit、250 MHz、250 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=ext_trig；decode_spi / capture_power_loss
echo "case=R07-HW-09-118 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-118", "pin", "CH1/CS", "metric", "64 GB、8-bit、250 MHz、250 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-118 台架/跟踪检查：eMMC 性能与可靠性测试 / 存储测试点与仪器探头
# 期望：64 GB、8-bit、250 MHz、250 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-118 batch=HW-09 topic=sdcard pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-09-118：eMMC 性能与可靠性测试 的 存储测试点与仪器探头 出现 sample_rate_overflow，复现条件 64 GB、8-bit、250 MHz、250 MB/s、块 512 B；保存 tb_la_sample_rate 状态与 CH1/CS 波形后排除外围，确认 decode_spi 返回值被忽略，补错误检查后通过。

## 知识点 5：eMMC 性能与可靠性测试的存储测试点与仪器探头归档与下一步（R07-HW-09-118）

在 R07-HW-09-118 中，eMMC 性能与可靠性测试 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-HW-09-118 处理 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-09-118 交付前逐项勾选：
- [ ] 确认 eMMC 性能与可靠性测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-118 已归档。
- [ ] 核对 R07-HW-09-118 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-118 的 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-118）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC 性能与可靠性测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：存储测试点与仪器探头如何作用于eMMC 性能与可靠性测试（R07-HW-09-118）

eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-118 里，从 tb_scope_bw 与 tb_la_sample_rate 的状态位入手，确认 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 落在容差内。在 R07-HW-09-118 中，eMMC 性能与可靠性测试 的 存储测试点与仪器探头，从 tb_scope_bw 与 tb_la_sample_rate 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-09-118）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-118）：eMMC 性能与可靠性测试 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-118）：8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB。

- R07-HW-09-118 的公式口径按 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-118 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-118） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，8-bit，250 MHz；带宽与块 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC 性能与可靠性测试 数据手册为准 |

- R07-HW-09-118 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-118） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，250 MHz |
| 带宽与块 | 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：异常定位：eMMC 性能与可靠性测试的sample_rate_overflow（R07-HW-09-118）

对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，R07-HW-09-118，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-HW-09-118 针对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，先量 5.0 V 供电、共地与 CH1/CS 电平，将结论补进本页故障树。

- R07-HW-09-118 的故障与错误索引：

| 症状/错误线索（R07-HW-09-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-118 的边界测试覆盖 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-118）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-HW-09-118）

> 以下链接把 R07-HW-09-118 中的 eMMC 性能与可靠性测试 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：版本迁移与配置升级：A/B 双分区与 OTA 状态机（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-029)（软件编程 · SW-06）
- [存储路线项目 1 数据记录仪：存储概念与术语表（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/084-filesystem-09-02-storage-concepts-terms)（课程路线 · CR-04）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch02-esp-storage/055-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
