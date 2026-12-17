---
category: quickstart
description: 坏块导致写入失败排查首例的写入/读取/校验首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-039）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/bench
- new
title: 坏块导致写入失败排查首例：写入/读取/校验首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块导致写入失败排查首例：写入/读取/校验首例（清单）

> 实测导向（R07-QS-07-039）：坏块导致写入失败排查首例 的 写入/读取/校验首例 采用 calculated 口径，数值条件为 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次，禁止把计算值当实测。

R07-QS-07-039 索引：write-read-verify-first-run；写入/读取/校验首例；清单；坏块导致写入失败排查首例；tb_timebase；tb_scope_bw；measure_spi_timing；decode_spi；CH3/MISO；CH3_falling；sample_rate_overflow；83e9e3bd6364；校验 0dff26a44ae2f1e50c075ce6；指纹 26998c1595af435adffc4c1a。 0x0dff26a44ae2f1e50c075ce6 0x26998c1595af435adffc4c1a 0x83e9e3bd6364 0x0dff26a44ae283e9e3。

## 知识点 1：坏块导致写入失败排查首例的写入/读取/校验首例：清单适用条件（R07-QS-07-039）

坏块导致写入失败排查首例 的 写入/读取/校验首例 常见误区是把典型值当保证值；R07-QS-07-039 区分手册典型值、公式计算值与台架复核基线。R07-QS-07-039 处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-07-039；对象：坏块导致写入失败排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 同时成立（R07-QS-07-039）。

- R07-QS-07-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块导致写入失败排查首例（QS-07）：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功 |
| F2 关键条件 | 64 MB SPI NAND，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-039 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：坏块导致写入失败排查首例的写入/读取/校验首例边界与恢复（R07-QS-07-039）

R07-QS-07-039 针对 坏块导致写入失败排查首例 的 写入/读取/校验首例，对比正常与失败现场的 tb_timebase 读回，确认 CH3_falling 计数与事件数一致。对 坏块导致写入失败排查首例 的 写入/读取/校验首例 看门狗复位，R07-QS-07-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-QS-07-039 的故障与错误索引：

| 症状/错误线索（R07-QS-07-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-039 的边界测试覆盖 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-039）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：坏块导致写入失败排查首例在寿命、速率与掉电间的权衡（R07-QS-07-039）

R07-QS-07-039 处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。与裸机轮询方案相比，R07-QS-07-039 指出 坏块导致写入失败排查首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-QS-07-039 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-039 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-QS-07-039）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：坏块导致写入失败排查首例的写入/读取/校验首例（R07-QS-07-039）

对 坏块导致写入失败排查首例 的 写入/读取/校验首例，R07-QS-07-039，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。就 坏块导致写入失败排查首例 的 写入/读取/校验首例 而言，R07-QS-07-039，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-QS-07-039 交付前逐项勾选：
- [ ] 确认 坏块导致写入失败排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-039 已归档。
- [ ] 核对 R07-QS-07-039 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-039 的 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-QS-07-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-039）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 坏块导致写入失败排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的坏块导致写入失败排查首例（R07-QS-07-039）

在 R07-QS-07-039 的台架记录中，坏块导致写入失败排查首例 的 写入/读取/校验首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-QS-07-039 面向 坏块导致写入失败排查首例 的 写入/读取/校验首例，在 3.3 V 与 25±2°C 条件下测 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次，所有文件名包含记录号与日期。

- R07-QS-07-039 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-039 的数值口径为 calculated，在 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 6：公式与事实：坏块导致写入失败排查首例的写入/读取/校验首例（R07-QS-07-039）

从手册视角，坏块导致写入失败排查首例 的 写入/读取/校验首例 对应 tb_timebase、tb_scope_bw 与 CH3_falling 三组资源，R07-QS-07-039 逐项核对位域与复位值。就 坏块导致写入失败排查首例 的 写入/读取/校验首例 而言，R07-QS-07-039，用 CH3/MISO 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-07-039）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-QS-07-039）：坏块导致写入失败排查首例 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-QS-07-039）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-QS-07-039 的公式口径按 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-039 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-039） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 坏块导致写入失败排查首例 数据手册为准 |

- R07-QS-07-039 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-039） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：从tb_timebase到measure_spi_timing：坏块导致写入失败排查首例配置（R07-QS-07-039）

按 R07-QS-07-039 的记录，坏块导致写入失败排查首例 的 写入/读取/校验首例，调用 decode_spi 并立即读回状态，参考主代码围栏中的画像命名。R07-QS-07-039 处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 时，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-07-039）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-039 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-QS-07-039 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-039）。

- 主代码示例（R07-QS-07-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-039 | 坏块导致写入失败排查首例 | 写入/读取/校验首例 | 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=CH3_falling；measure_spi_timing / decode_spi
echo "case=R07-QS-07-039 bench topic=spi-flash cap_kb=65536 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-QS-07-039", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-039 台架/跟踪检查：坏块导致写入失败排查首例 / 写入/读取/校验首例
# 期望：64 MB、页 256 B、66 MHz、擦 45 ms、300000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 MB SPI NAND，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-QS-07-039 batch=QS-07 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-QS-07-039：坏块导致写入失败排查首例 在 清单 模式出现 trigger_missed；核对供电、时钟与 CH3/MISO 电平，读回 tb_timebase/tb_scope_bw 发现 measure_spi_timing 配置与预期不符，改为 64 MB、页 256 B、66 MHz、擦 45 ms、300000 次 后通过。

## 交叉链接（R07-QS-07-039）

> 以下链接把 R07-QS-07-039 中的 坏块导致写入失败排查首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch02-esp-storage/038-spi-flash-14-12-qspi-xip-map)（芯片专栏 · CH-02）
- [MSP430 BSL 与 USB 升级：存储接口引脚与供电（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/051-ota-11-01-storage-pin-power)（硬件开发 · HW-06）
- [深化：gdb 调试技巧：安全边界与输入校验（进阶）](/docs/software/sw-03-deepen/027-shenhua-obj17-asp18)（软件编程 · SW-03）
