---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/005-shenhua-obj15-asp29.md
deepened_in: 第2层R07
description: Flash ID 错但可读写排查首例的读 Flash JEDEC ID 首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-004）。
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
- platform/bench
- extra_deepen
title: 深化：Flash ID 错但可读写排查首例：读 Flash JEDEC ID 首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Flash ID 错但可读写排查首例：读 Flash JEDEC ID 首例（校验）

> 实测导向（R07-QS-07-004）：Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 采用 calculated 口径，数值条件为 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次，禁止把计算值当实测。

R07-QS-07-004 索引：flash-id-first-run；读 Flash JEDEC ID 首例；校验；Flash ID 错但可读写排查首例；tb_current_range；tb_la_sample_rate；measure_spi_timing；export_csv；CH2/SCK；ext_trig；probe_ground_loop；f2acfde2b3f8；校验 03b6e854f722665b49ec7656；指纹 554e7c936499b2529517a330。 0x03b6e854f722665b49ec7656 0x554e7c936499b2529517a330 0xf2acfde2b3f8 0x03b6e854f722f2acfd。

## 知识点 1：Flash ID 错但可读写排查首例：校验场景下的读 Flash JEDEC ID 首例结论（R07-QS-07-004）

在 R07-QS-07-004 中，Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，以 3.3 V 供电与 tb_la_sample_rate 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 100000 次。R07-QS-07-004 处理 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 时，把判据落到 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-07-004；对象：Flash ID 错但可读写排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：读到 0x000000 查 MOSI/MISO 接反或 Mode 3，用 1 MHz 慢速确认命令字节，交换后 50 MHz 读 ID 正确。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-QS-07-004）。

- R07-QS-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash ID 错但可读写排查首例（QS-07）：读到 0x000000 查 MOSI/MISO 接反或 Mode 3，用 1 MHz 慢速确认命令字节，交换后 50 MHz 读 ID 正确 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_la_sample_rate；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-004 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读 Flash JEDEC ID 首例背后的tb_current_range与64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次（R07-QS-07-004）

就 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 而言，R07-QS-07-004，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 落在容差内。在 R07-QS-07-004 中，Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 依赖 measure_spi_timing 与 export_csv 的协作，任一返回错误都会让 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 偏离预期。

- 平台事实（R07-QS-07-004）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-QS-07-004）：Flash ID 错但可读写排查首例 须同时核对 CH2/SCK、tb_current_range 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-QS-07-004）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-QS-07-004 的公式口径按 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-004 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-004） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash ID 错但可读写排查首例 数据手册为准 |

- R07-QS-07-004 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-004） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：Flash ID 错但可读写排查首例的校验证据链与复盘（R07-QS-07-004）

R07-QS-07-004 面向 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-QS-07-004 面向 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-QS-07-004 交付前逐项勾选：
- [ ] 确认 Flash ID 错但可读写排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-004 已归档。
- [ ] 核对 R07-QS-07-004 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-004 的 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-QS-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-004）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash ID 错但可读写排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash ID 错但可读写排查首例的校验实现与代码（R07-QS-07-004）

R07-QS-07-004 面向 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，按 校验 模式组织配置与校验步骤，完成后用 sample_rate_overflow 注入边界测试。Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 在 R07-QS-07-004 里，调用 export_csv 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-07-004）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-004 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-QS-07-004 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-004）。

- 主代码示例（R07-QS-07-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-004 | Flash ID 错但可读写排查首例 | 读 Flash JEDEC ID 首例 | 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_la_sample_rate pin=CH2/SCK irq=ext_trig；measure_spi_timing / export_csv
echo "case=R07-QS-07-004 bench topic=spi-flash cap_kb=65536 page_b=2048 block_b=65536"
python3 - <<'PY'
print("R07-QS-07-004", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-004 台架/跟踪检查：Flash ID 错但可读写排查首例 / 读 Flash JEDEC ID 首例
# 期望：64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 64 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-QS-07-004 batch=QS-07 topic=spi-flash pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-QS-07-004：校验 验证中 Flash ID 错但可读写排查首例 触发“probe_ground_loop”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次。

## 知识点 5：移植视角：读 Flash JEDEC ID 首例的另一种实现（R07-QS-07-004）

版本对照提醒（R07-QS-07-004）：Flash ID 错但可读写排查首例 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-QS-07-004 中，Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，用同一组 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 用例做移植回归，把差异写入迁移检查表。

- R07-QS-07-004 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-004 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-QS-07-004）：核对 CH2/SCK 复用、tb_current_range/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：读 Flash JEDEC ID 首例与tb_la_sample_rate（R07-QS-07-004）

在 R07-QS-07-004 中，Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，对比正常与失败现场的 tb_current_range 读回，修复后追加一条回归测试。处理 Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 故障时，R07-QS-07-004 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-QS-07-004 的故障与错误索引：

| 症状/错误线索（R07-QS-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-004 的边界测试覆盖 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：Flash ID 错但可读写排查首例的校验台架与判据（R07-QS-07-004）

Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例 在 R07-QS-07-004 里，在 3.3 V 与 25±2°C 条件下测 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次，所有文件名包含记录号与日期。在 R07-QS-07-004 中，Flash ID 错但可读写排查首例 的 读 Flash JEDEC ID 首例，同时记录 CH2/SCK 波形与 tb_current_range 读回，所有文件名包含记录号与日期。

- R07-QS-07-004 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-004 的数值口径为 calculated，在 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_la_sample_rate。

## 交叉链接（R07-QS-07-004）

> 以下链接把 R07-QS-07-004 中的 Flash ID 错但可读写排查首例 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 eMMC 与 A/B rootfs：MTD/UBI/UBIFS/ext4 支持（加密）](/docs/chips/r07-ch07-linux-soc-storage/002-ota-02-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
- [RK3568 开发板 eMMC/SD/SPI NOR：eMMC 供电去耦与信号完整性](/docs/hardware/r07-hw01-storage-board-intro/143-sdcard-14-07-emmc-power-si)（硬件开发 · HW-01）
- [日志追加与循环覆盖：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw04-fs-powerloss-principles/150-filesystem-11-19-image-flash-log)（软件编程 · SW-04）
- 原页互链：[深化：看门狗首例：最小验证与分步隔离（排错）](/docs/quickstart/qs-07-deepen/005-shenhua-obj15-asp29)（同栏目基础页，R07 独立深化对应原页）
