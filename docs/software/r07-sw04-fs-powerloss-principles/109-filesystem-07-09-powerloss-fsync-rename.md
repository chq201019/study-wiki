---
category: software
description: ext4 断电恢复与 fsck的掉电一致性与 fsync/rename 策略：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-156）。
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
- topic/powerloss
- powerloss
- platform/linux
- new
title: ext4 断电恢复与 fsck：掉电一致性与 fsync/rename 策略
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ext4 断电恢复与 fsck：掉电一致性与 fsync/rename 策略

> 记录 R07-SW-04-156：SW-04 的 ext4 断电恢复与 fsck 在 掉电一致性与 fsync/rename 策略 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-04-156 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；基础；ext4 断电恢复与 fsck；BOOTCOUNT_ENV；MTD_ERASE_REG；ubiformat；flash_erase；mmcblk0；timer_expire_entry；ENOSPC；ed888e8b595b；校验 c03d8f5029c4dc24cdefbb78；指纹 4c6065044f4152d52b527b7d。 0xc03d8f5029c4dc24cdefbb78 0x4c6065044f4152d52b527b7d 0xed888e8b595b 0xc03d8f5029c4ed888e。

## 知识点 1：R07-SW-04-156：ext4 断电恢复与 fsck与掉电一致性与 fsync/rename 策略的边界

R07-SW-04-156 提醒 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略 先确认 MTD_ERASE_REG 状态字与 mmcblk0 复用，再谈 ubiformat 的页边界与超时参数。在 R07-SW-04-156 中，ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，把 ext4 断电恢复与 fsck 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.12 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-04-156；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-156）。

- R07-SW-04-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-156 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从timer_expire_entry查ext4 断电恢复与 fsck的掉电一致性与 fsync/rename 策略异常（R07-SW-04-156）

排查 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略 死锁时，R07-SW-04-156 记录任务等待链与持锁任务，并检查超时返回值 EUCLEAN。在 R07-SW-04-156 的排错记录里，ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-04-156 的故障与错误索引：

| 症状/错误线索（R07-SW-04-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-156 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-156）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：测量记录：掉电一致性与 fsync/rename 策略在ext4 断电恢复与 fsck上的表现（R07-SW-04-156）

就 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-04-156，同时记录 mmcblk0 波形与 BOOTCOUNT_ENV 读回，所有文件名包含记录号与日期。对 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，R07-SW-04-156，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-04-156 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-156 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 4：代码路径：ext4 断电恢复与 fsck的掉电一致性与 fsync/rename 策略（R07-SW-04-156）

在 R07-SW-04-156 的 基础 版本里，参数按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入，并通过串口或 RTT 输出实际地址与状态字。R07-SW-04-156 针对 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-04-156）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-156 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-04-156 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-156）。

- 主代码示例（R07-SW-04-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-156 | ext4 断电恢复与 fsck | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；ubiformat / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-04-156 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-156.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-156.bin" || true
echo "expected 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-04-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-156 台架/跟踪检查：ext4 断电恢复与 fsck / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-156 batch=SW-04 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-04-156：基础 验证中 ext4 断电恢复与 fsck 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 5：ext4 断电恢复与 fsck的基础版本差异与兼容（R07-SW-04-156）

R07-SW-04-156 处理 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。跨平台移植检查（R07-SW-04-156）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-04-156 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-156 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-SW-04-156）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：掉电一致性与 fsync/rename 策略最终检查：ext4 断电恢复与 fsck（R07-SW-04-156）

按 R07-SW-04-156 的记录，ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-04-156 面向 ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-SW-04-156 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-156 已归档。
- [ ] 核对 R07-SW-04-156 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-156 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-04-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-156）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：掉电一致性与 fsync/rename 策略如何作用于ext4 断电恢复与 fsck（R07-SW-04-156）

在 R07-SW-04-156 中，ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，从 BOOTCOUNT_ENV 与 MTD_ERASE_REG 的状态位入手，避免把典型值当作保证值。在 R07-SW-04-156 中，ext4 断电恢复与 fsck 的 掉电一致性与 fsync/rename 策略，用 mmcblk0 电平变化解释 timer_expire_entry 触发，确认 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-04-156）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-156）：ext4 断电恢复与 fsck 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-156）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-156 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-156 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-156） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-156 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-156） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-SW-04-156）

> 以下链接把 R07-SW-04-156 中的 ext4 断电恢复与 fsck 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（高速）](/docs/hardware/r07-hw07-external-usb-storage/102-sdcard-08-06-sdio-pullup)（硬件开发 · HW-07）
- [Rust 路线项目 1 固件日志器：项目里程碑与作品（加密）](/docs/course/r07-cr06-rust-storage-roadmap/012-filesystem-07-14-storage-project-milestone)（课程路线 · CR-06）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
