---
category: software
description: 写放大计算与优化的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-108）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/wear
- wear
- platform/bench
- new
title: 写放大计算与优化：镜像制作与烧录/日志读取（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 写放大计算与优化：镜像制作与烧录/日志读取（坏块）

> 适用边界：R07-SW-06-108 讨论 写放大计算与优化 的 镜像制作与烧录/日志读取，块 4096 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-SW-06-108 索引：image-flash-log；镜像制作与烧录/日志读取；坏块；写放大计算与优化；tb_scope_bw；tb_la_sample_rate；decode_spi；export_csv；CH3/MISO；CH3_falling；sample_rate_overflow；bf5e1343e866；校验 7ca355b84367b39695e175ed；指纹 ff91e0d45f881529a48fd51c。 0x7ca355b84367b39695e175ed 0xff91e0d45f881529a48fd51c 0xbf5e1343e866 0x7ca355b84367bf5e13。

## 知识点 1：R07-SW-06-108：写放大计算与优化与镜像制作与烧录/日志读取的边界

按 R07-SW-06-108 的记录，写放大计算与优化 的 镜像制作与烧录/日志读取，先固定 CH3/MISO 电平与 tb_scope_bw 复位值，与 sample_rate_overflow 的恢复路径一并检查。对 写放大计算与优化 的 镜像制作与烧录/日志读取，R07-SW-06-108，把判据落到 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-06-108；对象：写放大计算与优化（SW-06 / 文件系统与掉电一致性）。
- 关键约束：1 MB 文件改 100 B 触发 4 KB 擦写，写放大 40 倍，日志结构 FS 降到 3 倍，预留 20% 空闲块 GC 合并。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-108）。

- R07-SW-06-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 写放大计算与优化（SW-06）：1 MB 文件改 100 B 触发 4 KB 擦写，写放大 40 倍，日志结构 FS 降到 3 倍，预留 20% 空闲块 GC 合并 |
| F2 关键条件 | 块 4096 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-06-108 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：写放大计算与优化的坏块台架与判据（R07-SW-06-108）

R07-SW-06-108 处理 写放大计算与优化 的 镜像制作与烧录/日志读取 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。在 R07-SW-06-108 的复核表里，写放大计算与优化 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-06-108 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-108 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 3：写放大计算与优化的坏块实现与代码（R07-SW-06-108）

复现 写放大计算与优化 的 镜像制作与烧录/日志读取 时，R07-SW-06-108 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。在 R07-SW-06-108 的 坏块 版本里，参数按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-SW-06-108）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-06-108 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-SW-06-108 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-108）。

- 主代码示例（R07-SW-06-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-108 | 写放大计算与优化 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=CH3_falling；decode_spi / export_csv
echo "case=R07-SW-06-108 bench topic=filesystem cap_kb=2048 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-SW-06-108", "pin", "CH3/MISO", "metric", "块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-SW-06-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-108 台架/跟踪检查：写放大计算与优化 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 块 4096 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-108 batch=SW-06 topic=filesystem pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-SW-06-108：写放大计算与优化 在 坏块 模式出现 trigger_missed；核对供电、时钟与 CH3/MISO 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 decode_spi 配置与预期不符，改为 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：从tb_scope_bw看写放大计算与优化的镜像制作与烧录/日志读取（R07-SW-06-108）

状态机视角（R07-SW-06-108）：写放大计算与优化 的 镜像制作与烧录/日志读取 要覆盖上电、配置、读写、提交与恢复五类事件，sample_rate_overflow 只是可观测表象之一。在 R07-SW-06-108 中，写放大计算与优化 的 镜像制作与烧录/日志读取 依赖 decode_spi 与 export_csv 的协作，任一返回错误都会让 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 偏离预期。

- 平台事实（R07-SW-06-108）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-SW-06-108）：写放大计算与优化 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-SW-06-108）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-06-108 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-108 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-108） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 写放大计算与优化 数据手册为准 |

- R07-SW-06-108 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-06-108） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：写放大计算与优化故障树与镜像制作与烧录/日志读取错误码（R07-SW-06-108）

对 写放大计算与优化 的 镜像制作与烧录/日志读取，R07-SW-06-108，按供电、引脚、寄存器、事件逐层排除，确认 CH3_falling 计数与事件数一致。在 R07-SW-06-108 的故障树中，写放大计算与优化 的 镜像制作与烧录/日志读取 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-06-108 的故障与错误索引：

| 症状/错误线索（R07-SW-06-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-108 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-108）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：写放大计算与优化放行清单与维护要点（R07-SW-06-108）

维护建议（R07-SW-06-108）：为 写放大计算与优化 的 镜像制作与烧录/日志读取 建立月度回归，覆盖 sample_rate_overflow、trigger_missed 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 三类回归项。R07-SW-06-108 针对 写放大计算与优化 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-SW-06-108 交付前逐项勾选：
- [ ] 确认 写放大计算与优化 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-06-108 已归档。
- [ ] 核对 R07-SW-06-108 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-108 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-SW-06-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-108 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-108）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 写放大计算与优化 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：写放大计算与优化跨平台对照与选型（R07-SW-06-108）

写放大计算与优化 的 镜像制作与烧录/日志读取 在 R07-SW-06-108 里，检查 decode_spi 与 export_csv 的超时单位与返回码，避免只凭典型值做选型结论。就 写放大计算与优化 的 镜像制作与烧录/日志读取 而言，R07-SW-06-108，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-SW-06-108 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-108 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-SW-06-108）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-108）

> 以下链接把 R07-SW-06-108 中的 写放大计算与优化 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD UHS-I 与 1.8 V 切换：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/138-sdcard-11-01-storage-pin-power)（硬件开发 · HW-04）
- [能力验收项目与答辩：常见卡点与突破（压测）](/docs/course/r07-cr10-production-interview/027-ota-12-16-storage-stuck-points)（课程路线 · CR-10）
- [RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch07-linux-soc-storage/008-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-07）
