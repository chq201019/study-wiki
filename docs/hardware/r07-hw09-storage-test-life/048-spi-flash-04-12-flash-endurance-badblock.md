---
category: hardware
description: 坏块扫描与标记的Flash 寿命/坏块与数据保留：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-082）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/bench
- new
title: 坏块扫描与标记：Flash 寿命/坏块与数据保留（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 坏块扫描与标记：Flash 寿命/坏块与数据保留（压测）

> 适用边界：R07-HW-09-082 讨论 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，32 MB SPI NAND，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 20 年，超出边界须按新条件重算。

R07-HW-09-082 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；压测；坏块扫描与标记；tb_scope_bw；tb_timebase；decode_spi；export_csv；CH3/MISO；CH3_falling；trigger_missed；9c505513ad00；校验 3b5f563433ad59be267444a9；指纹 6a5fc2e0dce772e2d57aeaf8。 0x3b5f563433ad59be267444a9 0x6a5fc2e0dce772e2d57aeaf8 0x9c505513ad00 0x3b5f563433ad9c5055。

## 知识点 1：坏块扫描与标记 · Flash 寿命/坏块与数据保留：压测结论与边界（R07-HW-09-082）

R07-HW-09-082 针对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，以 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-082 里，以 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-09-082；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 同时成立（R07-HW-09-082）。

- R07-HW-09-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 32 MB SPI NAND，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-082 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块扫描与标记的Flash 寿命/坏块与数据保留：手册口径（R07-HW-09-082）

R07-HW-09-082 针对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，从 tb_scope_bw 与 tb_timebase 的状态位入手，必要时回退到最小读写验证。对 坏块扫描与标记，R07-HW-09-082 提醒容量与页大小是两回事：decode_spi 的参数须与 CH3/MISO 电平及 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 匹配。

- 平台事实（R07-HW-09-082）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-082）：坏块扫描与标记 须同时核对 CH3/MISO、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-082）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-09-082 的公式口径按 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-082 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-082） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-082 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-082） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：坏块扫描与标记的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-09-082）

坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-082 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。R07-HW-09-082 处理 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次，误差超过 5% 时按故障树复测。

- R07-HW-09-082 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-082 的数值口径为 datasheet，在 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 4：坏块扫描与标记跨平台对照与选型（R07-HW-09-082）

R07-HW-09-082 针对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。与裸机轮询方案相比，R07-HW-09-082 指出 坏块扫描与标记 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-09-082 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-082 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-09-082）：核对 CH3/MISO 复用、tb_scope_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：坏块扫描与标记的Flash 寿命/坏块与数据保留归档与下一步（R07-HW-09-082）

就 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 而言，R07-HW-09-082，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-HW-09-082 的记录，坏块扫描与标记 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-09-082 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-082 已归档。
- [ ] 核对 R07-HW-09-082 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-082 的 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-082）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：坏块扫描与标记：故障定位与保护动作（R07-HW-09-082）

在 R07-HW-09-082 中，坏块扫描与标记 的 Flash 寿命/坏块与数据保留 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。R07-HW-09-082 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-09-082 的故障与错误索引：

| 症状/错误线索（R07-HW-09-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-082 的边界测试覆盖 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-082）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：一步一验：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-082）

对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-082，调用 export_csv 并立即读回状态，过程中不得跳过读回校验。坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-082 里，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-082）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-082 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 decode_spi 并立即读回。
4. 以 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-09-082 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-082）。

- 主代码示例（R07-HW-09-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-082 | 坏块扫描与标记 | Flash 寿命/坏块与数据保留 | 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_timebase pin=CH3/MISO irq=CH3_falling；decode_spi / export_csv
echo "case=R07-HW-09-082 bench topic=spi-flash cap_kb=32768 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-082", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-082 台架/跟踪检查：坏块扫描与标记 / Flash 寿命/坏块与数据保留
# 期望：32 MB、页 256 B、100 MHz、擦 45 ms、10000 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 32 MB SPI NAND，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-09-082 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-09-082：坏块扫描与标记 的 Flash 寿命/坏块与数据保留 出现 trigger_missed，复现条件 32 MB、页 256 B、100 MHz、擦 45 ms、10000 次；保存 tb_timebase 状态与 CH3/MISO 波形后排除外围，确认 decode_spi 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-09-082）

> 以下链接把 R07-HW-09-082 中的 坏块扫描与标记 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（验收）](/docs/software/r07-sw01-file-storage-programming/158-spi-flash-13-12-write-amplification-gc)（软件编程 · SW-01）
- [深化：l3 Arduino 存储专题：验收标准与自测（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-098)（课程路线 · CR-01）
- [ESP32 经典分区表与 OTA：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch02-esp-storage/035-ota-01-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
