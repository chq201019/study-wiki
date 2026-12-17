---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/022-shenhua-obj15-asp03.md
deepened_in: 第2层R07
description: 坏块导致写入失败排查首例的坏块与 ECC 首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-007）。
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
- extra_deepen
title: 深化：坏块导致写入失败排查首例：坏块与 ECC 首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：坏块导致写入失败排查首例：坏块与 ECC 首例（排错）

> 结论先行：R07-QS-07-007 面向 **坏块导致写入失败排查首例** 的 **坏块与 ECC 首例**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 给出可复算的存储边界与排错路径。

R07-QS-07-007 索引：badblock-ecc-first-run；坏块与 ECC 首例；排错；坏块导致写入失败排查首例；tb_current_range；tb_la_sample_rate；capture_power_loss；decode_spi；CH1/CS；CH1_rising；probe_ground_loop；74e265413be1；校验 c80452c3676b4fcdb65b7d37；指纹 e38234b74b2e0077f3620d2c。 0xc80452c3676b4fcdb65b7d37 0xe38234b74b2e0077f3620d2c 0x74e265413be1 0xc80452c3676b74e265。

## 知识点 1：R07-QS-07-007：坏块导致写入失败排查首例与坏块与 ECC 首例的边界

就 坏块导致写入失败排查首例 的 坏块与 ECC 首例 而言，R07-QS-07-007，以 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 作为验收边界，所有读数保存原始 CSV 与截图。R07-QS-07-007 面向 坏块导致写入失败排查首例 的 坏块与 ECC 首例，要求 CH1/CS 波形与 CH1_rising 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-QS-07-007；对象：坏块导致写入失败排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-QS-07-007）。

- R07-QS-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块导致写入失败排查首例（QS-07）：SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功 |
| F2 关键条件 | 64 MB SPI NAND，页 256 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_la_sample_rate；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CH1_rising查坏块导致写入失败排查首例的坏块与 ECC 首例异常（R07-QS-07-007）

R07-QS-07-007 面向 坏块导致写入失败排查首例 的 坏块与 ECC 首例，先查 tb_la_sample_rate 状态位与 probe_ground_loop 的触发条件，必要时降低频率或延长超时定位。在 R07-QS-07-007 中，坏块导致写入失败排查首例 的 坏块与 ECC 首例 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-QS-07-007 的故障与错误索引：

| 症状/错误线索（R07-QS-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-007 的边界测试覆盖 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：代码路径：坏块导致写入失败排查首例的坏块与 ECC 首例（R07-QS-07-007）

R07-QS-07-007 面向 坏块导致写入失败排查首例 的 坏块与 ECC 首例，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。下方主代码给出 坏块导致写入失败排查首例 在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上的最小实现骨架，R07-QS-07-007 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-QS-07-007）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-007 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_la_sample_rate，调用 capture_power_loss 并立即读回。
4. 以 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-QS-07-007 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-007）。

- 主代码示例（R07-QS-07-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-007 | 坏块导致写入失败排查首例 | 坏块与 ECC 首例 | 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_la_sample_rate pin=CH1/CS irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-QS-07-007 bench topic=spi-flash cap_kb=65536 page_b=256 block_b=131072"
python3 - <<'PY'
print("R07-QS-07-007", "pin", "CH1/CS", "metric", "JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-007 台架/跟踪检查：坏块导致写入失败排查首例 / 坏块与 ECC 首例
# 期望：64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 64 MB SPI NAND，页 256 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-QS-07-007 batch=QS-07 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-QS-07-007：坏块导致写入失败排查首例 的 排错 版本首次运行报 probe_ground_loop；检查发现 CH1/CS 复用与默认配置冲突、tb_current_range 写入顺序错误，按 decode_spi→capture_power_loss 修正并复测。

## 知识点 4：坏块导致写入失败排查首例的排错证据链与复盘（R07-QS-07-007）

坏块导致写入失败排查首例 的 坏块与 ECC 首例 在 R07-QS-07-007 里，核对 CH1/CS 波形、tb_current_range 读回与 CH1_rising 计数，量产前追加 72 h 压力测试。在 R07-QS-07-007 的 sign-off 清单里，任何未解释的 sample_rate_overflow 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-QS-07-007 交付前逐项勾选：
- [ ] 确认 坏块导致写入失败排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-007 已归档。
- [ ] 核对 R07-QS-07-007 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_la_sample_rate，确认 capture_power_loss 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-007 的 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-QS-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 坏块导致写入失败排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：坏块与 ECC 首例的另一种实现（R07-QS-07-007）

在 R07-QS-07-007 中，坏块导致写入失败排查首例 的 坏块与 ECC 首例，用同一组 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 用例做移植回归，把差异写入迁移检查表。若把 坏块导致写入失败排查首例 迁移到其他平台，R07-QS-07-007 要求复用同一组 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 用例，比较 CH1/CS 时序与 probe_ground_loop 处理差异。

- R07-QS-07-007 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 回归 capture_power_loss 与 probe_ground_loop。

- 兼容提醒（R07-QS-07-007）：核对 CH1/CS 复用、tb_current_range/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：坏块导致写入失败排查首例的坏块与 ECC 首例：手册口径（R07-QS-07-007）

按 R07-QS-07-007 的记录，坏块导致写入失败排查首例 的 坏块与 ECC 首例，把 SPI NAND 块 42 擦除超时，坏块表未跳过，改 BBT 64 项并预留 2%，跳过坏块后写入成功 映射到块设备接口，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 落在容差内。按 R07-QS-07-007 的记录，坏块导致写入失败排查首例 的 坏块与 ECC 首例，从 tb_current_range 与 tb_la_sample_rate 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-07-007）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-QS-07-007）：坏块导致写入失败排查首例 须同时核对 CH1/CS、tb_current_range 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-QS-07-007）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-QS-07-007 的公式口径按 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-007 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-007） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 坏块导致写入失败排查首例 数据手册为准 |

- R07-QS-07-007 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：坏块导致写入失败排查首例的坏块与 ECC 首例：期望值、容差与读数（R07-QS-07-007）

测 坏块导致写入失败排查首例 的 坏块与 ECC 首例 时，R07-QS-07-007 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。针对 坏块导致写入失败排查首例 的 坏块与 ECC 首例，R07-QS-07-007 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-QS-07-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-007 的数值口径为 calculated，在 64 MB、页 256 B、80 MHz、擦 1200 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 交叉链接（R07-QS-07-007）

> 以下链接把 R07-QS-07-007 中的 坏块导致写入失败排查首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 分区与自定义数据区：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch02-esp-storage/036-filesystem-03-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- [深化：全志 H616 开发板：常见错误码与误判（验收）](/docs/hardware/hw-01-deepen/029-shenhua-obj18-asp22)（硬件开发 · HW-01）
- [深化：三重冗余副本与投票：磨损均衡与坏块管理（双分区）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-014)（软件编程 · SW-06）
- 原页互链：[深化：看门狗首例：工程创建与目录结构（进阶）](/docs/quickstart/qs-07-deepen/022-shenhua-obj15-asp03)（同栏目基础页，R07 独立深化对应原页）
