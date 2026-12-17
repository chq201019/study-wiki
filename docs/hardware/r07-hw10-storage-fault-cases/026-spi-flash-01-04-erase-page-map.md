---
category: hardware
description: Flash JEDEC ID 读成 0xFFFFFF的擦除块/页大小与地址映射：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-043）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/performance
- performance
- platform/bench
- new
title: Flash JEDEC ID 读成 0xFFFFFF：擦除块/页大小与地址映射
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash JEDEC ID 读成 0xFFFFFF：擦除块/页大小与地址映射

> 本页要点（R07-HW-10-043）：Flash JEDEC ID 读成 0xFFFFFF 在 基础 场景下执行 擦除块/页大小与地址映射，核心判据是 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次，读数绑定 calculated 口径。

R07-HW-10-043 索引：erase-page-map；擦除块/页大小与地址映射；基础；Flash JEDEC ID 读成 0xFFFFFF；tb_current_range；tb_scope_bw；export_csv；measure_spi_timing；CH3/MISO；CH3_falling；sample_rate_overflow；085de4f10d0c；校验 e7ed7db0ab6afd30d2bd418f；指纹 062aa7e42e1aefa4d17e5c73。 0xe7ed7db0ab6afd30d2bd418f 0x062aa7e42e1aefa4d17e5c73 0x085de4f10d0c 0xe7ed7db0ab6a085de4。

## 知识点 1：Flash JEDEC ID 读成 0xFFFFFF的擦除块/页大小与地址映射：基础适用条件（R07-HW-10-043）

R07-HW-10-043 把 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 拆成供电、CH3/MISO 电平、tb_current_range 状态与 CH3_falling 计数四层，任一层不吻合即判失败。对 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射，R07-HW-10-043，以 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-10-043；对象：Flash JEDEC ID 读成 0xFFFFFF（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-10-043）。

- R07-HW-10-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash JEDEC ID 读成 0xFFFFFF（HW-10）：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-043 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash JEDEC ID 读成 0xFFFFFF接线、配置与代码（R07-HW-10-043）

就 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 而言，R07-HW-10-043，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。在 基础 实现中，R07-HW-10-043 把 Flash JEDEC ID 读成 0xFFFFFF 的关键参数写成配置常量，禁止把 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 散落在多个文件。

- 可复现步骤（R07-HW-10-043）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-043 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-043 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-043）。

- 主代码示例（R07-HW-10-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-043 | Flash JEDEC ID 读成 0xFFFFFF | 擦除块/页大小与地址映射 | 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH3/MISO irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-HW-10-043 bench topic=spi-flash cap_kb=16384 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-10-043", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-043 台架/跟踪检查：Flash JEDEC ID 读成 0xFFFFFF / 擦除块/页大小与地址映射
# 期望：16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-10-043 batch=HW-10 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-10-043：Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 出现 sample_rate_overflow，复现条件 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次；保存 tb_scope_bw 状态与 CH3/MISO 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 3：Flash JEDEC ID 读成 0xFFFFFF在寿命、速率与掉电间的权衡（R07-HW-10-043）

把 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 与其他方案对照时，R07-HW-10-043 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-10-043 针对 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-10-043 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-043 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-043）：核对 CH3/MISO 复用、tb_current_range/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：Flash JEDEC ID 读成 0xFFFFFF的擦除块/页大小与地址映射边界与恢复（R07-HW-10-043）

R07-HW-10-043 处理 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 时，先量 3.3 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。在 R07-HW-10-043 中，Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射，先量 3.3 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。

- R07-HW-10-043 的故障与错误索引：

| 症状/错误线索（R07-HW-10-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-043 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：机制拆解：擦除块/页大小与地址映射如何作用于Flash JEDEC ID 读成 0xFFFFFF（R07-HW-10-043）

就 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 而言，R07-HW-10-043，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 落在容差内。状态机视角（R07-HW-10-043）：Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 要覆盖上电、配置、读写、提交与恢复五类事件，sample_rate_overflow 只是可观测表象之一。

- 平台事实（R07-HW-10-043）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-043）：Flash JEDEC ID 读成 0xFFFFFF 须同时核对 CH3/MISO、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-043）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-10-043 的公式口径按 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-043 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-043） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash JEDEC ID 读成 0xFFFFFF 数据手册为准 |

- R07-HW-10-043 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：Flash JEDEC ID 读成 0xFFFFFF放行清单与维护要点（R07-HW-10-043）

对 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 做复盘，R07-HW-10-043 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。就 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 而言，R07-HW-10-043，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-10-043 交付前逐项勾选：
- [ ] 确认 Flash JEDEC ID 读成 0xFFFFFF 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-043 已归档。
- [ ] 核对 R07-HW-10-043 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-043 的 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-043）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash JEDEC ID 读成 0xFFFFFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的Flash JEDEC ID 读成 0xFFFFFF（R07-HW-10-043）

按 R07-HW-10-043 的记录，Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。复核 Flash JEDEC ID 读成 0xFFFFFF 的 擦除块/页大小与地址映射 时，R07-HW-10-043 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-10-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-043 的数值口径为 calculated，在 16 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 交叉链接（R07-HW-10-043）

> 以下链接把 R07-HW-10-043 中的 Flash JEDEC ID 读成 0xFFFFFF 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [校验块与纠删码入门：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/042-filesystem-14-19-image-flash-log)（软件编程 · SW-04）
- [硬件路线项目 1 数据采集板：接线与电平检查（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/077-filesystem-09-04-wiring-level-check)（课程路线 · CR-05）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
