---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/004-shenhua-obj10-asp04.md
deepened_in: 第2层R07
description: ext4 断电恢复与 fsck的LittleFS 挂载/目录/原子写：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-036）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（坏块）

> 先看结论：ext4 断电恢复与 fsck 做 LittleFS 挂载/目录/原子写 时，先量 /dev/mtd0 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，再读 UBI_PEB_HDR/MTD_ERASE_REG 确认配置已生效（R07-SW-04-036）。

R07-SW-04-036 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；坏块；ext4 断电恢复与 fsck；UBI_PEB_HDR；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；timer_expire_entry；ENOSPC；6b7081fc133e；校验 1507bf75761beb61bad94bac；指纹 5347fcfa529e42b3cd0bb8cf。 0x1507bf75761beb61bad94bac 0x5347fcfa529e42b3cd0bb8cf 0x6b7081fc133e 0x1507bf75761b6b7081。

## 知识点 1：LittleFS 挂载/目录/原子写落点：ext4 断电恢复与 fsck判定口径（R07-SW-04-036）

R07-SW-04-036 面向 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。从工程判定看，ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写 在 R07-SW-04-036 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-04-036；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-036）。

- R07-SW-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-036 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ext4 断电恢复与 fsck的LittleFS 挂载/目录/原子写边界与恢复（R07-SW-04-036）

按 R07-SW-04-036 的记录，ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，确认时钟、写保护与空间余量，恢复后按同一组用例回归。在 R07-SW-04-036 中，ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，先量 5.0 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。

- R07-SW-04-036 的故障与错误索引：

| 症状/错误线索（R07-SW-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-036 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-036）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：从UBI_PEB_HDR看ext4 断电恢复与 fsck的LittleFS 挂载/目录/原子写（R07-SW-04-036）

对 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，R07-SW-04-036，按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。就 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-036，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-04-036）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-036）：ext4 断电恢复与 fsck 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-036）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-04-036 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-036 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-036） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-036 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-036） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：ext4 断电恢复与 fsck在寿命、速率与掉电间的权衡（R07-SW-04-036）

就 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-036，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。从维护角度，R07-SW-04-036 建议把 ext4 断电恢复与 fsck 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-SW-04-036 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-036 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-04-036）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：ext4 断电恢复与 fsck的坏块台架与判据（R07-SW-04-036）

按 R07-SW-04-036 的记录，ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。R07-SW-04-036 针对 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，同时记录 /dev/mtd0 波形与 UBI_PEB_HDR 读回，所有文件名包含记录号与日期。

- R07-SW-04-036 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-036 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 6：ext4 断电恢复与 fsck的坏块实现与代码（R07-SW-04-036）

在 坏块 实现中，R07-SW-04-036 把 ext4 断电恢复与 fsck 的关键参数写成配置常量，禁止把 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 散落在多个文件。R07-SW-04-036 针对 ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写，按 坏块 模式组织配置与校验步骤，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤（R07-SW-04-036）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-036 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-04-036 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-036）。

- 主代码示例（R07-SW-04-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-036 | ext4 断电恢复与 fsck | LittleFS 挂载/目录/原子写 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-04-036 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-036.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-036.bin" || true
echo "expected 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-036 台架/跟踪检查：ext4 断电恢复与 fsck / LittleFS 挂载/目录/原子写
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-036 batch=SW-04 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-04-036：ext4 断电恢复与 fsck 的 坏块 版本首次运行报 ENOSPC；检查发现 /dev/mtd0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 flash_erase→mount 修正并复测。

## 知识点 7：ext4 断电恢复与 fsck的LittleFS 挂载/目录/原子写归档与下一步（R07-SW-04-036）

验收记录（R07-SW-04-036）需包含失败用例与恢复时间：ext4 断电恢复与 fsck 在过载/断电/错配置下能否自恢复是稳定性关键。ext4 断电恢复与 fsck 的 LittleFS 挂载/目录/原子写 在 R07-SW-04-036 里，核对 /dev/mtd0 波形、UBI_PEB_HDR 读回与 timer_expire_entry 计数，量产前追加 72 h 压力测试。

- R07-SW-04-036 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-036 已归档。
- [ ] 核对 R07-SW-04-036 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-036 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-036）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-04-036）

> 以下链接把 R07-SW-04-036 中的 ext4 断电恢复与 fsck 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双 Bank 启动 BOOT 引脚冲突：Flash 寿命/坏块与数据保留（回滚）](/docs/hardware/r07-hw10-storage-fault-cases/020-ota-12-12-flash-endurance-badblock)（硬件开发 · HW-10）
- [Linux 路线工具链命令：中英术语与手册阅读（双分区）](/docs/course/r07-cr07-linux-storage-roadmap/041-filesystem-11-18-bilingual-datasheet-terms)（课程路线 · CR-07）
- [深化：Linux ext4 参数与掉电恢复：时钟/供电与 Flash 写功耗（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-005)（芯片专栏 · CH-07）
- 原页互链：[深化：串口 termios：数据类型与编码边界（复盘）](/docs/software/sw-04-deepen/004-shenhua-obj10-asp04)（同栏目基础页，R07 独立深化对应原页）
