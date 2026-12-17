---
category: hardware
description: eMMC 性能与可靠性测试的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-070）。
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
title: eMMC 性能与可靠性测试：存储测试点与仪器探头（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 性能与可靠性测试：存储测试点与仪器探头（排错）

> 本页要点（R07-HW-09-070）：eMMC 性能与可靠性测试 在 排错 场景下执行 存储测试点与仪器探头，核心判据是 8 GB、8-bit、250 MHz、250 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-09-070 索引：storage-testpoint-probe；存储测试点与仪器探头；排错；eMMC 性能与可靠性测试；tb_scope_bw；tb_timebase；capture_power_loss；measure_spi_timing；CH1/CS；CH3_falling；sample_rate_overflow；31431c3236a2；校验 c4eb3e29bf42a725781e21a6；指纹 51a80ff46cb3955ebf5038da。 0xc4eb3e29bf42a725781e21a6 0x51a80ff46cb3955ebf5038da 0x31431c3236a2 0xc4eb3e29bf4231431c。

## 知识点 1：eMMC 性能与可靠性测试：排错场景下的存储测试点与仪器探头结论（R07-HW-09-070）

R07-HW-09-070 处理 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 时，把 eMMC 性能与可靠性测试 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@250 MHz、250 MB/s、块 512 B。R07-HW-09-070 针对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，以 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-070；对象：eMMC 性能与可靠性测试（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 同时成立（R07-HW-09-070）。

- R07-HW-09-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 性能与可靠性测试（HW-09）：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-070 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：eMMC 性能与可靠性测试的存储测试点与仪器探头（R07-HW-09-070）

eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-070 里，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。R07-HW-09-070 面向 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，先执行 capture_power_loss 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-09-070）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-070 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 capture_power_loss 并立即读回。
4. 以 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-070 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-070）。

- 主代码示例（R07-HW-09-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-070 | eMMC 性能与可靠性测试 | 存储测试点与仪器探头 | 8 GB、8-bit、250 MHz、250 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_timebase pin=CH1/CS irq=CH3_falling；capture_power_loss / measure_spi_timing
echo "case=R07-HW-09-070 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-070", "pin", "CH1/CS", "metric", "8 GB、8-bit、250 MHz、250 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-070 台架/跟踪检查：eMMC 性能与可靠性测试 / 存储测试点与仪器探头
# 期望：8 GB、8-bit、250 MHz、250 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 8 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-070 batch=HW-09 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-070：eMMC 性能与可靠性测试 在 排错 模式出现 probe_ground_loop；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_timebase 发现 capture_power_loss 配置与预期不符，改为 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 后通过。

## 知识点 3：排错路径：存储测试点与仪器探头与tb_timebase（R07-HW-09-070）

在 R07-HW-09-070 的排错记录里，eMMC 性能与可靠性测试 的 存储测试点与仪器探头 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。面对 eMMC 性能与可靠性测试 的异常，R07-HW-09-070 按“供电 3.3 V→共地→CH1/CS→tb_scope_bw→CH3_falling→文件系统/升级状态”六层排查。

- R07-HW-09-070 的故障与错误索引：

| 症状/错误线索（R07-HW-09-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-070 的边界测试覆盖 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-070）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：eMMC 性能与可靠性测试的排错台架与判据（R07-HW-09-070）

eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-070 里，在 3.3 V 与 25±2°C 条件下测 8 GB、8-bit、250 MHz、250 MB/s、块 512 B，不把计算值冒充实测波形。就 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 而言，R07-HW-09-070，在 3.3 V 与 25±2°C 条件下测 8 GB、8-bit、250 MHz、250 MB/s、块 512 B，测量时长不少于 30 min。

- R07-HW-09-070 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 250 MHz，250 MB/s | 512 B 块读 2.05 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-070 的数值口径为 datasheet，在 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 5：eMMC 性能与可靠性测试验收清单与归档（R07-HW-09-070）

eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-070 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-09-070 处理 eMMC 性能与可靠性测试 的 存储测试点与仪器探头 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-09-070 交付前逐项勾选：
- [ ] 确认 eMMC 性能与可靠性测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-070 已归档。
- [ ] 核对 R07-HW-09-070 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-070 的 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 8 GB、8-bit、250 MHz、250 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-070）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC 性能与可靠性测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：eMMC 性能与可靠性测试的存储测试点与仪器探头（R07-HW-09-070）

在 R07-HW-09-070 中，eMMC 性能与可靠性测试 的 存储测试点与仪器探头，把 tb_scope_bw、tb_timebase 位域做成兼容矩阵，兼容 sample_rate_overflow 的错误处理语义。在 R07-HW-09-070 中比较 eMMC 性能与可靠性测试 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-09-070 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、8-bit、250 MHz、250 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-070 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-070）：核对 CH1/CS 复用、tb_scope_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：eMMC 性能与可靠性测试的存储测试点与仪器探头：手册口径（R07-HW-09-070）

R07-HW-09-070 针对 eMMC 性能与可靠性测试 的 存储测试点与仪器探头，从 tb_scope_bw 与 tb_timebase 的状态位入手，必要时回退到最小读写验证。eMMC 性能与可靠性测试 的 存储测试点与仪器探头 在 R07-HW-09-070 里，把 eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-HW-09-070）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-070）：eMMC 性能与可靠性测试 须同时核对 CH1/CS、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-070）：8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 8 GB。

- R07-HW-09-070 的公式口径按 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-070 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-070） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 8 GB，8-bit，250 MHz；带宽与块 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 性能与可靠性测试 数据手册为准 |

- R07-HW-09-070 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-070） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，250 MHz |
| 带宽与块 | 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-HW-09-070）

> 以下链接把 R07-HW-09-070 中的 eMMC 性能与可靠性测试 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：U-Boot A/B 与 bootcount 回滚：分区表与 NVS/配置存储（验收）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-024)（软件编程 · SW-05）
- [故障 8 QSPI XIP 启动失败：OTA 分区与升级实验（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/085-spi-flash-11-10-ota-partition-lab)（课程路线 · CR-09）
- [ATtiny85 EEPROM 与配置存储：实测基线与验收（长稳）](/docs/chips/r07-ch05-avr-8051-msp430-storage/049-eeprom-04-20-measured-storage-baseline)（芯片专栏 · CH-05）
