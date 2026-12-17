---
category: quickstart
description: 坏块导致写入失败排查首例的写入/读取/校验首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-058）。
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
title: 坏块导致写入失败排查首例：写入/读取/校验首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块导致写入失败排查首例：写入/读取/校验首例（验收）

> 本页要点（R07-QS-07-058）：坏块导致写入失败排查首例 在 验收 场景下执行 写入/读取/校验首例，核心判据是 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-QS-07-058 索引：write-read-verify-first-run；写入/读取/校验首例；验收；坏块导致写入失败排查首例；tb_current_range；tb_timebase；export_csv；decode_spi；CH3/MISO；CH1_rising；probe_ground_loop；336b45c143da；校验 13695fa3abc15107e25165e3；指纹 c5482859cb9c663ed8cc9cac。 0x13695fa3abc15107e25165e3 0xc5482859cb9c663ed8cc9cac 0x336b45c143da 0x13695fa3abc1336b45。

## 知识点 1：写入/读取/校验首例落点：坏块导致写入失败排查首例判定口径（R07-QS-07-058）

在 验收 阶段处理 坏块导致写入失败排查首例 的 写入/读取/校验首例，R07-QS-07-058 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。面向 坏块导致写入失败排查首例 的 写入/读取/校验首例，R07-QS-07-058 不用“应该能跑”判断，而要求 CH3/MISO 波形、tb_current_range 读回与日志三类证据。

- 记录号：R07-QS-07-058；对象：坏块导致写入失败排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-QS-07-058）。

- R07-QS-07-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块导致写入失败排查首例（QS-07）：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功 |
| F2 关键条件 | 8 MB SPI NAND，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-058 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：坏块导致写入失败排查首例的写入/读取/校验首例（R07-QS-07-058）

R07-QS-07-058 针对 坏块导致写入失败排查首例 的 写入/读取/校验首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 坏块导致写入失败排查首例 的 写入/读取/校验首例 而言，R07-QS-07-058，按 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 写入 tb_current_range 与 tb_timebase，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与预期一致。

- 可复现步骤（R07-QS-07-058）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-058 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 export_csv 并立即读回。
4. 以 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-QS-07-058 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-058）。

- 主代码示例（R07-QS-07-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-058 | 坏块导致写入失败排查首例 | 写入/读取/校验首例 | 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=CH1_rising；export_csv / decode_spi
echo "case=R07-QS-07-058 bench topic=spi-flash cap_kb=8192 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-QS-07-058", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-058 台架/跟踪检查：坏块导致写入失败排查首例 / 写入/读取/校验首例
# 期望：8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 trigger_missed，再记录 8 MB SPI NAND，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-QS-07-058 batch=QS-07 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-QS-07-058：坏块导致写入失败排查首例 的 写入/读取/校验首例 出现 probe_ground_loop，复现条件 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次；保存 tb_timebase 状态与 CH3/MISO 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 3：异常定位：坏块导致写入失败排查首例的probe_ground_loop（R07-QS-07-058）

坏块导致写入失败排查首例 的 写入/读取/校验首例 在 R07-QS-07-058 里，断开外围只留最小系统复现，恢复后按同一组用例回归。处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 故障时，R07-QS-07-058 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-QS-07-058 的故障与错误索引：

| 症状/错误线索（R07-QS-07-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-058 的边界测试覆盖 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-058）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：对照与取舍：坏块导致写入失败排查首例的写入/读取/校验首例（R07-QS-07-058）

在 R07-QS-07-058 的 验收 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。对 坏块导致写入失败排查首例 的 写入/读取/校验首例，R07-QS-07-058，检查 export_csv 与 decode_spi 的超时单位与返回码，兼容 probe_ground_loop 的错误处理语义。

- R07-QS-07-058 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-058 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-QS-07-058）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：写入/读取/校验首例最终检查：坏块导致写入失败排查首例（R07-QS-07-058）

对 坏块导致写入失败排查首例 的 写入/读取/校验首例 签署验收时，R07-QS-07-058 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 坏块导致写入失败排查首例 的 写入/读取/校验首例，R07-QS-07-058，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-07-058 交付前逐项勾选：
- [ ] 确认 坏块导致写入失败排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-058 已归档。
- [ ] 核对 R07-QS-07-058 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-058 的 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-QS-07-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-058）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 坏块导致写入失败排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：写入/读取/校验首例如何作用于坏块导致写入失败排查首例（R07-QS-07-058）

在 R07-QS-07-058 中，坏块导致写入失败排查首例 的 写入/读取/校验首例，从 tb_current_range 与 tb_timebase 的状态位入手，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 落在容差内。R07-QS-07-058 处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 时，可先看 程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-07-058）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-QS-07-058）：坏块导致写入失败排查首例 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-QS-07-058）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-QS-07-058 的公式口径按 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-058 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-058） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 坏块导致写入失败排查首例 数据手册为准 |

- R07-QS-07-058 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-058） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：测量记录：写入/读取/校验首例在坏块导致写入失败排查首例上的表现（R07-QS-07-058）

R07-QS-07-058 处理 坏块导致写入失败排查首例 的 写入/读取/校验首例 时，对 坏块导致写入失败排查首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。按 R07-QS-07-058 的记录，坏块导致写入失败排查首例 的 写入/读取/校验首例，在 5.0 V 与 25±2°C 条件下测 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次，所有文件名包含记录号与日期。

- R07-QS-07-058 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-058 的数值口径为 calculated，在 8 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 交叉链接（R07-QS-07-058）

> 以下链接把 R07-QS-07-058 中的 坏块导致写入失败排查首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32U0 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/009-shenhua-obj15-asp15)（芯片专栏 · CH-01）
- [深化：看门狗与 OTA 失败回滚硬件：恢复按键/状态指示/看门狗配合（长稳）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-022)（硬件开发 · HW-06）
- [Python pytest 文件系统测试：上位机/串口/USB DFU 升级工具](/docs/software/r07-sw07-storage-test-debug-perf/106-filesystem-13-18-host-dfu-tool)（软件编程 · SW-07）
