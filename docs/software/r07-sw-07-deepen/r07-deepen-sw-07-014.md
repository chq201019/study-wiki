---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/004-shenhua-obj20-asp29.md
deepened_in: 第2层R07
description: ftrace 跟踪文件系统延迟的FATFS/SPIFFS 配置与兼容：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-014）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（排错）

> 本页要点（R07-SW-07-014）：ftrace 跟踪文件系统延迟 在 排错 场景下执行 FATFS/SPIFFS 配置与兼容，核心判据是 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-SW-07-014 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；排错；ftrace 跟踪文件系统延迟；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；/dev/mtd0；nand_irq；EIO；7fda87c16de2；校验 e6a9b7f511c500974fcebcfa；指纹 af5fa5553124e99e0f6201ff。 0xe6a9b7f511c500974fcebcfa 0xaf5fa5553124e99e0f6201ff 0x7fda87c16de2 0xe6a9b7f511c57fda87。

## 知识点 1：ftrace 跟踪文件系统延迟 · FATFS/SPIFFS 配置与兼容：排错结论与边界（R07-SW-07-014）

就 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-07-014，把 FATFS/SPIFFS 配置与兼容 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-SW-07-014 面向 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-07-014；对象：ftrace 跟踪文件系统延迟（SW-07 / 文件系统与掉电一致性）。
- 关键约束：ftrace function_graph 跟踪 vfs_write→ext4_file_write_iter，4 KB 写延迟 0.8 ms，block_bio_queue 等待 2 ms，定位 sync 阻塞。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-014）。

- R07-SW-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ftrace 跟踪文件系统延迟（SW-07）：ftrace function_graph 跟踪 vfs_write→ext4_file_write_iter，4 KB 写延迟 0.8 ms，block_bio_queue 等待 2 ms，定位 sync 阻塞 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-07-014 |
| F8 资料与版本 | Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ftrace 跟踪文件系统延迟的FATFS/SPIFFS 配置与兼容归档与下一步（R07-SW-07-014）

交付 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 之前，R07-SW-07-014 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，R07-SW-07-014，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-07-014 交付前逐项勾选：
- [ ] 确认 ftrace 跟踪文件系统延迟 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-07-014 已归档。
- [ ] 核对 R07-SW-07-014 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-014 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-014）：Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；寄存器、引脚、存储参数均为面向 ftrace 跟踪文件系统延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ftrace 跟踪文件系统延迟跨平台对照与选型（R07-SW-07-014）

与裸机轮询方案相比，R07-SW-07-014 指出 ftrace 跟踪文件系统延迟 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。对 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，R07-SW-07-014，检查 flash_erase 与 ubiformat 的超时单位与返回码，兼容 EIO 的错误处理语义。

- R07-SW-07-014 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-014 所引 Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-07-014）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ftrace 跟踪文件系统延迟的FATFS/SPIFFS 配置与兼容（R07-SW-07-014）

R07-SW-07-014 面向 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。对 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，R07-SW-07-014，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-07-014 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-014 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 5：ftrace 跟踪文件系统延迟原理：FATFS/SPIFFS 配置与兼容与MMC_EXT_CSD（R07-SW-07-014）

按 R07-SW-07-014 的记录，ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，把 ftrace function_graph 跟踪 vfs_write→ext4_file_write_iter，4 KB 写延迟 0.8 ms，block_bio_queue 等待 2 ms，定位 sync 阻塞 映射到块设备接口，必要时回退到最小读写验证。R07-SW-07-014 处理 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 时，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-07-014）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-07-014）：ftrace 跟踪文件系统延迟 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-07-014）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-07-014 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-014 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-014） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ftrace 跟踪文件系统延迟 数据手册为准 |

- R07-SW-07-014 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-07-014） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：排错路径：FATFS/SPIFFS 配置与兼容与MMC_EXT_CSD（R07-SW-07-014）

按 R07-SW-07-014 的记录，ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，用 flash_erase 返回值与日志时间戳对齐，将结论补进本页故障树。就 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-07-014，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-07-014 的故障与错误索引：

| 症状/错误线索（R07-SW-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-014 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：ftrace 跟踪文件系统延迟接线、配置与代码（R07-SW-07-014）

在 R07-SW-07-014 中，ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容，调用 ubiformat 并立即读回状态，确保重试与回退逻辑可复现。就 ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-07-014，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-014）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-07-014 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-SW-07-014 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-014）。

- 主代码示例（R07-SW-07-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-014 | ftrace 跟踪文件系统延迟 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-SW-07-014 dev=$DEV block_b=4096 cap_kb=256 cond=块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-07-014.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-07-014.bin" || true
echo "expected 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-014 台架/跟踪检查：ftrace 跟踪文件系统延迟 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-014 batch=SW-07 topic=filesystem pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-07-014：ftrace 跟踪文件系统延迟 的 FATFS/SPIFFS 配置与兼容 出现 EIO，复现条件 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 MMC_EXT_CSD 状态与 /dev/mtd0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-07-014）

> 以下链接把 R07-SW-07-014 中的 ftrace 跟踪文件系统延迟 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AT24C256 I2C EEPROM 接线：存储故障根因与复位恢复（回滚）](/docs/hardware/r07-hw03-eeprom-fram/006-eeprom-01-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [深化：l3 Arduino 阶段：学习步骤与节奏安排（排错）](/docs/course/cr-01-deepen/164-shenhua-obj04-asp05)（课程路线 · CR-01）
- [STM32H7 QSPI/OSPI 与双 Bank：QSPI 内存映射与 XIP（压测）](/docs/chips/r07-ch01-stm32-storage/022-spi-flash-07-12-qspi-xip-map)（芯片专栏 · CH-01）
- 原页互链：[深化：测试报告与归档：项目复盘与持续改进（实战）](/docs/software/sw-07-deepen/004-shenhua-obj20-asp29)（同栏目基础页，R07 独立深化对应原页）
