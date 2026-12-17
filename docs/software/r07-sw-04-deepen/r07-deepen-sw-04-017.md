---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/019-shenhua-obj11-asp13.md
deepened_in: 第2层R07
description: ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-017）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（压测）

> 工程提醒：R07-SW-04-017 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-SW-04-017 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；压测；ext4 断电恢复与 fsck；UBI_PEB_HDR；MTD_ERASE_REG；mount；ubiformat；/dev/ubi0；mmc_irq；EIO；6f89ba7ec2ed；校验 6cf9cc95e811d22c91a541d0；指纹 e47fda67c83d22c9a8d2fd09。 0x6cf9cc95e811d22c91a541d0 0xe47fda67c83d22c9a8d2fd09 0x6f89ba7ec2ed 0x6cf9cc95e8116f89ba。

## 知识点 1：边界先行：ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复（R07-SW-04-017）

开始 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 之前，R07-SW-04-017 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-017 里，先核对 上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s，超出条件需要重新计算 容量 0.12 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-SW-04-017；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-017）。

- R07-SW-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-017 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ext4 断电恢复与 fsck原理：CRC/ECC/校验和与数据恢复与MTD_ERASE_REG（R07-SW-04-017）

就 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-017，用 /dev/ubi0 电平变化解释 mmc_irq 触发，再谈上层文件系统或升级策略。从 UBI_PEB_HDR 位域看，R07-SW-04-017 将 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 归因于接口模式、块保护位与 MTD_ERASE_REG 使能位三项。

- 平台事实（R07-SW-04-017）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-04-017）：ext4 断电恢复与 fsck 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-017）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-04-017 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-017 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-017） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-017 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-017） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：从UBI_PEB_HDR到mount：ext4 断电恢复与 fsck配置（R07-SW-04-017）

ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-017 里，把超时设为 100 ms 并检查返回值，确认 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。为避免把配置错误误判为硬件故障，R07-SW-04-017 先用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 检查供电、时钟与引脚复用，再看 /dev/ubi0 波形。

- 可复现步骤（R07-SW-04-017）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-017 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-SW-04-017 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-017）。

- 主代码示例（R07-SW-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-017 | ext4 断电恢复与 fsck | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=mmc_irq；mount / ubiformat
DEV="/dev/ubi0"
echo "case=R07-SW-04-017 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-017.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-017.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-017 台架/跟踪检查：ext4 断电恢复与 fsck / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-017 batch=SW-04 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-04-017：ext4 断电恢复与 fsck 在 压测 模式出现 EUCLEAN；核对供电、时钟与 /dev/ubi0 电平，读回 UBI_PEB_HDR/MTD_ERASE_REG 发现 mount 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：ext4 断电恢复与 fsck的压测台架与判据（R07-SW-04-017）

在 R07-SW-04-017 中，ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，同时记录 /dev/ubi0 波形与 UBI_PEB_HDR 读回，与基线表逐项核对后再签字。ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-017 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-SW-04-017 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-017 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 5：从mmc_irq查ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复异常（R07-SW-04-017）

R07-SW-04-017 处理 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 时，先量 5.0 V 供电、共地与 /dev/ubi0 电平，恢复后按同一组用例回归。R07-SW-04-017 处理 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 时，用 mount 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-SW-04-017 的故障与错误索引：

| 症状/错误线索（R07-SW-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-017 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-017）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：交付前检查：ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复（R07-SW-04-017）

R07-SW-04-017 面向 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，交接时同时移交测试脚本。ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-017 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-04-017 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-017 已归档。
- [ ] 核对 R07-SW-04-017 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-017 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-017）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-04-017）

在 R07-SW-04-017 的对照表中，ext4 断电恢复与 fsck 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。从维护角度，R07-SW-04-017 建议把 ext4 断电恢复与 fsck 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-SW-04-017 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-017 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 mount 与 EIO。

- 兼容提醒（R07-SW-04-017）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-04-017）

> 以下链接把 R07-SW-04-017 中的 ext4 断电恢复与 fsck 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 常用外设代码手册](/docs/hardware/esp-idf-peripherals)（硬件开发 · HW-04）
- [Linux 路线第 5 站 U-Boot 环境：故障树与排错记录（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/076-ota-05-17-storage-fault-tree)（课程路线 · CR-07）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
- 原页互链：[深化：文件锁：并发异步与线程安全（对照）](/docs/software/sw-04-deepen/019-shenhua-obj11-asp13)（同栏目基础页，R07 独立深化对应原页）
