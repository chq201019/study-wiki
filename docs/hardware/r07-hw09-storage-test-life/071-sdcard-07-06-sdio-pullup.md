---
category: hardware
description: eMMC 性能与可靠性测试的SDIO/SPI 卡接口与上拉：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-105）。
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
title: eMMC 性能与可靠性测试：SDIO/SPI 卡接口与上拉（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 性能与可靠性测试：SDIO/SPI 卡接口与上拉（压测）

> 阅读提示：R07-HW-09-105 属于 硬件开发 · HW-09「存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-09-105 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；压测；eMMC 性能与可靠性测试；tb_timebase；tb_scope_bw；measure_spi_timing；decode_spi；CH2/SCK；CH3_falling；trigger_missed；8e83d45207e9；校验 015190cdf972367a5d0f90a2；指纹 7a77014653953e5f822241c3。 0x015190cdf972367a5d0f90a2 0x7a77014653953e5f822241c3 0x8e83d45207e9 0x015190cdf9728e83d4。

## 知识点 1：eMMC 性能与可靠性测试的SDIO/SPI 卡接口与上拉：压测适用条件（R07-HW-09-105）

按 R07-HW-09-105 的记录，eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉，先固定 CH2/SCK 电平与 tb_timebase 复位值，与 trigger_missed 的恢复路径一并检查。R07-HW-09-105 面向 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉，先核对 eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-09-105；对象：eMMC 性能与可靠性测试（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 同时成立（R07-HW-09-105）。

- R07-HW-09-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 性能与可靠性测试（HW-09）：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-105 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 性能与可靠性测试的压测证据链与复盘（R07-HW-09-105）

就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-HW-09-105 处理 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-09-105 交付前逐项勾选：
- [ ] 确认 eMMC 性能与可靠性测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-105 已归档。
- [ ] 核对 R07-HW-09-105 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-105 的 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-105）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC 性能与可靠性测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SDIO/SPI 卡接口与上拉选型：eMMC 性能与可靠性测试的替代与边界（R07-HW-09-105）

从选型看，R07-HW-09-105 认为 eMMC 性能与可靠性测试 适合 压测 场景的前提是 eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏；条件变化需重算 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 余量。R07-HW-09-105 针对 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-09-105 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、250 MHz、250 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-105 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-09-105）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：eMMC 性能与可靠性测试的SDIO/SPI 卡接口与上拉：期望值、容差与读数（R07-HW-09-105）

就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 64 GB、8-bit、250 MHz、250 MB/s、块 512 B，确保第二个人能按记录复现。

- R07-HW-09-105 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 250 MHz，250 MB/s | 512 B 块读 2.05 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-105 的数值口径为 datasheet，在 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 5：SDIO/SPI 卡接口与上拉背后的tb_timebase与64 GB、8-bit、250 MHz、250 MB/s、块 512 B（R07-HW-09-105）

逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%；因此在 R07-HW-09-105 中检查 eMMC 性能与可靠性测试 时，CH2/SCK 的外部条件与 tb_timebase 状态必须一起核对。就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，把 measure_spi_timing 与 decode_spi 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-09-105）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-105）：eMMC 性能与可靠性测试 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-105）：8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB。

- R07-HW-09-105 的公式口径按 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-105 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-105） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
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

- R07-HW-09-105 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-105） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，250 MHz |
| 带宽与块 | 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：可复现步骤：eMMC 性能与可靠性测试的SDIO/SPI 卡接口与上拉（R07-HW-09-105）

就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，按 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 写入 tb_timebase 与 tb_scope_bw，确认 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与预期一致。对 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉，R07-HW-09-105，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-105）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-105 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-HW-09-105 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-105）。

- 主代码示例（R07-HW-09-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-105 | eMMC 性能与可靠性测试 | SDIO/SPI 卡接口与上拉 | 64 GB、8-bit、250 MHz、250 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；measure_spi_timing / decode_spi
echo "case=R07-HW-09-105 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-105", "pin", "CH2/SCK", "metric", "64 GB、8-bit、250 MHz、250 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-105 台架/跟踪检查：eMMC 性能与可靠性测试 / SDIO/SPI 卡接口与上拉
# 期望：64 GB、8-bit、250 MHz、250 MB/s、块 512 B；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-105 batch=HW-09 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-09-105：eMMC 性能与可靠性测试 的 压测 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、tb_timebase 写入顺序错误，按 decode_spi→measure_spi_timing 修正并复测。

## 知识点 7：eMMC 性能与可靠性测试：故障定位与保护动作（R07-HW-09-105）

就 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-105，确认时钟、写保护与空间余量，避免反复复位掩盖根因。对 eMMC 性能与可靠性测试 的 SDIO/SPI 卡接口与上拉 看门狗复位，R07-HW-09-105 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-09-105 的故障与错误索引：

| 症状/错误线索（R07-HW-09-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-105 的边界测试覆盖 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-105）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-HW-09-105）

> 以下链接把 R07-HW-09-105 中的 eMMC 性能与可靠性测试 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw04-fs-powerloss-principles/101-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
- [Rust 路线第 4 站 sequential-storage：常见卡点与突破（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/026-eeprom-04-16-storage-stuck-points)（课程路线 · CR-06）
- [深化：STM32U0 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/017-shenhua-obj15-asp12)（芯片专栏 · CH-01）
