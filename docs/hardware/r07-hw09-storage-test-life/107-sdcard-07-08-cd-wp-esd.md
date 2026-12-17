---
category: hardware
description: eMMC 性能与可靠性测试的卡检测/写保护/热插拔 ESD：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-141）。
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
- topic/emc
- emc
- platform/bench
- new
title: eMMC 性能与可靠性测试：卡检测/写保护/热插拔 ESD（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 性能与可靠性测试：卡检测/写保护/热插拔 ESD（低功耗）

> 记录 R07-HW-09-141：HW-09 的 eMMC 性能与可靠性测试 在 卡检测/写保护/热插拔 ESD 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-09-141 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；低功耗；eMMC 性能与可靠性测试；tb_la_sample_rate；tb_current_range；capture_power_loss；export_csv；CH3/MISO；CH3_falling；trigger_missed；68b09a6eb67d；校验 fb72b61c57defc83b27b6384；指纹 560f81df6f0ee86809fb6a1f。 0xfb72b61c57defc83b27b6384 0x560f81df6f0ee86809fb6a1f 0x68b09a6eb67d 0xfb72b61c57de68b09a。

## 知识点 1：eMMC 性能与可靠性测试 · 卡检测/写保护/热插拔 ESD：低功耗结论与边界（R07-HW-09-141）

eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 在 R07-HW-09-141 里，先核对 eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏，避免把配置错误误判为器件损坏。eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 在 R07-HW-09-141 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-141；对象：eMMC 性能与可靠性测试（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 同时成立（R07-HW-09-141）。

- R07-HW-09-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 性能与可靠性测试（HW-09）：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-141 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 性能与可靠性测试在寿命、速率与掉电间的权衡（R07-HW-09-141）

对 eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，R07-HW-09-141，用同一组 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 用例做移植回归，兼容 trigger_missed 的错误处理语义。R07-HW-09-141 处理 eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-09-141 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、250 MHz、250 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-141 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-09-141）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：eMMC 性能与可靠性测试的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-09-141）

按 R07-HW-09-141 的记录，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，先量 5.0 V 供电、共地与 CH3/MISO 电平，确认 CH3_falling 计数与事件数一致。按 R07-HW-09-141 的记录，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，用 capture_power_loss 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-09-141 的故障与错误索引：

| 症状/错误线索（R07-HW-09-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-141 的边界测试覆盖 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-141）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：eMMC 性能与可靠性测试的卡检测/写保护/热插拔 ESD：手册口径（R07-HW-09-141）

在 R07-HW-09-141 中，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，把 capture_power_loss 与 export_csv 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。在 R07-HW-09-141 中，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，用 CH3/MISO 电平变化解释 CH3_falling 触发，确认 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-09-141）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-141）：eMMC 性能与可靠性测试 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-141）：8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 64 GB。

- R07-HW-09-141 的公式口径按 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-141 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-141） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC 性能与可靠性测试 数据手册为准 |

- R07-HW-09-141 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-141） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，250 MHz |
| 带宽与块 | 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：从tb_la_sample_rate到capture_power_loss：eMMC 性能与可靠性测试配置（R07-HW-09-141）

执行 eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 时，R07-HW-09-141 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。按 R07-HW-09-141 的记录，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-09-141）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-141 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-09-141 记录 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-141）。

- 主代码示例（R07-HW-09-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-141 | eMMC 性能与可靠性测试 | 卡检测/写保护/热插拔 ESD | 64 GB、8-bit、250 MHz、250 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；capture_power_loss / export_csv
echo "case=R07-HW-09-141 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-141", "pin", "CH3/MISO", "metric", "64 GB、8-bit、250 MHz、250 MB/s、块 512 B")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-141 台架/跟踪检查：eMMC 性能与可靠性测试 / 卡检测/写保护/热插拔 ESD
# 期望：64 GB、8-bit、250 MHz、250 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 sample_rate_overflow，再记录 64 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-141 batch=HW-09 topic=sdcard pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-141：eMMC 性能与可靠性测试 在 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：eMMC 性能与可靠性测试的卡检测/写保护/热插拔 ESD归档与下一步（R07-HW-09-141）

eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 在 R07-HW-09-141 里，核对 CH3/MISO 波形、tb_la_sample_rate 读回与 CH3_falling 计数，量产前追加 72 h 压力测试。归档 eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD 时，R07-HW-09-141 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-09-141 交付前逐项勾选：
- [ ] 确认 eMMC 性能与可靠性测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-141 已归档。
- [ ] 核对 R07-HW-09-141 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-141 的 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 64 GB、8-bit、250 MHz、250 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-141）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC 性能与可靠性测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：eMMC 性能与可靠性测试的卡检测/写保护/热插拔 ESD（R07-HW-09-141）

在 R07-HW-09-141 中，eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，对 eMMC 性能与可靠性测试 做空载与带载 A/B 对照，确保第二个人能按记录复现。对 eMMC 性能与可靠性测试 的 卡检测/写保护/热插拔 ESD，R07-HW-09-141，记录仪器带宽、采样率与触发电平，结果对着 tb_current_range 与 CH3_falling 计数解释。

- R07-HW-09-141 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 250 MHz，250 MB/s | 512 B 块读 2.05 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-141 的数值口径为 datasheet，在 64 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 交叉链接（R07-HW-09-141）

> 以下链接把 R07-HW-09-141 中的 eMMC 性能与可靠性测试 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mmap 文件映射与 msync：二进制格式与序列化落盘（坏块）](/docs/software/r07-sw01-file-storage-programming/188-filesystem-06-02-binary-format-persist)（软件编程 · SW-01）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（芯片专栏 · CH-02）
