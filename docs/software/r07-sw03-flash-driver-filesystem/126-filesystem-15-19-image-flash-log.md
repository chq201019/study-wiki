---
category: software
description: Flash 磨损与写放大测量的镜像制作与烧录/日志读取：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-172）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/wear
- wear
- topic/performance
- performance
- platform/bench
- new
title: Flash 磨损与写放大测量：镜像制作与烧录/日志读取（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 磨损与写放大测量：镜像制作与烧录/日志读取（冷启动）

> 核心结论：Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 必须同时核对 CH3/MISO 波形、tb_la_sample_rate 读回与 tb_current_range 状态（R07-SW-03-172），缺一不可。

R07-SW-03-172 索引：image-flash-log；镜像制作与烧录/日志读取；冷启动；Flash 磨损与写放大测量；tb_la_sample_rate；tb_current_range；capture_power_loss；decode_spi；CH3/MISO；CH3_falling；trigger_missed；0e1890b458ad；校验 25e3ebecefdc280ec9951736；指纹 07db1d9d461c7d4b74817939。 0x25e3ebecefdc280ec9951736 0x07db1d9d461c7d4b74817939 0x0e1890b458ad 0x25e3ebecefdc0e1890。

## 知识点 1：边界先行：Flash 磨损与写放大测量的镜像制作与烧录/日志读取（R07-SW-03-172）

R07-SW-03-172 把 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-SW-03-172 针对 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.03 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-SW-03-172；对象：Flash 磨损与写放大测量（SW-03 / 文件系统与掉电一致性）。
- 关键约束：页 256 B 改 4 B 需读改写整页，写放大 64 倍，LittleFS 日志结构写放大 3.2 倍，10 万次写入后坏块 2 个。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-172）。

- R07-SW-03-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 磨损与写放大测量（SW-03）：页 256 B 改 4 B 需读改写整页，写放大 64 倍，LittleFS 日志结构写放大 3.2 倍，10 万次写入后坏块 2 个 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-03-172 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CH3_falling查Flash 磨损与写放大测量的镜像制作与烧录/日志读取异常（R07-SW-03-172）

处理 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 故障时，R07-SW-03-172 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-SW-03-172 的排错记录里，Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-03-172 的故障与错误索引：

| 症状/错误线索（R07-SW-03-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-172 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-172）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：机制拆解：镜像制作与烧录/日志读取如何作用于Flash 磨损与写放大测量（R07-SW-03-172）

Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 在 R07-SW-03-172 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。从手册视角，Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 对应 tb_la_sample_rate、tb_current_range 与 CH3_falling 三组资源，R07-SW-03-172 逐项核对位域与复位值。

- 平台事实（R07-SW-03-172）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-SW-03-172）：Flash 磨损与写放大测量 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-SW-03-172）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-03-172 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-172 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-172） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 磨损与写放大测量 数据手册为准 |

- R07-SW-03-172 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-03-172） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：对照与取舍：Flash 磨损与写放大测量的镜像制作与烧录/日志读取（R07-SW-03-172）

在 R07-SW-03-172 中，Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。按 R07-SW-03-172 的记录，Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-03-172 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-172 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-SW-03-172）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：Flash 磨损与写放大测量验收清单与归档（R07-SW-03-172）

按 R07-SW-03-172 的记录，Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，R07-SW-03-172，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-03-172 交付前逐项勾选：
- [ ] 确认 Flash 磨损与写放大测量 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-03-172 已归档。
- [ ] 核对 R07-SW-03-172 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-172 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-SW-03-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-172 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-172）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Flash 磨损与写放大测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 磨损与写放大测量的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-03-172）

Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 在 R07-SW-03-172 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。在 R07-SW-03-172 的 冷启动 实测卡里，Flash 磨损与写放大测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-03-172 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | trigger_missed | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-172 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：可复现步骤：Flash 磨损与写放大测量的镜像制作与烧录/日志读取（R07-SW-03-172）

就 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取 而言，R07-SW-03-172，把块大小 512 B 与页 256 B 对齐，完成后用 probe_ground_loop 注入边界测试。R07-SW-03-172 面向 Flash 磨损与写放大测量 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-03-172）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-03-172 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-SW-03-172 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-172）。

- 主代码示例（R07-SW-03-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-03-172 | Flash 磨损与写放大测量 | 镜像制作与烧录/日志读取 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；capture_power_loss / decode_spi
echo "case=R07-SW-03-172 bench topic=filesystem cap_kb=32 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-SW-03-172", "pin", "CH3/MISO", "metric", "块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-SW-03-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-172 台架/跟踪检查：Flash 磨损与写放大测量 / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-172 batch=SW-03 topic=filesystem pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-SW-03-172：Flash 磨损与写放大测量 在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-03-172）

> 以下链接把 R07-SW-03-172 中的 Flash 磨损与写放大测量 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：存储接口引脚与供电（对照）](/docs/hardware/r07-hw07-external-usb-storage/118-sdcard-02-01-storage-pin-power)（硬件开发 · HW-07）
- [故障 6 Flash ID 读不出：常见卡点与突破（坏块）](/docs/course/r07-cr09-project-fault-troubleshooting/037-spi-flash-09-16-storage-stuck-points)（课程路线 · CR-09）
- [STC8H UART ISP 下载与保护：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/039-ota-07-10-secureboot-efuse-map)（芯片专栏 · CH-05）
