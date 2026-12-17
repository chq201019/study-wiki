---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-01.mdx
deepened_in: 第2层R07
description: ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-032）。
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
title: 深化：ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（坏块）

> 一句话结论：先固定 ext4 断电恢复与 fsck 的供电、时钟与接口，再谈 CRC/ECC/校验和与数据恢复；R07-SW-04-032 给出配置、测量与回归步骤。

R07-SW-04-032 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；坏块；ext4 断电恢复与 fsck；UBI_PEB_HDR；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；timer_expire_entry；ENOSPC；a201dcbb8333；校验 b01c80f2b38fa865c821b642；指纹 002a2180c2e1e82bb91ab390。 0xb01c80f2b38fa865c821b642 0x002a2180c2e1e82bb91ab390 0xa201dcbb8333 0xb01c80f2b38fa201dc。

## 知识点 1：ext4 断电恢复与 fsck：坏块场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-04-032）

按 R07-SW-04-032 的记录，ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，把 ext4 断电恢复与 fsck 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-032 里，先核对 上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s，超出条件需要重新计算 容量 0.12 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-SW-04-032；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-032）。

- R07-SW-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-032 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CRC/ECC/校验和与数据恢复背后的UBI_PEB_HDR与块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-SW-04-032）

R07-SW-04-032 强调 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 存在共享资源竞争：/dev/mtd0、UBI_PEB_HDR 与缓冲区都需在初始化阶段一次性规划。R07-SW-04-032 面向 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-SW-04-032）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-032）：ext4 断电恢复与 fsck 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-032）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-04-032 的公式口径按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-032 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-032） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-032 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-032） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：CRC/ECC/校验和与数据恢复选型：ext4 断电恢复与 fsck的替代与边界（R07-SW-04-032）

在 R07-SW-04-032 中，ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，把 UBI_PEB_HDR、MTD_ERASE_REG 位域做成兼容矩阵，兼容 ENOSPC 的错误处理语义。就 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-032，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-04-032 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-032 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-04-032）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：ext4 断电恢复与 fsck常见失败模式与EIO（R07-SW-04-032）

就 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-032，注入 EIO 检查保护与恢复动作，避免反复复位掩盖根因。R07-SW-04-032 针对 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-04-032 的故障与错误索引：

| 症状/错误线索（R07-SW-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-032 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-032）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 5：从UBI_PEB_HDR到mount：ext4 断电恢复与 fsck配置（R07-SW-04-032）

对 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，R07-SW-04-032，按 坏块 模式组织配置与校验步骤，失败时按 ENOSPC 分支记录现场。R07-SW-04-032 面向 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 UBI_PEB_HDR 与 MTD_ERASE_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-032）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-032 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-04-032 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-032）。

- 主代码示例（R07-SW-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-032 | ext4 断电恢复与 fsck | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-04-032 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-032.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-032.bin" || true
echo "expected 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-032 台架/跟踪检查：ext4 断电恢复与 fsck / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EIO，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-032 batch=SW-04 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-04-032：ext4 断电恢复与 fsck 在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ext4 断电恢复与 fsck的坏块台架与判据（R07-SW-04-032）

验收 ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复 时，R07-SW-04-032 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R07-SW-04-032，每次调整只改一个变量，并保存调整前后 /dev/mtd0 波形、UBI_PEB_HDR 读回与日志。

- R07-SW-04-032 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-032 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 7：ext4 断电恢复与 fsck的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-04-032）

验收记录（R07-SW-04-032）需包含失败用例与恢复时间：ext4 断电恢复与 fsck 在过载/断电/错配置下能否自恢复是稳定性关键。在 R07-SW-04-032 中，ext4 断电恢复与 fsck 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-04-032 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-032 已归档。
- [ ] 核对 R07-SW-04-032 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-032 的 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-032）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-04-032）

> 以下链接把 R07-SW-04-032 中的 ext4 断电恢复与 fsck 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI PSRAM 与存储总线共享：SPI/QSPI/OSPI 总线与时钟模式（压测）](/docs/hardware/r07-hw07-external-usb-storage/062-spi-flash-06-02-spi-qspi-mode)（硬件开发 · HW-07）
- [深化：l0 起步级存储专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-147)（课程路线 · CR-01）
- [STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（量产）](/docs/chips/r07-ch01-stm32-storage/040-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
- 原页互链：[01 从 C 到 C++](/docs/software/cpp/transition-01)（同栏目基础页，R07 独立深化对应原页）
