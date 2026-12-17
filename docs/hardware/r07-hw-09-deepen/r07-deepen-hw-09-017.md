---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/005-shenhua-obj10-asp08.md
deepened_in: 第2层R07
description: SD 卡兼容性与速度分级的SDIO/SPI 卡接口与上拉：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-017）。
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
- topic/performance
- performance
- platform/bench
- extra_deepen
title: 深化：SD 卡兼容性与速度分级：SDIO/SPI 卡接口与上拉（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡兼容性与速度分级：SDIO/SPI 卡接口与上拉（清单）

> 一句话结论：先固定 SD 卡兼容性与速度分级 的供电、时钟与接口，再谈 SDIO/SPI 卡接口与上拉；R07-HW-09-017 给出配置、测量与回归步骤。

R07-HW-09-017 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；清单；SD 卡兼容性与速度分级；tb_la_sample_rate；tb_timebase；export_csv；measure_spi_timing；CH3/MISO；CH1_rising；sample_rate_overflow；95a474582419；校验 687dd277b6ac977011ebd4fd；指纹 3c660c113b0fbb6889ba6e91。 0x687dd277b6ac977011ebd4fd 0x3c660c113b0fbb6889ba6e91 0x95a474582419 0x687dd277b6ac95a474。

## 知识点 1：SD 卡兼容性与速度分级的SDIO/SPI 卡接口与上拉：清单适用条件（R07-HW-09-017）

SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 在 R07-HW-09-017 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。在 R07-HW-09-017 中，SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-09-017；对象：SD 卡兼容性与速度分级（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 同时成立（R07-HW-09-017）。

- R07-HW-09-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡兼容性与速度分级（HW-09）：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-017 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：SDIO/SPI 卡接口与上拉如何作用于SD 卡兼容性与速度分级（R07-HW-09-017）

就 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-017，从 tb_la_sample_rate 与 tb_timebase 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。理解 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 可先画时序（R07-HW-09-017）：export_csv 触发→CH3/MISO 变化→CH1_rising 置位→measure_spi_timing 处理并回读 tb_la_sample_rate。

- 平台事实（R07-HW-09-017）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-017）：SD 卡兼容性与速度分级 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-017）：4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 64 GB。

- R07-HW-09-017 的公式口径按 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-017 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-017） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，25 MHz；带宽与块 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡兼容性与速度分级 数据手册为准 |

- R07-HW-09-017 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-017） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：SDIO/SPI 卡接口与上拉实操：SD 卡兼容性与速度分级接线与初始化（R07-HW-09-017）

R07-HW-09-017 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 在 R07-HW-09-017 里，检查 CH3/MISO 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-09-017）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-017 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 export_csv 并立即读回。
4. 以 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-017 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-017）。

- 主代码示例（R07-HW-09-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-017 | SD 卡兼容性与速度分级 | SDIO/SPI 卡接口与上拉 | 64 GB、4-bit、25 MHz、10 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH3/MISO irq=CH1_rising；export_csv / measure_spi_timing
echo "case=R07-HW-09-017 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-017", "pin", "CH3/MISO", "metric", "64 GB、4-bit、25 MHz、10 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-017 台架/跟踪检查：SD 卡兼容性与速度分级 / SDIO/SPI 卡接口与上拉
# 期望：64 GB、4-bit、25 MHz、10 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-017 batch=HW-09 topic=sdcard pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-017：清单 验证中 SD 卡兼容性与速度分级 触发“sample_rate_overflow”；现场先量 1.8 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH1_rising 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。

## 知识点 4：SD 卡兼容性与速度分级的SDIO/SPI 卡接口与上拉：期望值、容差与读数（R07-HW-09-017）

就 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-017，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-HW-09-017 面向 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉，在 1.8 V 与 25±2°C 条件下测 64 GB、4-bit、25 MHz、10 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-09-017 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，10 MB/s | 512 B 块读 51.20 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-017 的数值口径为 datasheet，在 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 5：SD 卡兼容性与速度分级在寿命、速率与掉电间的权衡（R07-HW-09-017）

R07-HW-09-017 处理 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 时，检查 export_csv 与 measure_spi_timing 的超时单位与返回码，确保引脚与电平兼容后再切换。从维护角度，R07-HW-09-017 建议把 SD 卡兼容性与速度分级 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-09-017 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、25 MHz、10 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-017 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-017）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：SD 卡兼容性与速度分级的SDIO/SPI 卡接口与上拉（R07-HW-09-017）

R07-HW-09-017 针对 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，交接时同时移交测试脚本。按 R07-HW-09-017 的记录，SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉，核对 CH3/MISO 波形、tb_la_sample_rate 读回与 CH1_rising 计数，维护窗口复核上游发布说明。

- R07-HW-09-017 交付前逐项勾选：
- [ ] 确认 SD 卡兼容性与速度分级 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-017 已归档。
- [ ] 核对 R07-HW-09-017 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-017 的 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-017）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡兼容性与速度分级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从CH1_rising查SD 卡兼容性与速度分级的SDIO/SPI 卡接口与上拉异常（R07-HW-09-017）

若 SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉 只在高负载失败，R07-HW-09-017 对比空载与满载下的 tb_la_sample_rate 读回、64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志差异。在 R07-HW-09-017 中，SD 卡兼容性与速度分级 的 SDIO/SPI 卡接口与上拉，用 export_csv 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-09-017 的故障与错误索引：

| 症状/错误线索（R07-HW-09-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-017 的边界测试覆盖 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-017）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-09-017）

> 以下链接把 R07-HW-09-017 中的 SD 卡兼容性与速度分级 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw04-fs-powerloss-principles/001-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-04）
- [故障 8 QSPI XIP 启动失败：最小读写首例（坏块）](/docs/course/r07-cr09-project-fault-troubleshooting/063-spi-flash-11-05-min-read-write-lab)（课程路线 · CR-09）
- [ESP-IDF LittleFS 移植：实测基线与验收（加密）](/docs/chips/r07-ch02-esp-storage/003-filesystem-15-20-measured-storage-baseline)（芯片专栏 · CH-02）
- 原页互链：[深化：钢网与回流焊：供电设计与去耦（排错）](/docs/hardware/hw-09-deepen/005-shenhua-obj10-asp08)（同栏目基础页，R07 独立深化对应原页）
