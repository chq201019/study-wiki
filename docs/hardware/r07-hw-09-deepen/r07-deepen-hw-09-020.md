---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R07
description: 坏块扫描与标记的擦除块/页大小与地址映射：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-020）。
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
- platform/bench
- extra_deepen
title: 深化：坏块扫描与标记：擦除块/页大小与地址映射（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：坏块扫描与标记：擦除块/页大小与地址映射（冷启动）

> 实测导向（R07-HW-09-020）：坏块扫描与标记 的 擦除块/页大小与地址映射 采用 datasheet 口径，数值条件为 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次，禁止把计算值当实测。

R07-HW-09-020 索引：erase-page-map；擦除块/页大小与地址映射；冷启动；坏块扫描与标记；tb_scope_bw；tb_la_sample_rate；capture_power_loss；export_csv；CH1/CS；CH3_falling；trigger_missed；3f06fedc020c；校验 c0b3ff9ba189e7ba1029327e；指纹 bbd0b080c592a4be5af80850。 0xc0b3ff9ba189e7ba1029327e 0xbbd0b080c592a4be5af80850 0x3f06fedc020c 0xc0b3ff9ba1893f06fe。

## 知识点 1：坏块扫描与标记：冷启动场景下的擦除块/页大小与地址映射结论（R07-HW-09-020）

就 坏块扫描与标记 的 擦除块/页大小与地址映射 而言，R07-HW-09-020，以 5.0 V 供电与 tb_la_sample_rate 状态为起判条件，未满足边界时不得进入下一阶段。坏块扫描与标记 的 擦除块/页大小与地址映射 在 R07-HW-09-020 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-020；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-HW-09-020）。

- R07-HW-09-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 64 MB SPI NAND，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-020 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：擦除块/页大小与地址映射在坏块扫描与标记上的表现（R07-HW-09-020）

对 坏块扫描与标记 的 擦除块/页大小与地址映射，R07-HW-09-020，同时记录 CH1/CS 波形与 tb_scope_bw 读回，确保第二个人能按记录复现。坏块扫描与标记 的 擦除块/页大小与地址映射 在 R07-HW-09-020 里，在 5.0 V 与 25±2°C 条件下测 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次，误差超过 2% 时按故障树复测。

- R07-HW-09-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-020 的数值口径为 datasheet，在 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 3：坏块扫描与标记的冷启动证据链与复盘（R07-HW-09-020）

按 R07-HW-09-020 的记录，坏块扫描与标记 的 擦除块/页大小与地址映射，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-09-020 针对 坏块扫描与标记 的 擦除块/页大小与地址映射，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-09-020 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-020 已归档。
- [ ] 核对 R07-HW-09-020 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-020 的 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-020）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：坏块扫描与标记与相邻存储方案对照（R07-HW-09-020）

就 坏块扫描与标记 的 擦除块/页大小与地址映射 而言，R07-HW-09-020，比较不同介质在容量、寿命与成本上的取舍，兼容 trigger_missed 的错误处理语义。R07-HW-09-020 针对 坏块扫描与标记 的 擦除块/页大小与地址映射，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-09-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-020 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-09-020）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：坏块扫描与标记原理与擦除块/页大小与地址映射机制（R07-HW-09-020）

坏块扫描与标记 的 擦除块/页大小与地址映射 在 R07-HW-09-020 里，把 SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。理解 坏块扫描与标记 的 擦除块/页大小与地址映射 可先画时序（R07-HW-09-020）：capture_power_loss 触发→CH1/CS 变化→CH3_falling 置位→export_csv 处理并回读 tb_scope_bw。

- 平台事实（R07-HW-09-020）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-020）：坏块扫描与标记 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-020）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-HW-09-020 的公式口径按 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-020 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-020） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-020 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：排错路径：擦除块/页大小与地址映射与tb_la_sample_rate（R07-HW-09-020）

若 坏块扫描与标记 出现 trigger_missed，R07-HW-09-020 先保存 tb_la_sample_rate 状态与 CH1/CS 波形或日志，再用最小配置隔离外围。R07-HW-09-020 处理 坏块扫描与标记 的 擦除块/页大小与地址映射 时，用 capture_power_loss 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-09-020 的故障与错误索引：

| 症状/错误线索（R07-HW-09-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-020 的边界测试覆盖 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-020）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：一步一验：坏块扫描与标记的擦除块/页大小与地址映射（R07-HW-09-020）

R07-HW-09-020 面向 坏块扫描与标记 的 擦除块/页大小与地址映射，按 冷启动 模式组织配置与校验步骤，完成后用 probe_ground_loop 注入边界测试。R07-HW-09-020 将 坏块扫描与标记 的 擦除块/页大小与地址映射 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-09-020）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-020 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 capture_power_loss 并立即读回。
4. 以 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-HW-09-020 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-020）。

- 主代码示例（R07-HW-09-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-020 | 坏块扫描与标记 | 擦除块/页大小与地址映射 | 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=CH3_falling；capture_power_loss / export_csv
echo "case=R07-HW-09-020 bench topic=spi-flash cap_kb=65536 page_b=512 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-020", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-020 台架/跟踪检查：坏块扫描与标记 / 擦除块/页大小与地址映射
# 期望：64 MB、页 512 B、80 MHz、擦 45 ms、10000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 64 MB SPI NAND，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-HW-09-020 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-020：冷启动 验证中 坏块扫描与标记 触发“trigger_missed”；现场先量 5.0 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 64 MB、页 512 B、80 MHz、擦 45 ms、10000 次。

## 交叉链接（R07-HW-09-020）

> 以下链接把 R07-HW-09-020 中的 坏块扫描与标记 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（对照）](/docs/software/r07-sw08-rtos-network-storage/044-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-08）
- [深化：l5 无线阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/106-shenhua-obj06-asp18)（课程路线 · CR-01）
- [Linux 量产镜像与加密：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch07-linux-soc-storage/005-ota-11-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
- 原页互链：[深化：地平面与缝合过孔：接线方法与引脚分配（验收）](/docs/hardware/hw-09-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R07 独立深化对应原页）
